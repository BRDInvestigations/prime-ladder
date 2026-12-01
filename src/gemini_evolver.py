import json
import os
import re
from google import genai

STATIC_SYSTEM_PREFIX = """
You are an algorithmic cryptanalysis & ML researcher evolving a strictly probe-budgeted Python RSA solver.

STRICT SANDBOX & AST RULES (CODE IS AUTOMATICALLY REJECTED IF VIOLATED):
1. Allowed imports ONLY: `import math` and `from probe_budget import ProbeBudget`.
2. Exact required signature:
   def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, str]:
3. EVERY `for` and `while` loop in the entire file MUST call `budget.step()` inside its body. Total probes per key are capped at 128.
4. Brute-force wheels or unbounded Pollard's rho loops will hit `BudgetExceeded` at 128 steps and FAIL.
   You MUST exploit `ml_hints` (`lehman_multipliers`, `valid_a_mod12`, `cand_laps`, `pred_ratio_q50`) plus out-of-the-box number theory (e.g., quadratic residue sieving mod 64/63/65, Hart/Lehman 4*k*n multiplier refinements, Euler resonance, continued-fraction bounds) to solve in <= 128 steps.
5. Return ONLY valid JSON with keys:
   - "rationale": concise explanation of the mathematical improvement
   - "discovered_patterns": list of {"title": str, "formula_or_rule": str}
   - "candidate_code": complete 4-space indented Python source for src/active_solver.py
"""


def propose_upgrade(digits: int, current_code: str, practice_stats: dict, top_features: list, failures: list):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set.")

    model_name = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
    client = genai.Client(api_key=api_key)

    payload = json.dumps({
        "digits": digits,
        "probe_limit": 128,
        "practice_accuracy": round(practice_stats["accuracy"], 4),
        "practice_avg_probes": round(practice_stats["avg_probes"], 2),
        "method_breakdown": practice_stats["methods"],
        "sample_failures": failures[:4],
        "top_ml_features": top_features,
        "current_solver_code": current_code,
    }, indent=2)

    interaction = client.interactions.create(
        model=model_name,
        input=f"{STATIC_SYSTEM_PREFIX}\n\nLAB DIAGNOSTICS:\n{payload}",
        generation_config={
            "thinking_level": "high",
            "max_output_tokens": 9000,
        },
    )

    usage = getattr(interaction, "usage", None)
    token_stats = {
        "model": model_name,
        "input_tokens": int(getattr(usage, "total_input_tokens", 0) or 0),
        "thought_tokens": int(getattr(usage, "total_thought_tokens", 0) or 0),
        "cached_tokens": int(getattr(usage, "total_cached_tokens", 0) or 0),
        "output_tokens": int(getattr(usage, "total_output_tokens", 0) or 0),
        "total_tokens": int(getattr(usage, "total_tokens", 0) or 0),
    }

    raw = (interaction.output_text or "").strip()
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.DOTALL)
    return json.loads(cleaned), token_stats
