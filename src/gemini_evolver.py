import json
import os
import re
from google import genai

# Hard cost-protection ceilings (enforced automatically by src/run_cycle.py)
MAX_PROJECT_BUDGET_GBP = 15.00
MAX_RUN_BUDGET_GBP = 1.50
PRE_CALL_BUFFER_GBP = 0.25  # Stop calling API once within 25p of either ceiling
USD_TO_GBP = 0.78

# Standard per-1M-token USD rates (input, cached_input, output_incl_thinking)
MODEL_PRICING_USD_PER_1M = {
    "gemini-4-hydrogen": (1.50, 0.075, 7.50),
    "gemini-3.5-flash-lite": (0.30, 0.030, 2.50),
}

STATIC_SYSTEM_PREFIX = """
You are an autonomous cryptanalysis & ML researcher evolving a strictly blind, probe-budgeted Python RSA lab.
In ONE call, you may evolve `src/active_solver.py`, `src/ml_strategies.py`, or BOTH. Leave any unchanged file as null to save tokens.

STRICT SANDBOX & AST RULES (AUTOMATICALLY REJECTED IF VIOLATED):
A) For `candidate_solver_code` (`src/active_solver.py`):
   1. Allowed imports ONLY: `import math` and `from probe_budget import ProbeBudget`.
   2. Exact signature:
      def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
      returning `(recovered_m, derived_private_d_or_None, method_tag)`.
   3. EVERY single `for` and `while` loop (including nested loops) MUST directly call `budget.step()` inside its body. Max probes = 128.
   4. Strictly blind: receives ONLY public `(e, n, c)` and public `ml_hints`.

B) For `candidate_strategy_code` (`src/ml_strategies.py`):
   1. Allowed imports ONLY: `import math`. No dunder attributes (`__...__`), no `open/eval/exec/getattr`.
   2. Must define BOTH functions using strictly public `(e, n, c)` ONLY:
      - `extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]` (matching finite float values & feature names)
      - `refine_hints_from_public(e: int, n: int, c: int, base_hints: dict) -> dict`

OPTIMIZATION GOALS:
- Focus on real ML + algebraic breakthroughs: stronger public features (mod-210/wheel residues, quadratic/Jacobi patterns, Euler resonance, regime separation for larger primes), better `p` bit-beam & `q/p` calibration, and tighter probe-budget search (Lehman parity, mod-6/mod-30/mod-210 sieving, Pollard/Fermat hybrids inside 128 probes).
- Never repeat rejected ideas listed in `past_patterns_history`.
- Return ONLY valid JSON with keys:
  - "rationale": concise explanation of the upgrade
  - "discovered_patterns": list of {"title": str, "formula_or_rule": str}
  - "candidate_solver_code": complete 4-space Python code for src/active_solver.py OR null if unchanged
  - "candidate_strategy_code": complete 4-space Python code for src/ml_strategies.py OR null if unchanged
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
            "thinking_level": "medium",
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

    # Support both new dual keys and legacy `candidate_code`
    solver_code = parsed.get("candidate_solver_code")
    if solver_code is None and "candidate_code" in parsed:
        solver_code = parsed.get("candidate_code")
    strategy_code = parsed.get("candidate_strategy_code")

    solver_code = solver_code.strip() if isinstance(solver_code, str) and solver_code.strip() else None
    strategy_code = strategy_code.strip() if isinstance(strategy_code, str) and strategy_code.strip() else None

    if not solver_code and not strategy_code:
        raise ValueError("JSON parsed, but both `candidate_solver_code` and `candidate_strategy_code` were empty.")

    return {
        "rationale": str(parsed.get("rationale") or "Autonomous dual ML/Solver upgrade"),
        "discovered_patterns": parsed.get("discovered_patterns") if isinstance(parsed.get("discovered_patterns"), list) else [],
        "candidate_solver_code": solver_code,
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
    thinking_level: str = "medium",
) -> tuple[dict, dict]:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise GeminiEvolutionError("GEMINI_API_KEY secret is not set in GitHub Actions.")

    model_name = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
    level = thinking_level if thinking_level in ("low", "medium", "high") else "medium"
    client = genai.Client(api_key=api_key)

    # Compact JSON (no extra indentation whitespace) minimizes input token spend
    payload = json.dumps({
        "target_bits": bits,
        "probe_limit": 128,
        "thinking_mode": level,
        "practice_accuracy": round(practice_stats["accuracy"], 4),
        "practice_avg_probes": round(practice_stats["avg_probes"], 2),
        "practice_keys_per_sec": practice_stats.get("keys_per_sec", 0.0),
        "avg_prime_pairs_eliminated_pct": practice_stats.get("avg_eliminated_pct", 0.0),
        "bit_accuracy_map": practice_stats.get("bit_accuracy_map", {}),
        "practice_error": practice_stats.get("error", ""),
        "method_breakdown": practice_stats["methods"],
        "sample_failures": failures[:5],
        "top_ml_features": top_features[:6],
        "top_evolved_equations": (evolved_equations or [])[:4],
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
