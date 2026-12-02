import json
import os
import re
from google import genai

# Hard cost-protection ceilings (enforced automatically by src/run_cycle.py)
MAX_PROJECT_BUDGET_GBP = 15.00
MAX_RUN_BUDGET_GBP = 1.50
PRE_CALL_BUFFER_GBP = 0.25
USD_TO_GBP = 0.77
FAIR_PROBE_LIMIT = 2048

# Standard per-1M-token USD rates (input, cached_input, output_incl_thinking)
MODEL_PRICING_USD_PER_1M = {
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    "gemini-3.5-flash-lite": (0.30, 0.030, 2.50),
}

STATIC_SYSTEM_PREFIX = """
You are an autonomous cryptanalysis & computational number-theory researcher evolving a strictly blind, fair-metered Python RSA lab (v7.1 Path B: Compression, Twisted Clocks & Original Theory Discovery).

DUAL-TRACK TOURNAMENT (IN ONE SINGLE API CALL):
You must propose TWO distinct solver variants for `src/active_solver.py` that will race head-to-head in our Sealed Blind Vault, plus an optional ML upgrade for `src/ml_strategies.py`:
  1. `candidate_solver_code` (Variant A — PROVEN OPTIMIZER): Refines and balances your strongest verified engines (front-loaded multi-wave Suyama-Montgomery ECM including Wave 4, adaptive Mod-8 SQUFOF shrink-and-restore, chained Stage-1 + Mod-30 BSGS Stage-2 for Williams p+1 and Pollard p-1 with g==n split recovery, and long-horizon Brent orbits) to clear the current bit wall reliably.
  2. `alt_solver_code` (Variant B — OUT-OF-THE-BOX WILDCARD THEORIST): Studies `algebra_simulation_scorecard`, `sample_failures`, and `top_evolved_equations` to invent an ORIGINAL compression/decompression or pattern-shortcut theory—such as:
     - GF(2) Bit-Vector Smooth-Square Compression (`x^2 mod n` -> prime-parity bitmasks -> `budget.gf2_combine` -> `gcd(X - Y, n)` Quadratic Sieve style decompression)
     - Multi-wave Elliptic Curve Compression (`p + 1 - t` twisted clocks with Stage-2 continuations via `budget.ecm_curve` + `budget.ecm_mul`)
     - Adaptive SQUFOF discriminant/multiplier selection & deep compression racing
     - Novel modular/Legendre group-order shortcuts guided by public `ml_hints`
  3. `candidate_strategy_code` (Optional ML feature/hint upgrade for `src/ml_strategies.py`, or null if unchanged to save tokens).
Keep each solver file concise (< 280 lines) and syntactically clean.

STRICT PATH B ANTI-CHEAT & CALIBRATED AST RULES (AUTOMATICALLY REJECTED IF VIOLATED):
A) For `src/active_solver.py` (`candidate_solver_code` & `alt_solver_code`):
   1. Allowed imports ONLY: `import math` and `from probe_budget import ProbeBudget`.
   2. Exact signature:
      def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
      returning `(recovered_m, derived_private_d_or_None, method_tag)`.
   3. NO GIANT CONSTANTS / PRIMORIALS: Integer literals >= 2^64 and chained integer `*` products (> 6 constants) are AST-blocked. Do NOT hardcode precomputed primorials; build exponents dynamically in metered loops instead.
   4. NO LOOP UNROLLING (CALIBRATED CEILING):
      - Every `for` and `while` loop MUST call one of the 7 metered `budget.*` methods (or a helper function that calls `budget.*`) inside its direct body.
      - Each direct loop body may execute AT MOST 18 unmetered heavy ops (`%`, `**`, `pow()`, `math.gcd()`, `math.isqrt()`) — keep loops cleanly <= 14 for safety. Metered `budget.*` calls and nested inner loops do NOT count toward the outer loop's limit.
   5. Metered `ProbeBudget` primitives (`budget.limit == 2048` fair probes):
      - `budget.step(count=1)` -> 1 probe
      - `budget.gcd(a, b)` -> 1 probe, returns `math.gcd(a, b)`
      - `budget.powmod(base, exp, mod)` -> 1 probe per 16 bits of `exp`, returns `pow(base, exp, mod)`
      - `budget.lucas_v(P, k, n)` -> 1 probe per 16 bits of `k`, returns Lucas `V_k(P, 1) mod n` (`gcd(V_k - 2, n)` reveals `p` when `(p+1) | k` and `Jacobi(P^2 - 4, p) == -1`)
      - `budget.ecm_curve(sigma, n)` -> 1 probe; builds a Suyama-Montgomery curve of order `(p + 1 - t)` divisible by 12 from `sigma >= 6`. Returns `(X, Z, a24)`. If setup hits a direct factor `g`, returns `(0, g, 0)` so check `1 < Z < n` when `X == 0`!
      - `budget.ecm_mul(x, z, k, a24, n)` -> 1 probe per 12 bits of `k`; returns `(X_k, Z_k)` for `[k](X : Z) mod n`. When `(p + 1 - t) | k`, `Z_k == 0 (mod p)` so `budget.gcd(Z_k, n)` spills `p`!
      - `budget.gf2_combine(masks, max_deps=4)` -> 1 probe per 8 masks; solves XOR dependencies over smooth-square parity bitmasks, returning lists of indices whose product of squares is a perfect square (`gcd(X - Y, n)` decompresses `p`).
   6. Available strictly-public `ml_hints` keys:
      `squfof_multipliers`, `lucas_seeds`, `atlas_prime_candidates`, `lehman_multipliers`,
      `pred_p_est`, `pred_p_atlas`, `pred_ratio_q50`, `pred_a_center`,
      `ranked_p_mod210`, `ranked_p_mod30`, `valid_a_mod12`, `p_beam_candidates`, `cand_laps`.

B) For `src/ml_strategies.py` (`candidate_strategy_code`):
   1. Allowed imports ONLY: `import math`. No dunders (`__...__`), no `open/eval/exec/getattr`, no >64-bit primorial constants; use 2048-bit-safe bit shifts instead of `float(n)`.
   2. Must define BOTH functions using strictly public `(e, n, c)` ONLY:
      - `extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]`
      - `refine_hints_from_public(e: int, n: int, c: int, base_hints: dict) -> dict`

HISTORY GUIDANCE:
- Avoid repeating ideas that genuinely scored poorly in tournament tests.
- IMPORTANT: Entries in `past_patterns_history` marked `verified=0` with `+0.0%` lift (such as 51-bit front-loaded ECM, chained B1=283 with g==n split recovery, and 1200-1600 step Brent horizons) were previously blocked by an old stricter AST cap before they ever ran—feel free to re-implement, combine, and test those strong ideas cleanly under the updated <= 18 ops rule!

Return ONLY valid JSON with keys:
  - "rationale": concise explanation of Variant A (Proven Optimizer)
  - "alt_rationale": concise explanation of Variant B (Out-of-the-Box Theorist hypothesis)
  - "discovered_patterns": list of {"title": str, "formula_or_rule": str}
  - "candidate_solver_code": complete 4-space Python code for Variant A OR null
  - "alt_solver_code": complete 4-space Python code for Variant B OR null
  - "candidate_strategy_code": complete 4-space Python code for `src/ml_strategies.py` OR null
"""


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
            "model": "gemini-4-hydrogen",
            "thinking_level": "high",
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

    chunks = []
    for item in getattr(interaction, "outputs", None) or []:
        if getattr(item, "type", "") != "thought":
            txt = getattr(item, "text", None)
            if isinstance(txt, str) and txt.strip():
                chunks.append(txt.strip())
    return "\n".join(chunks).strip()


def _clean_code_field(val) -> str | None:
    if not isinstance(val, str):
        return None
    cleaned = re.sub(r"^```(?:python)?\s*|\s*```$", "", val.strip(), flags=re.DOTALL).strip()
    return cleaned if cleaned else None


def _parse_json_payload(raw_text: str) -> dict:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip(), flags=re.DOTALL).strip()
    if not cleaned:
        raise ValueError("Empty response text (model output was truncated or blank).")

    try:
        parsed = json.loads(cleaned)
    except json.JSONDecodeError:
        start = cleaned.find("{")
        if start == -1:
            raise ValueError(f"No JSON object found in output: {cleaned[:160]!r}")
        decoder = json.JSONDecoder()
        parsed, _ = decoder.raw_decode(cleaned[start:])

    if not isinstance(parsed, dict):
        raise ValueError("Parsed JSON payload is not an object.")

    solver_a = _clean_code_field(parsed.get("candidate_solver_code") or parsed.get("candidate_code"))
    solver_b = _clean_code_field(parsed.get("alt_solver_code"))
    strategy_code = _clean_code_field(parsed.get("candidate_strategy_code"))

    if not solver_a and not solver_b and not strategy_code:
        raise ValueError("JSON parsed, but no candidate solver or strategy code was provided.")

    return {
        "rationale": str(parsed.get("rationale") or "Autonomous v7.1 Optimizer upgrade"),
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
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise GeminiEvolutionError("GEMINI_API_KEY secret is not set in GitHub Actions.")

    model_name = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
    level = thinking_level if thinking_level in ("low", "medium", "high") else "high"
    client = genai.Client(api_key=api_key)

    payload = json.dumps({
        "target_bits": bits,
        "fair_probe_limit": FAIR_PROBE_LIMIT,
        "thinking_mode": level,
        "practice_accuracy": round(practice_stats["accuracy"], 4),
        "practice_avg_probes": round(practice_stats["avg_probes"], 2),
        "practice_keys_per_sec": practice_stats.get("keys_per_sec", 0.0),
        "avg_prime_pairs_eliminated_pct": practice_stats.get("avg_eliminated_pct", 0.0),
        "bit_accuracy_map": practice_stats.get("bit_accuracy_map", {}),
        "practice_error": practice_stats.get("error", ""),
        "method_breakdown": practice_stats["methods"],
        "algebra_simulation_scorecard": sim_report or {},
        "sample_failures": failures[:5],
        "top_ml_features": top_features[:6],
        "top_evolved_equations": (evolved_equations or [])[:6],
        "past_patterns_history": (past_patterns or [])[-8:],
        "current_strategy_code": current_strategy_code,
        "current_solver_code": current_solver_code,
    }, separators=(",", ":"))

    try:
        interaction = client.interactions.create(
            model=model_name,
            input=f"{STATIC_SYSTEM_PREFIX}\n\nLAB DIAGNOSTICS:\n{payload}",
            generation_config={
                "thinking_level": level,
                "max_output_tokens": 65536,
            },
        )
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
        "thinking_level": level,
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
