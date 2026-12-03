import json
import os
import re
import time
from google import genai

# AI execution mode:
#   - "local_only"    (DEFAULT, £0.00): disables paid API calls; climbs & catalogs locally for free.
#   - "cheap_scout"   (~£0.01-£0.03): fast gemini-3.5-flash-lite parameter/probe-leak scout.
#   - "full_hydrogen" (~£0.35-£0.55): deep gemini-4-hydrogen (`high` thinking) solver evolution.
#   - "full_neon"     (~£0.65-£1.10): frontier gemini-4-neon (`high` thinking) solver evolution.
AI_MODE = (os.getenv("AI_MODE") or "local_only").strip().lower()

MAX_PROJECT_BUDGET_GBP = 15.00
if AI_MODE == "local_only":
    MAX_RUN_BUDGET_GBP = 0.00
elif AI_MODE == "cheap_scout":
    MAX_RUN_BUDGET_GBP = 0.15
else:
    MAX_RUN_BUDGET_GBP = 1.50

PRE_CALL_BUFFER_GBP = 0.25
USD_TO_GBP = 0.77
FAIR_PROBE_LIMIT = 2048
LONG_DECODE_MAX_TOKENS = 98304
POLL_INTERVAL_SEC = 4.0
MAX_POLL_WAIT_SEC = 240.0

# Verified Dec 2026 per-1M-token USD rates: (input, cached_input, output_incl_thinking)
MODEL_PRICING_USD_PER_1M = {
    "gemini-4-carbon": (4.00, 0.20, 20.00),
    "gemini-4-argon": (4.00, 0.20, 20.00),
    "gemini-4-neon": (3.00, 0.15, 15.00),
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    "gemini-3.8-flash": (0.75, 0.075, 3.75),
    "gemini-3.5-flash-lite": (0.30, 0.030, 2.50),
}

STATIC_SYSTEM_PREFIX = """
You are a computational number theory and algorithm-design researcher working on an academic Python benchmark for classical integer factorization of synthetic semiprimes (6 to 96 bits, purely educational mathematical research).

RESEARCH OBJECTIVE — TWO COMPACT VARIANTS + OPTIONAL FEATURE MODULE:
In a single JSON response, propose TWO compact Python implementations of our metered integer-factorization benchmark module (`src/active_solver.py`), plus an optional pure-math feature/hint helper (`src/ml_strategies.py`):
  1. `candidate_solver_code` (Variant A — Precision Budget & Curve Optimizer):
     - Maximize Stage-1 / Stage-2 curve throughput within `2048` metered ops so zero initialized curves are stranded before Stage 2.
     - Preserve Mod-6 differential baby-step building, Torsion-16 + Suyama curve batches, and 4-stream F2-independent Lucas + Pollard Stage 2.
  2. `alt_solver_code` (Variant B — Exploratory Compression Theorist):
     - Explore deeper wheel compression (e.g., Mod-210 / Mod-330 / Mod-420), higher-torsion Montgomery curves, or congruence-of-squares (`SQUFOF` / `budget.gf2_combine`) targeting rigid balanced semiprimes (`RIGID_SIEVE_OR_ECM_TARGET`) while keeping direct loop bodies `<= 15` heavy ops.
  3. `candidate_strategy_code` (Optional pure-math feature & hint helper for `src/ml_strategies.py`, or null if unchanged):
     - Keep hint generation strictly zero-probe-cost and additive (F2-independent Jacobi Lucas seeds, Euler e-th power lap sieve, and 2048-bit-safe public square-overhang ranking).
Keep each solver module compact (< 260 lines, no docstrings or filler comments) and syntactically clean.

BENCHMARK SANDBOX & METERING INTERFACE:
A) Solver module (`candidate_solver_code` & `alt_solver_code`):
   1. Allowed imports ONLY: `import math` and `from probe_budget import ProbeBudget`.
   2. Required entrypoint signature:
      def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
   3. Constant limits: integer literals `< 2^63`; chained constant `*` products `<= 6` factors.
   4. Loop metering: every arithmetic/search `for` or `while` loop must include a metered `budget.*` call (`step`, `gcd`, `powmod`, `lucas_v`, `ecm_curve`, `ecm_mul`, `gf2_combine`), with at most 18 unmetered heavy ops (`%`, `**`, `pow()`, `math.gcd()`, `math.isqrt()`) per direct loop body (aim `<= 15`). Timeout is 40s across 72 semiprimes.
B) Feature/hint helper (`candidate_strategy_code` for `src/ml_strategies.py`):
   1. Allowed import: `import math` only; all integer literals `< 2^63`; no dunders (`__...__`).
   2. Must define `extract_custom_features(e, n, c)` and `refine_hints_from_public(e, n, c, base_hints)`.

Return ONLY valid JSON with keys in this exact order:
  "rationale", "alt_rationale", "discovered_patterns", "candidate_solver_code", "alt_solver_code", "candidate_strategy_code"
"""

CHEAP_SCOUT_PREFIX = """
You are a fast algorithm-tuning assistant for an educational Python integer factorization benchmark (`<= 96` bits).
Inspect `discovery_xray_insights`, `method_breakdown`, and `current_solver_code`.
Propose ONE safe micro-tuned `candidate_solver_code` (adjusting only Stage-1/Stage-2 bounds `k_max`, curve batch counts, or seed thresholds while keeping all helper functions, imports, and `budget.*` metering intact) and set `alt_solver_code` and `candidate_strategy_code` to null, along with 1-2 concise `discovered_patterns` bullets summarizing the main bottleneck.
Return ONLY valid JSON with keys: "rationale", "alt_rationale", "discovered_patterns", "candidate_solver_code", "alt_solver_code", "candidate_strategy_code".
"""


def select_target_model(bits: int) -> str:
    mode = (os.getenv("AI_MODE") or AI_MODE or "local_only").strip().lower()
    if mode == "cheap_scout":
        return "gemini-3.5-flash-lite"
    if mode == "full_hydrogen":
        return "gemini-4-hydrogen"
    if mode == "full_neon":
        return "gemini-4-neon"
    env_model = (os.getenv("GEMINI_MODEL") or "gemini-3.5-flash-lite").strip()
    return env_model


def estimate_cost_usd_gbp(
    input_tokens: int,
    thought_tokens: int,
    cached_tokens: int,
    output_tokens: int,
    total_tokens: int,
    model: str = "gemini-4-hydrogen",
) -> tuple[float, float]:
    """Computes transparent USD and GBP cost from token counts without double-counting thoughts."""
    in_rate, cache_rate, out_rate = MODEL_PRICING_USD_PER_1M.get(
        model, MODEL_PRICING_USD_PER_1M["gemini-4-hydrogen"]
    )
    uncached_in = max(0, input_tokens - cached_tokens)
    if total_tokens > 0 and input_tokens >= 0:
        billable_out = max(total_tokens - input_tokens, thought_tokens, output_tokens)
    else:
        billable_out = output_tokens + thought_tokens

    cost_usd = (
        (uncached_in * in_rate)
        + (cached_tokens * cache_rate)
        + (billable_out * out_rate)
    ) / 1_000_000.0
    cost_gbp = cost_usd * USD_TO_GBP
    return round(cost_usd, 6), round(cost_gbp, 6)


class GeminiEvolutionError(RuntimeError):
    def __init__(self, message: str, token_stats: dict | None = None):
        super().__init__(message)
        self.token_stats = token_stats or {
            "model": "local_only",
            "thinking_level": "none",
            "input_tokens": 0,
            "thought_tokens": 0,
            "cached_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
            "cost_usd": 0.0,
            "cost_gbp": 0.0,
        }


def _extract_interaction_text(interaction) -> str:
    direct = getattr(interaction, "output_text", None)
    if isinstance(direct, str) and direct.strip():
        return direct.strip()

    chunks: list[str] = []
    for item in getattr(interaction, "outputs", None) or []:
        if getattr(item, "type", "") != "thought":
            txt = getattr(item, "text", None)
            if isinstance(txt, str) and txt.strip():
                chunks.append(txt.strip())
    if chunks:
        return "\n".join(chunks).strip()

    for step in getattr(interaction, "steps", None) or []:
        if getattr(step, "type", "") in ("model_output", "output", "message"):
            for content in getattr(step, "content", None) or []:
                if getattr(content, "type", "") == "text":
                    txt = getattr(content, "text", None)
                    if isinstance(txt, str) and txt.strip():
                        chunks.append(txt.strip())
    return "\n".join(chunks).strip()


def _clean_code_field(val) -> str | None:
    if not isinstance(val, str):
        return None
    cleaned = re.sub(r"^```(?:python)?\s*|\s*```$", "", val.strip(), flags=re.DOTALL).strip()
    return cleaned if cleaned else None


def _salvage_completed_json_fields(raw_text: str) -> dict | None:
    start = raw_text.find("{")
    if start == -1:
        return None
    decoder = json.JSONDecoder()
    salvaged: dict = {}
    i = start + 1
    n = len(raw_text)
    while i < n:
        while i < n and raw_text[i] in " \t\r\n,":
            i += 1
        if i >= n or raw_text[i] == "}":
            break
        if raw_text[i] != '"':
            break
        try:
            key, next_i = decoder.raw_decode(raw_text, i)
        except json.JSONDecodeError:
            break
        i = next_i
        while i < n and raw_text[i] in " \t\r\n":
            i += 1
        if i >= n or raw_text[i] != ":":
            break
        i += 1
        while i < n and raw_text[i] in " \t\r\n":
            i += 1
        if i >= n:
            break
        try:
            val, next_i = decoder.raw_decode(raw_text, i)
        except json.JSONDecodeError:
            break
        salvaged[key] = val
        i = next_i
    return salvaged if salvaged else None


def _parse_json_payload(raw_text: str) -> dict:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip(), flags=re.DOTALL).strip()
    if not cleaned:
        raise ValueError("Empty response text.")

    parsed = None
    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError as orig_exc:
        start = cleaned.find("{")
        if start != -1:
            try:
                decoder = json.JSONDecoder()
                parsed, _ = decoder.raw_decode(cleaned[start:])
            except json.JSONDecodeError:
                parsed = _salvage_completed_json_fields(cleaned)
        if parsed is None:
            raise ValueError(f"JSON decode failed: {orig_exc}") from orig_exc

    if not isinstance(parsed, dict):
        raise ValueError("Parsed JSON payload is not an object.")

    solver_a = _clean_code_field(parsed.get("candidate_solver_code") or parsed.get("candidate_code"))
    solver_b = _clean_code_field(parsed.get("alt_solver_code"))
    strategy_code = _clean_code_field(parsed.get("candidate_strategy_code"))

    if not solver_a and not solver_b and not strategy_code:
        raise ValueError("JSON parsed, but no completed candidate solver or strategy code was found.")

    return {
        "rationale": str(parsed.get("rationale") or "Autonomous v8.0 Number-Theory upgrade"),
        "alt_rationale": str(parsed.get("alt_rationale") or ""),
        "discovered_patterns": (
            parsed.get("discovered_patterns")
            if isinstance(parsed.get("discovered_patterns"), list)
            else []
        ),
        "candidate_solver_code": solver_a,
        "alt_solver_code": solver_b,
        "candidate_strategy_code": strategy_code,
    }


def _prune_zero_signal_sim(sim_clean: dict) -> dict:
    pruned: dict = {}
    for k, v in sim_clean.items():
        if isinstance(v, dict) and "hit_rate" in v and float(v.get("hit_rate") or 0.0) <= 0.0:
            continue
        if isinstance(v, float) and k.endswith("_rate") and v <= 0.0:
            continue
        pruned[k] = v
    return pruned


def propose_upgrade(
    bits: int,
    current_solver_code: str,
    current_strategy_code: str,
    practice_stats: dict,
    top_features: list,
    failures: list,
    evolved_equations: list | None = None,
    past_patterns: list | None = None,
    sim_report: dict | None = None,
    thinking_level: str = "high",
) -> tuple[dict, dict]:
    mode = (os.getenv("AI_MODE") or AI_MODE or "local_only").strip().lower()
    if mode == "local_only":
        raise GeminiEvolutionError(
            "AI_MODE=local_only (£0.00 API lock active — upload reports to chat for free co-evolution)."
        )

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise GeminiEvolutionError("GEMINI_API_KEY secret is not set in GitHub Actions.")

    model_name = select_target_model(bits)
    client = genai.Client(api_key=api_key)

    sim_clean = dict(sim_report or {})
    discovery_xray = sim_clean.pop("number_discovery_atlas", None) or {}
    sim_focused = _prune_zero_signal_sim(sim_clean)

    if mode == "cheap_scout":
        eff_level = "low"
        scout_payload = json.dumps({
            "target_bits": bits,
            "operation_limit": FAIR_PROBE_LIMIT,
            "practice_accuracy": round(practice_stats["accuracy"], 4),
            "practice_avg_ops": round(practice_stats["avg_probes"], 2),
            "method_breakdown": practice_stats["methods"],
            "discovery_xray_insights": discovery_xray,
            "current_solver_code": current_solver_code,
        }, separators=(",", ":"))
        print(f"[GEMINI SCOUT] Fast low-cost check on `{model_name}` (`{eff_level}` thinking)...", flush=True)
        try:
            interaction = client.interactions.create(
                model=model_name,
                input=f"{CHEAP_SCOUT_PREFIX}\n\nDIAGNOSTICS:\n{scout_payload}",
                generation_config={"thinking_level": eff_level, "max_output_tokens": 16384},
            )
        except Exception as exc:
            raise GeminiEvolutionError(f"Scout API request failed: {exc}") from exc
    else:
        eff_level = thinking_level if thinking_level in ("low", "medium", "high") else "high"
        verified_patterns = [p for p in (past_patterns or []) if int(p.get("verified", 0)) == 1][-6:]
        full_payload = json.dumps({
            "target_bits": bits,
            "fair_probe_limit": FAIR_PROBE_LIMIT,
            "model": model_name,
            "practice_accuracy": round(practice_stats["accuracy"], 4),
            "practice_avg_probes": round(practice_stats["avg_probes"], 2),
            "method_breakdown": practice_stats["methods"],
            "discovery_xray_insights": discovery_xray,
            "nonzero_sim_signals": sim_focused,
            "sample_failures": failures[:5],
            "recent_verified_patterns": verified_patterns,
            "current_strategy_code": current_strategy_code,
            "current_solver_code": current_solver_code,
        }, separators=(",", ":"))
        print(f"[GEMINI FULL] Calling `{model_name}` (`{eff_level}` thinking, 240s cap)...", flush=True)
        try:
            interaction = client.interactions.create(
                model=model_name,
                input=f"{STATIC_SYSTEM_PREFIX}\n\nBENCHMARK DIAGNOSTICS:\n{full_payload}",
                background=True,
                generation_config={"thinking_level": eff_level, "max_output_tokens": LONG_DECODE_MAX_TOKENS},
            )
            t0 = time.monotonic()
            while getattr(interaction, "status", "") in ("queued", "in_progress"):
                if (time.monotonic() - t0) > MAX_POLL_WAIT_SEC:
                    raise GeminiEvolutionError(f"Background call capped at {int(MAX_POLL_WAIT_SEC)}s.")
                time.sleep(POLL_INTERVAL_SEC)
                interaction = client.interactions.get(id=interaction.id)
            if getattr(interaction, "status", "") == "failed":
                err_obj = getattr(interaction, "error", None)
                raise RuntimeError(getattr(err_obj, "message", None) or str(err_obj or "Background call failed"))
        except GeminiEvolutionError:
            raise
        except Exception as exc:
            raise GeminiEvolutionError(f"API request failed: {exc}") from exc

    usage = getattr(interaction, "usage", None)
    inp = int(getattr(usage, "total_input_tokens", 0) or 0)
    th = int(getattr(usage, "total_thought_tokens", 0) or 0)
    cached = int(getattr(usage, "total_cached_tokens", 0) or 0)
    outp = int(getattr(usage, "total_output_tokens", 0) or 0)
    tot = int(getattr(usage, "total_tokens", 0) or 0)
    cost_usd, cost_gbp = estimate_cost_usd_gbp(inp, th, cached, outp, tot, model=model_name)

    token_stats = {
        "model": model_name,
        "thinking_level": eff_level,
        "input_tokens": inp,
        "thought_tokens": th,
        "cached_tokens": cached,
        "output_tokens": outp,
        "total_tokens": tot,
        "cost_usd": cost_usd,
        "cost_gbp": cost_gbp,
    }

    raw_text = _extract_interaction_text(interaction)
    try:
        proposal = _parse_json_payload(raw_text)
    except Exception as exc:
        status = getattr(interaction, "status", "unknown")
        raise GeminiEvolutionError(
            f"JSON parse failed (status={status}, thought_tokens={th}, cost=£{cost_gbp:.3f}): {exc}",
            token_stats=token_stats,
        ) from exc

    return proposal, token_stats