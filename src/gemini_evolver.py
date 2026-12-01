import json
import os
import re
from google import genai

STATIC_SYSTEM_PREFIX = """
You are an algorithmic number theory and ML cryptanalysis researcher for a controlled educational benchmark.
Your task is to inspect small-digit RSA benchmark results and evolve `crack_public_key(e, n, c, ml_hints)` in pure Python.

STRICT RULES:
1. Only import `math` (no external libraries, no file I/O, no os/sys).
2. Function signature MUST remain: def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None = None) -> int | None:
3. Use mathematical shortcuts (e.g., wheel factorization, Fermat's method, Pollard's rho, GCD checks, cube-root lap checks, or searching around ml_hints['pred_p_est']) to improve accuracy and speed on the current digit size.
4. Return ONLY valid JSON with keys:
   - "rationale": short string explaining the math upgrade
   - "discovered_patterns": list of {"title": str, "formula_or_rule": str}
   - "candidate_code": full valid Python code for src/active_solver.py
"""

def propose_upgrade(digits: int, current_code: str, stats: dict, ml_patterns: list, past_patterns: list):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set.")

    client = genai.Client(api_key=api_key)

    dynamic_context = json.dumps({
        "target_digits": digits,
        "current_accuracy": round(stats["accuracy"], 4),
        "current_avg_solve_ms": round(stats["avg_ms"], 4),
        "latest_python_ml_features": ml_patterns,
        "recent_db_patterns": past_patterns[-6:],
        "current_solver_code": current_code,
    }, indent=2)

    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input=f"{STATIC_SYSTEM_PREFIX}\n\nCURRENT LAB STATE:\n{dynamic_context}",
        generation_config={
            "thinking_level": "high",
            "max_output_tokens": 12000,  # Hard cost cap on thinking + JSON output
        },
    )

    raw = (interaction.output_text or "").strip()
    # Strip markdown code fences if wrapped
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.DOTALL)
    return json.loads(cleaned)
