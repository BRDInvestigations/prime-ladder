import json
import os
import re
from google import genai

STATIC_SYSTEM_PREFIX = """
You are an algorithmic cryptanalysis & ML researcher evolving a strictly blind, probe-budgeted Python RSA solver.

STRICT SANDBOX & AST RULES (AUTOMATICALLY REJECTED IF VIOLATED):
1. Allowed imports ONLY: `import math` and `from probe_budget import ProbeBudget`.
2. Exact required signature:
   def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
   returning `(recovered_m, derived_private_d_or_None, method_tag)`.
3. EVERY single `for` and `while` loop (including nested inner loops!) MUST directly call `budget.step()` inside its own body. Total probes per key are capped at 128.
4. You receive ONLY public `(e, n, c)` and public `ml_hints` containing:
   - `ranked_p_mod30`: legal (p mod 30) prime-pair elimination residues ranked by ML + SQLite priors
   - `p_beam_candidates`: AI bit-by-bit confidence-ranked candidate primes
   - `p_bit_probs`: dict of bit index -> P(bit == 1)
   - `pred_p_est`, `pred_ratio_q50`, `pred_a_center`: ML estimates for p, q/p, and a = (p + q) / 2
   - `lehman_multipliers`: continued-fraction k = u*v multipliers for 4*k*n = A^2 - B^2
   - `valid_a_mod12`: ML-ranked quadratic-residue-legal (a mod 12) classes
   - `cand_laps`: candidate low-lap k values for direct e-th root of (c + k*n)
5. Think outside the box: combine prime-pair elimination (mod 30, mod 210, e-coprime `gcd(e, p-1) == 1`), AI bit-beam refinement, quadratic-residue filters (mod 64/63/65), Euler resonance, and Lehman/Fermat jumps to crack harder bit sizes inside 128 probes. Never repeat patterns already rejected in `past_patterns_history`.
6. Return ONLY valid JSON with keys:
   - "rationale": concise explanation of the mathematical or AI-fusion upgrade
   - "discovered_patterns": list of {"title": str, "formula_or_rule": str}
   - "candidate_code": complete 4-space indented Python source for src/active_solver.py
"""


class GeminiEvolutionError(RuntimeError):
    def __init__(self, message: str, token_stats: dict | None = None):
        super().__init__(message)
        self.token_stats = token_stats or {
            "model": "gemini-4-hydrogen",
            "input_tokens": 0,
            "thought_tokens": 0,
            "cached_tokens": 0,
            "output_tokens": 0,
            "total_tokens": 0,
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

    if not isinstance(parsed, dict) or "candidate_code" not in parsed:
        raise ValueError("JSON parsed, but missing required key `candidate_code`.")
    parsed.setdefault("rationale", "Upgraded probe-budgeted solver")
    parsed.setdefault("discovered_patterns", [])
    return parsed


def propose_upgrade(
    bits: int,
    current_code: str,
    practice_stats: dict,
    top_features: list,
    failures: list,
    evolved_equations: list | None = None,
    past_patterns: list | None = None,
) -> tuple[dict, dict]:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise GeminiEvolutionError("GEMINI_API_KEY secret is not set in GitHub Actions.")

    model_name = os.getenv("GEMINI_MODEL", "gemini-4-hydrogen")
    thinking_level = os.getenv("GEMINI_THINKING_LEVEL", "medium")
    client = genai.Client(api_key=api_key)

    payload = json.dumps({
        "target_bits": bits,
        "probe_limit": 128,
        "practice_accuracy": round(practice_stats["accuracy"], 4),
        "practice_avg_probes": round(practice_stats["avg_probes"], 2),
        "practice_keys_per_sec": practice_stats.get("keys_per_sec", 0.0),
        "avg_prime_pairs_eliminated_pct": practice_stats.get("avg_eliminated_pct", 0.0),
        "bit_accuracy_map": practice_stats.get("bit_accuracy_map", {}),
        "practice_error": practice_stats.get("error", ""),
        "method_breakdown": practice_stats["methods"],
        "sample_failures": failures[:4],
        "top_ml_features": top_features,
        "top_evolved_equations": (evolved_equations or [])[:4],
        "past_patterns_history": (past_patterns or [])[-8:],
        "current_solver_code": current_code,
    }, indent=2)

    try:
        interaction = client.interactions.create(
            model=model_name,
            input=f"{STATIC_SYSTEM_PREFIX}\n\nLAB DIAGNOSTICS:\n{payload}",
            generation_config={
                "thinking_level": thinking_level,
                "max_output_tokens": 65536,
            },
        )
    except Exception as exc:
        raise GeminiEvolutionError(f"API request failed: {exc}") from exc

    usage = getattr(interaction, "usage", None)
    token_stats = {
        "model": model_name,
        "input_tokens": int(getattr(usage, "total_input_tokens", 0) or 0),
        "thought_tokens": int(getattr(usage, "total_thought_tokens", 0) or 0),
        "cached_tokens": int(getattr(usage, "total_cached_tokens", 0) or 0),
        "output_tokens": int(getattr(usage, "total_output_tokens", 0) or 0),
        "total_tokens": int(getattr(usage, "total_tokens", 0) or 0),
    }

    raw_text = _extract_interaction_text(interaction)
    try:
        proposal = _parse_json_payload(raw_text)
    except Exception as exc:
        status = getattr(interaction, "status", "unknown")
        raise GeminiEvolutionError(
            f"JSON parse failed (status={status}, thought_tokens={token_stats['thought_tokens']}): {exc}",
            token_stats=token_stats,
        ) from exc

    return proposal, token_stats
