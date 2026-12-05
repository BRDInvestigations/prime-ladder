import ast
import hashlib
import json
import math
import random
import subprocess
import sys
import sqlite3
import tempfile
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor, HistGradientBoostingClassifier
from sklearn.linear_model import Ridge
from sympy import isprime, jacobi_symbol, nextprime, prevprime

from db import (
    get_mod210_priors,
    get_prime_elimination_priors,
    record_mod210_batch,
    record_prime_elimination_batch,
    save_evolved_equation,
)
from prime_atlas import (
    get_prime_candidates_near,
    legal_prime_pairs_mod210,
    prime_to_sequence_index,
    safe_log_ratio,
    safe_mantissa,
    safe_ratio,
    scale_big_int,
    sequence_index_to_prime_est,
)

COPRIME_30 = (1, 7, 11, 13, 17, 19, 23, 29)
EXPONENTS = (3, 5, 7, 11, 13, 17, 23, 29, 257)
SQUAREFREE_K_CANDIDATES = (
    1, 3, 5, 7, 11, 13, 15, 17, 19, 21, 23, 29,
    33, 35, 39, 43, 51, 55, 57, 65, 77, 85, 91, 105,
)
ALLOWED_SOLVER_IMPORTS = {"math", "probe_budget"}
ALLOWED_STRATEGY_IMPORTS = {"math"}
METERED_BUDGET_METHODS = {
    "step", "gcd", "powmod", "lucas_v", "ecm_curve", "ecm_mul", "gf2_combine",
    "qs_entangle_k", "qs_entangle_dual", "siqs_compress_factor", "algebraic_shrink",
}
FORBIDDEN_SECRET_KEYS = {"p", "q", "d", "phi", "m", "k_laps", "kd_wrap"}
STRATEGY_PATH = Path("src/ml_strategies.py")
EVOLVED_FORMULA_PATH = Path("data/evolved_formula.json")
ATLAS_DB_PATH = Path("data/rsa_lab.db")

try:
    import probe_budget as _pb
except Exception:
    _pb = None
FAIR_PROBE_LIMIT = 2048
MAX_HEAVY_OPS_PER_LOOP = 18


def _safe_math_import(name, globals=None, locals=None, fromlist=(), level=0):
    if name == "math":
        return math
    raise ImportError(f"Blocked import in strategy sandbox: {name}")


_SAFE_STRATEGY_BUILTINS = {
    "__import__": _safe_math_import,
    "abs": abs,
    "all": all,
    "any": any,
    "bin": bin,
    "bool": bool,
    "dict": dict,
    "divmod": divmod,
    "enumerate": enumerate,
    "filter": filter,
    "float": float,
    "hex": hex,
    "int": int,
    "isinstance": isinstance,
    "len": len,
    "list": list,
    "map": map,
    "max": max,
    "min": min,
    "pow": pow,
    "range": range,
    "reversed": reversed,
    "round": round,
    "set": set,
    "sorted": sorted,
    "str": str,
    "sum": sum,
    "tuple": tuple,
    "zip": zip,
    "Exception": Exception,
    "ValueError": ValueError,
    "TypeError": TypeError,
    "ZeroDivisionError": ZeroDivisionError,
}


def validate_strategy_safety(code: str) -> tuple[bool, str]:
    """AST security gate for auto-evolved src/ml_strategies.py code (import math only)."""
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc}"

    defined_funcs = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            defined_funcs.add(node.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_STRATEGY_IMPORTS:
                    return False, f"Blocked strategy import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_STRATEGY_IMPORTS:
                return False, f"Blocked strategy import-from: {node.module}"
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            return False, f"Blocked dunder attribute in strategy: {node.attr}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"open", "eval", "exec", "__import__", "compile", "getattr", "setattr"}:
                return False, f"Blocked builtin in strategy: {node.func.id}"

    required = {"extract_custom_features", "refine_hints_from_public"}
    missing = required - defined_funcs
    if missing:
        return False, f"Strategy missing required function(s): {sorted(missing)}"
    return True, "OK"


def load_strategy_functions(strategy_code: str | None = None):
    """Safely loads (extract_custom_features, refine_hints_from_public) from disk or candidate string."""
    code = strategy_code if strategy_code is not None else STRATEGY_PATH.read_text()
    safe, reason = validate_strategy_safety(code)
    if not safe:
        raise ValueError(f"Unsafe ml_strategies code: {reason}")

    namespace = {"__builtins__": _SAFE_STRATEGY_BUILTINS}
    exec(compile(code, "<ml_strategies>", "exec"), namespace)
    extract_fn = namespace["extract_custom_features"]
    refine_fn = namespace["refine_hints_from_public"]

    vals, names = extract_fn(7, 77, 51)
    if not isinstance(vals, (list, tuple)) or not isinstance(names, (list, tuple)) or len(vals) != len(names) or len(vals) < 4:
        raise ValueError("extract_custom_features must return matching non-empty (values, names) lists.")
    test_refined = refine_fn(7, 77, 51, {"p_beam_candidates": [7], "pred_p_est": 7})
    if not isinstance(test_refined, dict):
        raise ValueError("refine_hints_from_public must return a dict.")
    return extract_fn, refine_fn, names


def legal_prime_pairs_mod30(n: int, e: int) -> tuple[list[tuple[int, int]], float]:
    n, e = int(n), int(e)
    n30 = n % 30
    if n % 3 == 0:
        return [(3, (n // 3) % 30)], 99.5
    if n % 5 == 0:
        return [(5, (n // 5) % 30)], 99.5

    pairs: list[tuple[int, int]] = []
    seen = set()
    for r1 in COPRIME_30:
        for r2 in COPRIME_30:
            if (r1 * r2) % 30 == n30:
                pair = (min(r1, r2), max(r1, r2))
                if pair not in seen:
                    seen.add(pair)
                    pairs.append(pair)

    mod30_survival = len(pairs) / 120.0
    e_survival = ((e - 2) / (e - 1)) ** 2 if (e >= 3 and isprime(e)) else 1.0
    crossed_off_pct = max(0.0, min(99.9, (1.0 - mod30_survival * e_survival) * 100.0))
    return pairs, crossed_off_pct


class _ConstModel:
    def __init__(self, value: int):
        self.value = int(value)
        self.classes_ = np.array([self.value])

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        return np.ones((len(X), 1), dtype=float)


class SealedChallengeVault:
    """
    Cryptographic blind referee (2048-bit safe): strips (p, q, phi, d, m) BEFORE ML inference
    and solver execution, locking them behind SHA-256 hashes until blind decryption finishes.
    """
    def __init__(self, full_records: list[dict]):
        self.public_challenges: list[dict] = []
        self._private_vault: dict[int, dict] = {}

        for idx, rec in enumerate(full_records):
            seal_raw = f"{rec['p']}:{rec['q']}:{rec['d']}:{rec['m']}:{rec['n']}"
            seal_hash = hashlib.sha256(seal_raw.encode()).hexdigest()[:16]
            self.public_challenges.append({
                "id": idx,
                "e": rec["e"],
                "n": rec["n"],
                "c": rec["c"],
            })
            self._private_vault[idx] = {
                "p": rec["p"],
                "q": rec["q"],
                "phi": rec["phi"],
                "d": rec["d"],
                "m": rec["m"],
                "vault_hash": seal_hash,
            }

    def verify_after_decryption(
        self,
        solver_outputs: list[dict],
        hints_used: list[dict],
        elapsed_s: float,
    ) -> dict:
        solved = 0
        total_probes = 0
        total_elim = 0.0
        methods: dict[str, int] = {}
        failures: list[dict] = []
        audit_traces: list[dict] = []
        bit_hits: dict[str, list[int]] = {}

        for out_row, pub, hint in zip(solver_outputs, self.public_challenges, hints_used):
            secret = self._private_vault[pub["id"]]
            m_rec, d_rec = out_row["m"], out_row["d"]
            tag, used = out_row["tag"], out_row["probes"]

            total_probes += used
            total_elim += float(hint.get("crossed_off_pct", 0.0))

            for b_key, prob_one in hint.get("p_bit_probs", {}).items():
                b_idx = int(b_key)
                true_bit = (secret["p"] >> b_idx) & 1
                pred_bit = 1 if prob_one >= 0.5 else 0
                bit_hits.setdefault(f"b{b_idx}", []).append(1 if pred_bit == true_bit else 0)

            pub_ok = m_rec is not None and pow(m_rec, pub["e"], pub["n"]) == pub["c"]
            vault_ok = pub_ok and (m_rec == secret["m"]) and (d_rec is None or d_rec == secret["d"])
            methods[tag] = methods.get(tag, 0) + 1

            if vault_ok:
                solved += 1
            elif len(failures) < 5:
                failures.append({
                    "e": pub["e"], "n": pub["n"], "c": pub["c"],
                    "true_p": secret["p"], "true_q": secret["q"],
                    "true_ratio": round(safe_ratio(secret["q"], secret["p"]), 4),
                    "pred_ratio_q50": round(float(hint.get("pred_ratio_q50", 1.0)), 4),
                    "probes_used": used, "reason": tag,
                })

            if len(audit_traces) < 3:
                audit_traces.append({
                    "e": pub["e"], "n": pub["n"], "c": pub["c"],
                    "ml_hint_summary": (
                        f"elim={hint.get('crossed_off_pct', 0.0):.1f}%, "
                        + (
                            f"comp_z={float(hint['compression_z']):+.2f}, tail_z={float(hint.get('tail_risk_z', 0.0)):+.2f}, blind_z={float(hint.get('blindspot_z', 0.0)):+.2f}"
                            if "compression_z" in hint
                            else f"sq_k={hint.get('squfof_multipliers', [])[:3]}, lucas_P={hint.get('lucas_seeds', [])[:2]}"
                        )
                    ),
                    "method_used": tag,
                    "probes_used": used,
                    "recovered_m": m_rec,
                    "recovered_d": d_rec,
                    "vault_hash": secret["vault_hash"],
                    "unsealed_p": secret["p"],
                    "unsealed_q": secret["q"],
                    "unsealed_d": secret["d"],
                    "unsealed_m": secret["m"],
                    "verified_match": 1 if vault_ok else 0,
                })

        n_cases = max(1, len(self.public_challenges))
        bit_acc_map = {k: round(sum(v) / len(v), 3) for k, v in sorted(bit_hits.items(), key=lambda kv: int(kv[0][1:]))}
        return {
            "ok": True,
            "accuracy": solved / n_cases,
            "avg_probes": total_probes / n_cases,
            "keys_per_sec": round(n_cases / max(elapsed_s, 1e-4), 1),
            "avg_eliminated_pct": round(total_elim / n_cases, 2),
            "bit_accuracy_map": bit_acc_map,
            "methods": methods,
            "failures": failures,
            "audit_traces": audit_traces,
        }


def _pick_prime_in_range(rng: random.Random, lo: int, hi: int) -> int | None:
    lo = max(3, int(lo))
    hi = int(hi)
    if lo > hi:
        return None
    seed_val = rng.randint(lo, hi)
    cand = int(nextprime(seed_val - 1))
    if cand <= hi:
        return cand
    if seed_val > lo:
        cand2 = int(prevprime(seed_val + 1))
        if cand2 >= lo:
            return cand2
    return None


def generate_single_keypair_for_message(bits: int, m_val: int, seed: int | None = None) -> dict:
    """Generates a valid B-bit RSA keypair with n > m_val (works up to 2048-bit+)."""
    rng = random.Random(seed)
    low_n = max(1 << (bits - 1), int(m_val) + 2)
    high_n = (1 << bits) - 1
    sqrt_high = max(7, math.isqrt(high_n))
    half_lo = max(3, 1 << max(1, (bits // 2) - 3))

    for attempt in range(4000):
        lo_p = half_lo if (attempt < 2800 and half_lo < sqrt_high) else 3
        p = _pick_prime_in_range(rng, lo_p, sqrt_high)
        if p is None:
            continue
        q_min = max(p + 2, (low_n + p - 1) // p)
        q_max = high_n // p
        q = _pick_prime_in_range(rng, q_min, q_max)
        if q is None or p == q:
            continue
        n = p * q
        if not (low_n <= n <= high_n) or math.gcd(m_val, n) != 1:
            continue
        phi = (p - 1) * (q - 1)
        valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
        if not valid_es:
            continue
        e = rng.choice(valid_es)
        d = pow(e, -1, phi)
        c = pow(m_val, e, n)
        return {
            "p": min(p, q), "q": max(p, q), "phi": phi,
            "e": e, "d": d, "n": n, "m": m_val, "c": c,
        }
    raise RuntimeError(f"Could not find a {bits}-bit RSA modulus above m={m_val}.")


def _build_record(rng: random.Random, p: int, q: int) -> dict | None:
    p, q = min(int(p), int(q)), max(int(p), int(q))
    n = p * q
    phi = (p - 1) * (q - 1)
    valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
    if not valid_es:
        return None
    e = rng.choice(valid_es)
    d = pow(e, -1, phi)

    if rng.random() < 0.12 and e <= 7:
        log_cap = (math.log(18) + math.log(n)) / float(e)
        if log_cap < 50.0:
            max_m = max(3, int(math.exp(log_cap)))
            m = rng.randint(2, min(n - 1, max_m))
        else:
            m = rng.randint(2, n - 1)
    else:
        m = rng.randint(2, n - 1)

    if math.gcd(m, n) != 1:
        return None

    c = pow(m, e, n)
    _, elim_pct_210 = legal_prime_pairs_mod210(n, e)
    low_lap = 0
    if e <= 7 and (m.bit_length() * e) <= (n.bit_length() + 5):
        if (m ** e) // n < 16:
            low_lap = 1

    root = math.isqrt(n)
    p_seq_idx = prime_to_sequence_index(p)
    max_seq_idx = max(1, prime_to_sequence_index(root))
    p_idx_frac = math.log(p_seq_idx + 1.0) / max(1.0, math.log(max_seq_idx + 2.0))

    return {
        "n": n, "e": e, "c": c,
        "p": p, "q": q, "phi": phi, "d": d, "m": m,
        "log_ratio": safe_log_ratio(q, p),
        "p_idx_frac": min(1.0, max(0.0, p_idx_frac)),
        "a_mod12": ((p + q) // 2) % 12,
        "kd_wrap": (e * d - 1) // phi,
        "low_lap": low_lap,
        "crossed_off_pct": elim_pct_210,
    }


def generate_bit_splits(bits: int, target_unique_n: int = 360, seed: int = 42):
    rng = random.Random(seed + bits * 1009)
    low_n, high_n = 1 << (bits - 1), (1 << bits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    unique_pairs: dict[int, tuple[int, int]] = {}
    if bits <= 10:
        primes = [x for x in range(3, high_n // 3 + 1, 2) if isprime(x)]
        for i, p in enumerate(primes):
            if p * p >= high_n:
                break
            for q in primes[i + 1:]:
                n = p * q
                if n > high_n:
                    break
                if n >= low_n:
                    phi = (p - 1) * (q - 1)
                    if any(math.gcd(e, phi) == 1 and pow(e, -1, phi) != e for e in EXPONENTS):
                        unique_pairs[n] = (p, q)
    else:
        max_p_bits = max(3, bits // 2)
        attempts = 0
        while len(unique_pairs) < target_unique_n and attempts < target_unique_n * 30:
            attempts += 1
            if bits >= 18 and (attempts % 4) != 0:
                p_bits = rng.randint(max(6, max_p_bits - 4), max_p_bits)
            elif bits >= 18:
                p_bits = rng.randint(max(6, max_p_bits // 2), max_p_bits)
            else:
                p_bits = rng.randint(2, max_p_bits)

            p_lo = max(3, 1 << (p_bits - 1))
            p_hi = min(sqrt_high, (1 << p_bits) - 1)
            p = _pick_prime_in_range(rng, p_lo, p_hi)
            if p is None:
                continue
            q_min = max(p + 2, (low_n + p - 1) // p)
            q_max = high_n // p
            q = _pick_prime_in_range(rng, q_min, q_max)
            if q is None or p == q:
                continue
            n = p * q
            if low_n <= n <= high_n:
                unique_pairs[n] = (min(p, q), max(p, q))

    moduli = list(unique_pairs.keys())
    rng.shuffle(moduli)
    if len(moduli) > target_unique_n:
        moduli = moduli[:target_unique_n]

    if len(moduli) < 15:
        all_rows, seen_chal = [], set()
        for _ in range(max(120, len(moduli) * 35)):
            n = rng.choice(moduli)
            rec = _build_record(rng, *unique_pairs[n])
            if rec and (rec["n"], rec["e"], rec["m"]) not in seen_chal:
                seen_chal.add((rec["n"], rec["e"], rec["m"]))
                all_rows.append(rec)
        rng.shuffle(all_rows)
        i_tr, i_va = int(len(all_rows) * 0.60), int(len(all_rows) * 0.80)
        return all_rows[:i_tr], all_rows[i_tr:i_va], all_rows[i_va:]

    i_tr, i_va = int(len(moduli) * 0.60), int(len(moduli) * 0.80)

    def build_many(n_list: list[int], msgs_per_n: int) -> list[dict]:
        rows = []
        for n in n_list:
            for _ in range(msgs_per_n):
                rec = _build_record(rng, *unique_pairs[n])
                if rec:
                    rows.append(rec)
        return rows

    return (
        build_many(moduli[:i_tr], msgs_per_n=2),
        build_many(moduli[i_tr:i_va], msgs_per_n=1),
        build_many(moduli[i_va:], msgs_per_n=1),
    )


def extract_public_features(pub_packet: dict, extract_fn) -> list[float]:
    leaked = FORBIDDEN_SECRET_KEYS.intersection(pub_packet.keys())
    if leaked:
        raise AssertionError(f"SECURITY VIOLATION: Secret field(s) {leaked} leaked into public feature extractor!")

    vals, _ = extract_fn(int(pub_packet["e"]), int(pub_packet["n"]), int(pub_packet["c"]))
    return [0.0 if (math.isnan(float(v)) or math.isinf(float(v))) else float(v) for v in vals]


def _public_terminals(pub: dict) -> dict[str, float]:
    n, e, c = int(pub["n"]), int(pub["e"]), int(pub["c"])
    r = max(1, math.isqrt(n))
    rem_sq = n - r * r
    res = pow(c, n + 1, n)
    return {
        "r_norm": safe_mantissa(r),
        "sq_gap": safe_ratio(rem_sq, r),
        "n_mod30": float(n % 30) / 30.0,
        "n_mod24": float(n % 24) / 24.0,
        "n_mod210": float(n % 210) / 210.0,
        "xor_r": safe_ratio((n ^ c) % max(2, r), r),
        "euler_res": safe_ratio(res, n),
        "c_ratio": safe_ratio(c, n),
        "pop_diff": float(n.bit_count() - c.bit_count()) / float(max(1, n.bit_length())),
        "e_inv": 1.0 / float(e),
        "jac_c": float(jacobi_symbol(c, n)) if (n & 1) == 1 else 0.0,
        "n_mod7": float(n % 7) / 7.0,
    }


def _safe_corr(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 4 or np.std(x) < 1e-9 or np.std(y) < 1e-9:
        return 0.0
    val = float(np.corrcoef(x, y)[0, 1])
    return 0.0 if math.isnan(val) else abs(val)


_SYM_UN_OPS = {
    "log1p": lambda a: np.log1p(np.abs(a)),
    "sq":    lambda a: np.clip(a, -50.0, 50.0) ** 2,
    "sqrt":  lambda a: np.sqrt(np.abs(a) + 1e-9),
    "inv":   lambda a: 1.0 / (np.abs(a) + 0.25),
    "tanh":  lambda a: np.tanh(np.clip(a, -20.0, 20.0)),
}
_SYM_BIN_OPS = {
    "+":       lambda a, b: a + b,
    "-":       lambda a, b: a - b,
    "*":       lambda a, b: np.clip(a, -50.0, 50.0) * np.clip(b, -50.0, 50.0),
    "/+":      lambda a, b: a / (np.abs(b) + 0.20),
    "diff_sq": lambda a, b: np.clip(a - b, -50.0, 50.0) ** 2,
    "min":     lambda a, b: np.minimum(a, b),
    "max":     lambda a, b: np.maximum(a, b),
}


def _enrich_spectral_features(f: dict[str, float]) -> dict[str, float]:
    """
    v16.1 Spectral Smoothness & Modular Interaction Invariants (100% public n only):
      - `m8_ks_gap`:  captures the non-linear n%8 in {3,7} multiplier penalty
      - `band_geom`:  geometric mean across prime bands 1..4 (multiplicative Dickman bottleneck)
      - `min_band`:   weakest prime-band QR density (catches band-collapse blindspots)
      - `band_tilt`:  spectral decay slope (d1 - d4) across finite sieve widths
      - `w_total`:    total weighted prime-band energy (w1 + w2 + w3 + w4)
      - `w_ratio_21` / `w_ratio_31`: mid-band to small-band smoothness energy ratios
    """
    out = dict(f)
    d1 = float(f.get("d1", 0.5))
    d2 = float(f.get("d2", 0.5))
    d3 = float(f.get("d3", 0.5))
    d4 = float(f.get("d4", 0.5))
    w1 = float(f.get("w1", 0.0))
    w2 = float(f.get("w2", 0.0))
    w3 = float(f.get("w3", 0.0))
    w4 = float(f.get("w4", 0.0))
    ks_q = float(f.get("ks_quad", 7.3))
    nm37 = float(f.get("n_m8_37", 0.0))
    out["band_geom"] = round((max(1e-4, d1 * d2 * d3 * d4)) ** 0.25, 5)
    out["min_band"] = round(min(d1, d2, d3, d4), 5)
    out["band_tilt"] = round(d1 - d4, 5)
    out["w_total"] = round(w1 + w2 + w3 + w4, 5)
    out["w_ratio_21"] = round(w2 / (w1 + 0.20), 5)
    out["w_ratio_31"] = round(w3 / (w1 + 0.20), 5)
    out["m8_ks_gap"] = round(nm37 * max(0.0, 7.80 - ks_q), 5)
    return out


def _eval_sym_tree_vec(tree, mat: dict[str, np.ndarray]) -> np.ndarray:
    kind = tree[0]
    if kind == "var":
        return mat[tree[1]]
    if kind == "un":
        return _SYM_UN_OPS[tree[1]](_eval_sym_tree_vec(tree[2], mat))
    return _SYM_BIN_OPS[tree[1]](_eval_sym_tree_vec(tree[2], mat), _eval_sym_tree_vec(tree[3], mat))


def _eval_sym_tree_scalar(tree, feat: dict[str, float]) -> float:
    kind = tree[0]
    if kind == "var":
        return float(feat.get(tree[1], 0.0))
    if kind == "un":
        a = _eval_sym_tree_scalar(tree[2], feat)
        op = tree[1]
        if op == "log1p":
            return math.log1p(abs(a))
        if op == "sq":
            a = max(-50.0, min(50.0, a))
            return a * a
        if op == "sqrt":
            return math.sqrt(abs(a) + 1e-9)
        if op == "tanh":
            return math.tanh(max(-20.0, min(20.0, a)))
        return 1.0 / (abs(a) + 0.25)
    a = _eval_sym_tree_scalar(tree[2], feat)
    b = _eval_sym_tree_scalar(tree[3], feat)
    op = tree[1]
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return max(-50.0, min(50.0, a)) * max(-50.0, min(50.0, b))
    if op == "/+":
        return a / (abs(b) + 0.20)
    if op == "min":
        return a if a < b else b
    if op == "max":
        return a if a > b else b
    d = max(-50.0, min(50.0, a - b))
    return d * d


def _sym_tree_str(tree) -> str:
    kind = tree[0]
    if kind == "var":
        return str(tree[1])
    if kind == "un":
        return f"{tree[1]}({_sym_tree_str(tree[2])})"
    return f"({_sym_tree_str(tree[2])} {tree[1]} {_sym_tree_str(tree[3])})"


def _sym_tree_size(tree) -> int:
    if tree[0] == "var":
        return 1
    if tree[0] == "un":
        return 1 + _sym_tree_size(tree[2])
    return 1 + _sym_tree_size(tree[2]) + _sym_tree_size(tree[3])


def _sym_tree_to_json(tree):
    if tree[0] == "var":
        return ["var", str(tree[1])]
    if tree[0] == "un":
        return ["un", str(tree[1]), _sym_tree_to_json(tree[2])]
    return ["bin", str(tree[1]), _sym_tree_to_json(tree[2]), _sym_tree_to_json(tree[3])]


def _signed_corr(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 8 or not np.all(np.isfinite(x)):
        return 0.0
    sx, sy = float(np.std(x)), float(np.std(y))
    if sx < 1e-9 or sy < 1e-9:
        return 0.0
    c = float(np.corrcoef(x, y)[0, 1])
    return 0.0 if math.isnan(c) else c


def _evolve_mdl_single(
    mat: dict[str, np.ndarray],
    y: np.ndarray,
    tr_idx: np.ndarray,
    va_idx: np.ndarray,
    seed: int = 42,
    gens: int = 5,
    pop_size: int = 84,
) -> dict | None:
    """
    Minimum-Description-Length (MDL) Symbolic Regression:
    Penalizes tree size alongside correlation so genetic search invents compact,
    generalizable laws (e.g. `inv((ks_quad + d1))`, `inv(sq(ks_quad))`) and validates
    them strictly on the unseen 20% holdout split.
    """
    rg = random.Random(seed)
    tr_m = {k: v[tr_idx] for k, v in mat.items()}
    va_m = {k: v[va_idx] for k, v in mat.items()}
    y_tr, y_va = y[tr_idx], y[va_idx]
    tkeys = list(mat.keys())
    u_ops = list(_SYM_UN_OPS.keys())
    b_ops = list(_SYM_BIN_OPS.keys())

    pop: list = [("var", k) for k in tkeys]
    while len(pop) < pop_size:
        if rg.random() < 0.22:
            pop.append(("un", rg.choice(u_ops), ("var", rg.choice(tkeys))))
        else:
            k1, k2 = rg.sample(tkeys, 2)
            pop.append(("bin", rg.choice(b_ops), ("var", k1), ("var", k2)))

    def _rank(trees):
        scored = []
        seen = set()
        for t in trees:
            s = _sym_tree_str(t)
            if s in seen:
                continue
            seen.add(s)
            sz = _sym_tree_size(t)
            if sz > 9:
                continue
            v_tr = _eval_sym_tree_vec(t, tr_m)
            r = _signed_corr(v_tr, y_tr)
            mdl = abs(r) - 0.006 * max(0, sz - 1)
            scored.append((mdl, abs(r), r, sz, t, v_tr))
        scored.sort(key=lambda x: x[0], reverse=True)
        return scored

    scored = _rank(pop)
    for _ in range(gens):
        elites = [x[4] for x in scored[:14]]
        nxt = list(elites)
        for et in elites[:9]:
            for _ in range(4):
                if rg.random() < 0.22 and _sym_tree_size(et) <= 6:
                    nxt.append(("un", rg.choice(u_ops), et))
                elif rg.random() < 0.65 and _sym_tree_size(et) <= 7:
                    kn = rg.choice(tkeys)
                    nxt.append(("bin", rg.choice(b_ops), et, ("var", kn)) if rg.random() < 0.5 else ("bin", rg.choice(b_ops), ("var", kn), et))
                else:
                    ot = rg.choice(elites)
                    if _sym_tree_size(et) + _sym_tree_size(ot) + 1 <= 9:
                        nxt.append(("bin", rg.choice(b_ops), et, ot))
        for _ in range(16):
            k1, k2 = rg.sample(tkeys, 2)
            nxt.append(("bin", rg.choice(b_ops), ("var", k1), ("var", k2)))
        scored = _rank(nxt)

    best_out = None
    best_key = (-1e9, -1e9)
    for _, _, r_tr, sz, t, v_tr in scored[:8]:
        v_va = _eval_sym_tree_vec(t, va_m)
        r_va = _signed_corr(v_va, y_va)
        if r_tr * r_va <= 0.0:
            continue
        mu_x = float(np.mean(v_tr))
        sd_x = float(np.std(v_tr)) or 1.0
        z_tr = (v_tr - mu_x) / sd_x
        z_va = (v_va - mu_x) / sd_x
        slope = float(np.cov(z_tr, y_tr, bias=True)[0, 1])
        intercept = float(np.mean(y_tr))
        pred_va = intercept + slope * z_va
        ss_tot = float(np.sum((y_va - intercept) ** 2)) or 1.0
        oos_r2 = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
        cand_key = (oos_r2, abs(r_va))
        if cand_key > best_key:
            best_key = cand_key
            best_out = {
                "expr": _sym_tree_str(t),
                "tree": _sym_tree_to_json(t),
                "nodes": sz,
                "train_r": round(abs(r_tr), 4),
                "val_r": round(abs(r_va), 4),
                "oos_r2": round(oos_r2, 4),
                "mu": round(mu_x, 6),
                "sd": round(sd_x, 6),
                "sign": 1.0 if slope >= 0.0 else -1.0,
                "slope": round(slope, 6),
                "intercept": round(intercept, 6),
                "pred_tr": intercept + slope * z_tr,
                "pred_va": pred_va,
            }
    return best_out


def _load_frontier_siqs_rows(db_path: Path = ATLAS_DB_PATH, limit: int = 540) -> list[dict]:
    """
    Reads recent cataloged SIQS/frontier rows directly from SQLite for symbolic physics evolution.
    Prioritizes native v16 (`c192_v16`) rows once >= 100 exist so legacy C128 clamping artifacts
    can never contaminate the v16.0 MDL Formula Brain.
    """
    if not db_path.exists():
        return []
    try:
        conn = sqlite3.connect(str(db_path))
        cur = conn.cursor()
        v16_rows = cur.execute(
            "SELECT cycle_id, bits, outcome, method_used, probes_used, n FROM number_discovery_atlas "
            "WHERE (method_used LIKE 'siqs_c192_v1%' OR (outcome = 'FAILED' AND cycle_id >= 236)) AND bits >= 110 "
            "ORDER BY obs_id DESC LIMIT ?",
            (int(limit),),
        ).fetchall()
        if len(v16_rows) >= 100:
            rows = v16_rows
        else:
            rows = cur.execute(
                "SELECT cycle_id, bits, outcome, method_used, probes_used, n FROM number_discovery_atlas "
                "WHERE (method_used LIKE 'siqs_%' OR outcome = 'FAILED') AND bits >= 110 "
                "ORDER BY obs_id DESC LIMIT ?",
                (int(limit),),
            ).fetchall()
        conn.close()
        return [
            {
                "cycle_id": int(cid or 0),
                "bits": int(b),
                "outcome": str(o),
                "method_used": str(m),
                "probes_used": float(p or 2048.0),
                "n": str(n),
            }
            for cid, b, o, m, p, n in rows
            if str(n).isdigit() and float(p or 0.0) > 24.0
        ]
    except Exception:
        return []


def _load_active_evolved_formula(path: Path = EVOLVED_FORMULA_PATH) -> dict | None:
    if not path.exists():
        return None
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
        # Auto-retire pre-v16.0 formula packs (which learned the legacy 123-bit ln_k M-clamp artifact)
        if (
            isinstance(obj, dict)
            and obj.get("verified")
            and str(obj.get("version", "")).startswith(("16.", "17.", "18."))
            and isinstance(obj.get("compression_law"), dict)
        ):
            return obj
    except Exception:
        pass
    return None


def _fit_spectral_ridge_law(
    mat: dict[str, np.ndarray],
    y: np.ndarray,
    tr_idx: np.ndarray,
    va_idx: np.ndarray,
    term_names: list[str],
) -> dict | None:
    """
    Fits an L2-regularized Spectral Ridge smoothness model over all 21 public invariants
    and validates strictly out-of-sample on the unseen holdout split.
    """
    try:
        X = np.column_stack([mat[k] for k in term_names])
        X_tr, X_va = X[tr_idx], X[va_idx]
        y_tr, y_va = y[tr_idx], y[va_idx]
        mu = np.mean(X_tr, axis=0)
        sd = np.std(X_tr, axis=0)
        sd = np.where(sd < 1e-8, 1.0, sd)
        Z_tr = (X_tr - mu) / sd
        Z_va = (X_va - mu) / sd
        model = Ridge(alpha=6.0).fit(Z_tr, y_tr)
        pred_tr = model.predict(Z_tr)
        pred_va = model.predict(Z_va)
        ss_tot = float(np.sum((y_va - float(np.mean(y_tr))) ** 2)) or 1.0
        oos_r2 = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
        val_r = abs(_signed_corr(pred_va, y_va))
        if oos_r2 < 0.20 or val_r < 0.40:
            return None
        p_mu = float(np.mean(pred_tr))
        p_sd = float(np.std(pred_tr)) or 1.0
        return {
            "keys": list(term_names),
            "mu": [round(float(v), 6) for v in mu],
            "sd": [round(float(v), 6) for v in sd],
            "coef": [round(float(v), 6) for v in model.coef_],
            "intercept": round(float(model.intercept_), 6),
            "pred_mu": round(p_mu, 6),
            "pred_sd": round(p_sd, 6),
            "oos_r2": round(oos_r2, 4),
            "val_r": round(val_r, 4),
            "pred_va": pred_va,
        }
    except Exception:
        return None


def _fit_boosted_stumps_law(
    mat: dict[str, np.ndarray],
    y: np.ndarray,
    tr_idx: np.ndarray,
    va_idx: np.ndarray,
    term_names: list[str],
    n_stumps: int = 20,
    lr: float = 0.16,
) -> dict | None:
    """
    v17.0 Pure-JSON Boosted Decision-Stump Smoothness Regressor:
    Captures non-linear threshold interactions (e.g. low ks_quad + n%8 in {3,7} + band collapses)
    with zero pickle files and <0.1 ms scalar inference per key.
    """
    try:
        X = np.column_stack([mat[k] for k in term_names])
        X_tr, X_va = X[tr_idx], X[va_idx]
        y_tr, y_va = y[tr_idx], y[va_idx]
        base = float(np.mean(y_tr))
        res = y_tr - base
        stumps: list[list] = []
        n_f = X_tr.shape[1]
        for _ in range(n_stumps):
            best_sse = 1e18
            best_s = None
            for fi in range(n_f):
                col = X_tr[:, fi]
                qs = np.unique(np.quantile(col, [0.15, 0.30, 0.50, 0.70, 0.85]))
                for thr in qs:
                    m_l = col <= thr
                    nl = int(np.sum(m_l))
                    nr = len(col) - nl
                    if nl < 8 or nr < 8:
                        continue
                    vl = float(np.mean(res[m_l]))
                    vr = float(np.mean(res[~m_l]))
                    sse = float(np.sum((res[m_l] - vl) ** 2) + np.sum((res[~m_l] - vr) ** 2))
                    if sse < best_sse:
                        best_sse = sse
                        best_s = (fi, float(thr), vl * lr, vr * lr)
            if best_s is None:
                break
            fi, thr, vl, vr = best_s
            stumps.append([term_names[fi], round(thr, 6), round(vl, 6), round(vr, 6)])
            res = res - np.where(X_tr[:, fi] <= thr, vl, vr)
        if not stumps:
            return None
        pred_tr = np.full(len(tr_idx), base, dtype=float)
        pred_va = np.full(len(va_idx), base, dtype=float)
        for fname, thr, vl, vr in stumps:
            fi = term_names.index(fname)
            pred_tr += np.where(X_tr[:, fi] <= thr, vl, vr)
            pred_va += np.where(X_va[:, fi] <= thr, vl, vr)
        ss_tot = float(np.sum((y_va - base) ** 2)) or 1.0
        oos_r2 = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
        val_r = abs(_signed_corr(pred_va, y_va))
        if oos_r2 < 0.16 or val_r < 0.35:
            return None
        p_mu = float(np.mean(pred_tr))
        p_sd = float(np.std(pred_tr)) or 1.0
        return {
            "base": round(base, 6),
            "stumps": stumps,
            "pred_mu": round(p_mu, 6),
            "pred_sd": round(p_sd, 6),
            "oos_r2": round(oos_r2, 4),
            "val_r": round(val_r, 4),
            "pred_va": pred_va,
        }
    except Exception:
        return None


def _estimate_exact_solver_compensation(
    f: dict[str, float],
    m_str: str,
    cid: int,
    active_pack: dict | None,
    genome_cfg: dict | None,
) -> tuple[float, float, float]:
    """
    Physically-calibrated Closed-Loop De-Confounder (empirically verified M-elasticity = 0.76):
    Reconstructs the exact M_mult, FB_mult, and lp2_delta applied by the active solver so
    pure v16/v17 data never suffers closed-loop inversion or control amnesia.
    """
    g = genome_cfg if isinstance(genome_cfg, dict) else {}
    ks_q = float(f.get("ks_quad", 7.3))
    d2 = float(f.get("d2", 0.5157))
    d3 = float(f.get("d3", 0.5044))
    d4 = float(f.get("d4", 0.5035))
    nm37 = float(f.get("n_m8_37", 0.0))
    ks_d = max(-1.45, min(1.45, 7.65 - ks_q))

    if ("v18" in m_str) or ("v17" in m_str) or ("v16" in m_str) or cid >= 236:
        if active_pack is not None:
            cz, tz, bz = _eval_formula_pack(active_pack, f)
        else:
            cz = max(-2.2, min(2.2, (7.65 - ks_q) / 0.50))
            tz = max(-1.5, min(2.5, max(0.0, cz - 0.30)))
            bz = 0.0
        cz_p, cz_n, tz_p, bz_p = max(0.0, cz), min(0.0, cz), max(0.0, tz), max(0.0, bz)
        fm_g = float(g.get("formula_m_gain", 0.24))
        tr_g = float(g.get("tail_rescue_gain", 0.30))
        bg_g = float(g.get("blindspot_gain", 0.09))
        ffb_g = float(g.get("formula_fb_gain", 0.06))
        is_v17 = ("v17" in m_str) or ("v18" in m_str)
        nt_s = float(g.get("neg_trim_scale", 0.14)) if is_v17 else 0.42
        m8_b = float(g.get("m8_n37_boost", 0.06)) if is_v17 else 0.0
        eff_kd = max(0.0, ks_d) if is_v17 else ks_d
        m_mult = max(
            0.72,
            min(
                1.90,
                1.0
                + 0.07 * eff_kd
                + 0.08 * (0.5157 - d2)
                + 0.10 * (0.5044 - d3)
                + 0.08 * (0.5035 - d4)
                + fm_g * cz_p
                + (nt_s * fm_g) * cz_n
                + tr_g * tz_p
                + bg_g * bz_p
                + m8_b * nm37,
            ),
        )
        fb_mult = math.exp(
            0.07 * eff_kd
            + 0.12 * (0.5157 - d2)
            + 0.22 * (0.5044 - d3)
            + ffb_g * cz_p
            + (nt_s * ffb_g) * cz_n
            + 0.035 * tz_p
            + 0.020 * bz_p
            + (0.35 * m8_b) * nm37
        )
        lp2_d = 0.0
        if (not is_v17) and cz < -0.65 and tz < 0.0:
            lp2_d = -2.0
        elif tz > 0.35 or cz > 0.40 or bz > 0.55:
            lp2_d = 2.0 if (tz > 0.75 or cz > 0.75) else 1.0
        return math.log(max(0.5, m_mult)), math.log(max(0.5, fb_mult)), lp2_d

    if ("v15" in m_str) or cid >= 226:
        m_rat = max(0.75, min(1.80, 1.0 + 0.30 * ks_d + 0.12 * (0.52 - d2) + 0.14 * (0.505 - d3)))
        return math.log(m_rat), 0.0, 0.0
    m_rat = max(0.85, min(1.25, 1.0 + 0.08 * ks_d))
    return math.log(m_rat), 0.0, 0.0


def _eval_formula_pack(pack: dict, feat: dict[str, float]) -> tuple[float, float, float]:
    """
    Evaluates verified v16.1 Hybrid Spectral-MDL Laws on a single key's public smoothness features:
      - comp_z:  de-confounded intrinsic smoothness effort z-score (higher = harder)
      - tail_z:  hard-tail risk z-score (higher = greater tail-exhaustion risk)
      - blind_z: closed-loop residual blindspot z-score (captures uncompensated mod-8/band biases)
    """
    ef = _enrich_spectral_features(feat)
    comp_z = 0.0
    law1 = pack.get("compression_law")
    if isinstance(law1, dict) and law1.get("tree"):
        v1 = _eval_sym_tree_scalar(law1["tree"], ef)
        z1 = (v1 - float(law1.get("mu", 0.0))) / max(1e-6, float(law1.get("sd", 1.0)))
        comp_z = float(law1.get("sign", 1.0)) * z1
        law2 = pack.get("residual_law")
        if isinstance(law2, dict) and law2.get("tree") and float(law2.get("blend_w", 0.0)) > 0.0:
            v2 = _eval_sym_tree_scalar(law2["tree"], ef)
            z2 = (v2 - float(law2.get("mu", 0.0))) / max(1e-6, float(law2.get("sd", 1.0)))
            bw = max(0.0, min(0.45, float(law2["blend_w"])))
            comp_z = (1.0 - bw) * comp_z + bw * (float(law2.get("sign", 1.0)) * z2)

    z_sym = comp_z
    z_ridge = None
    rlaw = pack.get("spectral_ridge_law")
    if isinstance(rlaw, dict) and rlaw.get("keys"):
        try:
            raw_r = float(rlaw.get("intercept", 0.0))
            for k_name, m_v, s_v, c_v in zip(rlaw["keys"], rlaw["mu"], rlaw["sd"], rlaw["coef"]):
                raw_r += float(c_v) * ((float(ef.get(k_name, 0.0)) - float(m_v)) / max(1e-6, float(s_v)))
            z_ridge = (raw_r - float(rlaw.get("pred_mu", 0.0))) / max(1e-6, float(rlaw.get("pred_sd", 1.0)))
        except Exception:
            z_ridge = None

    z_stumps = None
    slaw = pack.get("boosted_stumps_law")
    if isinstance(slaw, dict) and slaw.get("stumps"):
        try:
            raw_s = float(slaw.get("base", 0.0))
            for fname, thr, vl, vr in slaw["stumps"]:
                raw_s += float(vl) if float(ef.get(fname, 0.0)) <= float(thr) else float(vr)
            z_stumps = (raw_s - float(slaw.get("pred_mu", 0.0))) / max(1e-6, float(slaw.get("pred_sd", 1.0)))
        except Exception:
            z_stumps = None

    ew = pack.get("ensemble_weights")
    if isinstance(ew, dict):
        w_sym = max(0.0, float(ew.get("sym", 1.0)))
        w_rid = max(0.0, float(ew.get("ridge", 0.0))) if z_ridge is not None else 0.0
        w_stp = max(0.0, float(ew.get("stumps", 0.0))) if z_stumps is not None else 0.0
        w_sum = w_sym + w_rid + w_stp
        if w_sum > 1e-6:
            comp_z = (w_sym * z_sym + w_rid * (z_ridge or 0.0) + w_stp * (z_stumps or 0.0)) / w_sum
    elif z_ridge is not None and isinstance(rlaw, dict) and float(rlaw.get("blend_w", 0.0)) > 0.0:
        rw = max(0.0, min(0.55, float(rlaw["blend_w"])))
        comp_z = (1.0 - rw) * z_sym + rw * z_ridge
    comp_z = max(-2.5, min(2.5, comp_z))

    tail_z = 0.0
    tlaw = pack.get("tail_risk_law")
    if isinstance(tlaw, dict) and tlaw.get("tree"):
        vt = _eval_sym_tree_scalar(tlaw["tree"], ef)
        zt = (vt - float(tlaw.get("mu", 0.0))) / max(1e-6, float(tlaw.get("sd", 1.0)))
        tail_z = max(-2.0, min(3.0, float(tlaw.get("sign", 1.0)) * zt))

    blind_z = 0.0
    blaw = pack.get("blindspot_law")
    if isinstance(blaw, dict) and blaw.get("tree"):
        vb = _eval_sym_tree_scalar(blaw["tree"], ef)
        zb = (vb - float(blaw.get("mu", 0.0))) / max(1e-6, float(blaw.get("sd", 1.0)))
        blind_z = max(-2.0, min(2.5, float(blaw.get("sign", 1.0)) * zb))
    return round(comp_z, 4), round(tail_z, 4), round(blind_z, 4)


def predict_single_key_formula_hints(n: int, e: int = 65537, formula_path: Path = EVOLVED_FORMULA_PATH) -> dict:
    """
    Fast (~1 ms) public-only Formula Shield hint generator for interactive high-bit decrypts.
    Eliminates the 20s dummy 240-key GBDT fit and arms single-key decrypts with the active
    3-Channel Hybrid Spectral-MDL Formula Brain (or analytical smoothness z-score fallback).
    """
    n_int = int(n)
    _, elim_pct = legal_prime_pairs_mod210(n_int, int(e))
    hint: dict = {"crossed_off_pct": round(float(elim_pct), 2)}
    if n_int.bit_length() >= 96 and _pb is not None and hasattr(_pb, "extract_smoothness_features"):
        try:
            s_feat = _pb.extract_smoothness_features(n_int)
            pack = _load_active_evolved_formula(formula_path)
            if pack is not None:
                comp_z, tail_z, blind_z = _eval_formula_pack(pack, s_feat)
                hint["compression_z"] = comp_z
                hint["tail_risk_z"] = tail_z
                hint["blindspot_z"] = blind_z
                hint["compression_formula_expr"] = str(pack.get("expression", ""))[:64]
            else:
                # Analytical fallback if evolved_formula.json hasn't been generated on v16 yet
                ks_q = float(s_feat.get("ks_quad", 7.3))
                nm37 = float(s_feat.get("n_m8_37", 0.0))
                comp_z = max(-2.0, min(2.2, (7.30 - ks_q) / 0.55 + 0.25 * nm37))
                tail_z = max(-1.5, min(2.5, max(0.0, comp_z - 0.35) * 1.15))
                hint["compression_z"] = round(comp_z, 4)
                hint["tail_risk_z"] = round(tail_z, 4)
                hint["blindspot_z"] = 0.0
                hint["compression_formula_expr"] = "analytical_quadband_fallback"
        except Exception:
            pass
    return hint


def evolve_public_equations(
    bits: int,
    train_records: list[dict],
    val_records: list[dict],
    seed: int = 42,
    db_path: Path = ATLAS_DB_PATH,
    formula_path: Path = EVOLVED_FORMULA_PATH,
) -> list[dict]:
    """
    v16.0 De-Confounded Dual-Channel MDL Formula Brain (£0.00 API):
      - Automatically filters out legacy C128 M-clamped rows (bits >= 204, non-v16, k >= 3)
      - Channel 1 (`siqs_compression_effort`): De-confounds the solver's own M-adaptation
        (`y_intr = ln(polys) + 0.85 * ln(M_ratio_est)`) so the MDL Genetic Regressor NEVER
        suffers closed-loop control amnesia even after 100% sweeps!
      - Channel 2 (`siqs_hard_tail_risk`): Uses top-20% intrinsic effort OR FAILED so it
        remains razor-sharp even during 100% sweep tiers!
      - Channel 3 (`siqs_residual_blindspot`): Mines the raw post-compensation residual to
        hunt subtle modular/band blindspots (e.g., n%8 in {3,7}, kn%8==5, Band-2/3 gaps)
        that the active solver still under-compensates!
    """
    if bits >= 110 and _pb is not None and hasattr(_pb, "extract_smoothness_features"):
        atlas_rows = _load_frontier_siqs_rows(db_path=db_path, limit=560)
        if len(atlas_rows) >= 80:
            feats_list, bits_l, y_raw_l, y_intr_l, is_fail_l = [], [], [], [], []
            n_v16_native = sum(1 for r in atlas_rows if any(t in str(r.get("method_used", "")) for t in ("v16", "v17", "v18")))
            prev_pack = _load_active_evolved_formula(formula_path)
            genome_cfg = None
            gp = Path("data/solver_genome.json")
            if gp.exists():
                try:
                    genome_cfg = json.loads(gp.read_text(encoding="utf-8"))
                except Exception:
                    genome_cfg = None
            for r in atlas_rows:
                try:
                    f = _pb.extract_smoothness_features(int(r["n"]))
                except Exception:
                    continue
                b_v = int(r["bits"])
                p_v = float(r["probes_used"])
                m_str = str(r.get("method_used", ""))
                cid = int(r.get("cycle_id", 0))
                is_modern = ("v16" in m_str) or ("v17" in m_str) or ("v18" in m_str)
                # Exclude legacy v15 C128 M-clamped rows (bits >= 204, non-v16/v17, k >= 3)
                if (not is_modern) and b_v >= 204 and float(f.get("best_k", 1.0)) >= 3.0:
                    continue
                polys = max(1.0, (p_v - 24.0) / (2.0 if b_v < 145 else 1.0))
                lp = math.log(polys)
                # v17.0 Exact Physically-Calibrated Closed-Loop De-Confounder (M-elasticity = 0.76)
                ln_m_r, ln_fb_r, lp2_d = _estimate_exact_solver_compensation(f, m_str, cid, prev_pack, genome_cfg)
                lp_intr = lp + 0.76 * ln_m_r + 0.30 * ln_fb_r + 0.03 * lp2_d

                feats_list.append(_enrich_spectral_features(f))
                bits_l.append(b_v)
                y_raw_l.append(lp)
                y_intr_l.append(lp_intr)
                is_fail_l.append(1.0 if r["outcome"] == "FAILED" else 0.0)

            if len(feats_list) >= 80:
                bits_arr = np.array(bits_l, dtype=int)
                y_raw = np.array(y_raw_l, dtype=float)
                y_intr = np.array(y_intr_l, dtype=float)
                y_tail = np.array(is_fail_l, dtype=float)
                for bv in np.unique(bits_arr):
                    bm = bits_arr == bv
                    y_raw[bm] -= float(np.mean(y_raw[bm]))
                    y_intr[bm] -= float(np.mean(y_intr[bm]))
                    # Non-degenerate top-20% intrinsic hard-tail indicator (works even on 100% sweeps!)
                    if int(np.sum(bm)) >= 10:
                        q80 = float(np.quantile(y_intr[bm], 0.80))
                        y_tail[bm] = np.maximum(y_tail[bm], (y_intr[bm] >= q80).astype(float))

                # Exclude ln_k until native v16 has >= 120 unclamped rows (prevents residual clamp bias)
                skip_terms = {"best_k"} if n_v16_native >= 120 else {"best_k", "ln_k"}
                term_names = [k for k in feats_list[0].keys() if k not in skip_terms]
                mat = {k: np.array([f[k] for f in feats_list], dtype=float) for k in term_names}

                rng = random.Random(seed + bits * 31)
                idx = list(range(len(feats_list)))
                rng.shuffle(idx)
                sp = int(len(idx) * 0.80)
                tr_idx, va_idx = np.array(idx[:sp]), np.array(idx[sp:])

                # Channel 1: De-Confounded Intrinsic Compression Effort (+ Stage-2 Orthogonal Residual + Spectral Ridge Blend)
                law1 = _evolve_mdl_single(mat, y_intr, tr_idx, va_idx, seed=seed + bits * 13, gens=6, pop_size=104)
                law_res2 = None
                if law1 is not None and law1["oos_r2"] >= 0.12:
                    rem_y = y_intr.copy()
                    rem_y[tr_idx] = y_intr[tr_idx] - law1["pred_tr"]
                    rem_y[va_idx] = y_intr[va_idx] - law1["pred_va"]
                    cand2 = _evolve_mdl_single(mat, rem_y, tr_idx, va_idx, seed=seed + bits * 29, gens=4, pop_size=64)
                    if cand2 is not None and cand2["expr"] != law1["expr"] and cand2["oos_r2"] >= 0.025:
                        comb_va = law1["pred_va"] + 0.32 * cand2["pred_va"]
                        ss_tot = float(np.sum((y_intr[va_idx] - float(np.mean(y_intr[tr_idx]))) ** 2)) or 1.0
                        r2_comb = 1.0 - float(np.sum((y_intr[va_idx] - comb_va) ** 2)) / ss_tot
                        if r2_comb > law1["oos_r2"] + 0.008:
                            cand2["blend_w"] = 0.25
                            cand2["combined_oos_r2"] = round(r2_comb, 4)
                            law_res2 = cand2

                # Channel 2: Non-Degenerate Hard-Tail Risk Law
                law_tail = _evolve_mdl_single(mat, y_tail, tr_idx, va_idx, seed=seed + bits * 47, gens=4, pop_size=72)

                # Channel 3: Closed-Loop Residual Blindspot Hunter (hunts uncompensated mod-8 / band gaps!)
                law_blind = _evolve_mdl_single(mat, y_raw, tr_idx, va_idx, seed=seed + bits * 61, gens=4, pop_size=68)

                discovered: list[dict] = []
                if law1 is not None:
                    expr_disp = law1["expr"]
                    eff_r2 = law1["oos_r2"]
                    if law_res2 is not None:
                        expr_disp = f"{law1['expr']} + 0.25*{law_res2['expr']}"
                        eff_r2 = law_res2["combined_oos_r2"]
                    ver1 = 1 if (law1["val_r"] >= 0.28 and eff_r2 >= 0.16) else 0
                    save_evolved_equation(bits, "python_mdl_genetic", "siqs_compression_effort", expr_disp, law1["train_r"], law1["val_r"], ver1)
                    discovered.append({
                        "target_name": "siqs_compression_effort",
                        "expression": expr_disp,
                        "train_score": law1["train_r"],
                        "test_score": law1["val_r"],
                        "oos_r2": eff_r2,
                        "verified": ver1,
                    })

                    if ver1:
                        def _strip(d):
                            return {k: v for k, v in d.items() if k not in ("pred_tr", "pred_va")}
                        base_va = law1["pred_va"] if law_res2 is None else (law1["pred_va"] + 0.32 * law_res2["pred_va"])
                        ridge_law = _fit_spectral_ridge_law(mat, y_intr, tr_idx, va_idx, term_names)
                        stumps_law = _fit_boosted_stumps_law(mat, y_intr, tr_idx, va_idx, term_names)
                        ss_tot_b = float(np.sum((y_intr[va_idx] - float(np.mean(y_intr[tr_idx]))) ** 2)) or 1.0

                        # v17.0 Auto-Selecting 3-Model Ensemble (Symbolic MDL + Spectral Ridge + Boosted Stumps)
                        best_w = {"sym": 1.0, "ridge": 0.0, "stumps": 0.0}
                        best_r2 = eff_r2
                        cand_weights = [(1.0, 0.0, 0.0)]
                        if ridge_law is not None:
                            cand_weights += [(0.60, 0.40, 0.0), (0.35, 0.65, 0.0), (0.20, 0.80, 0.0)]
                        if stumps_law is not None:
                            cand_weights += [(0.65, 0.0, 0.35), (0.45, 0.0, 0.55)]
                        if ridge_law is not None and stumps_law is not None:
                            cand_weights += [(0.40, 0.40, 0.20), (0.25, 0.50, 0.25), (0.20, 0.45, 0.35)]
                        for ws, wr, wt in cand_weights:
                            pv = ws * base_va
                            if wr > 0.0 and ridge_law is not None:
                                pv = pv + wr * ridge_law["pred_va"]
                            if wt > 0.0 and stumps_law is not None:
                                pv = pv + wt * stumps_law["pred_va"]
                            r2_c = 1.0 - float(np.sum((y_intr[va_idx] - pv) ** 2)) / ss_tot_b
                            if r2_c > best_r2 + 0.004:
                                best_r2 = r2_c
                                best_w = {"sym": ws, "ridge": wr, "stumps": wt}
                        eff_r2 = round(best_r2, 4)
                        if discovered:
                            discovered[-1]["oos_r2"] = eff_r2
                        if best_w["ridge"] <= 0.0:
                            ridge_law = None
                        elif ridge_law is not None:
                            ridge_law["blend_w"] = best_w["ridge"]
                        if best_w["stumps"] <= 0.0:
                            stumps_law = None
                        pack = {
                            "version": "18.0-shrink-ensemble-brain",
                            "bits": int(bits),
                            "n_obs": len(feats_list),
                            "n_v16_native": int(n_v16_native),
                            "verified": 1,
                            "expression": expr_disp,
                            "oos_r2": eff_r2,
                            "ensemble_weights": best_w,
                            "compression_law": _strip(law1),
                            "residual_law": _strip(law_res2) if law_res2 is not None else None,
                            "spectral_ridge_law": _strip(ridge_law) if ridge_law is not None else None,
                            "boosted_stumps_law": _strip(stumps_law) if stumps_law is not None else None,
                            "tail_risk_law": _strip(law_tail) if (law_tail is not None and law_tail["val_r"] >= 0.22) else None,
                            "blindspot_law": _strip(law_blind) if (law_blind is not None and law_blind["val_r"] >= 0.15 and law_blind["oos_r2"] >= 0.02) else None,
                        }
                        try:
                            formula_path.parent.mkdir(parents=True, exist_ok=True)
                            formula_path.write_text(json.dumps(pack, indent=2), encoding="utf-8")
                        except Exception:
                            pass

                if law_tail is not None:
                    ver_t = 1 if (law_tail["val_r"] >= 0.22 and law_tail["oos_r2"] >= 0.05) else 0
                    save_evolved_equation(bits, "python_mdl_genetic", "siqs_hard_tail_risk", law_tail["expr"], law_tail["train_r"], law_tail["val_r"], ver_t)
                    discovered.append({
                        "target_name": "siqs_hard_tail_risk",
                        "expression": law_tail["expr"],
                        "train_score": law_tail["train_r"],
                        "test_score": law_tail["val_r"],
                        "oos_r2": law_tail["oos_r2"],
                        "verified": ver_t,
                    })

                if law_blind is not None and law_blind["val_r"] >= 0.14:
                    ver_b = 1 if (law_blind["val_r"] >= 0.16 and law_blind["oos_r2"] >= 0.025) else 0
                    save_evolved_equation(bits, "python_mdl_genetic", "siqs_residual_blindspot", law_blind["expr"], law_blind["train_r"], law_blind["val_r"], ver_b)
                    discovered.append({
                        "target_name": "siqs_residual_blindspot",
                        "expression": law_blind["expr"],
                        "train_score": law_blind["train_r"],
                        "test_score": law_blind["val_r"],
                        "oos_r2": law_blind["oos_r2"],
                        "verified": ver_b,
                    })

                if discovered:
                    return discovered

    # Legacy low-bit (<110b) or empty-atlas fallback
    rng = random.Random(seed + bits * 31)
    tr_terms = [_public_terminals({"e": r["e"], "n": r["n"], "c": r["c"]}) for r in train_records]
    va_terms = [_public_terminals({"e": r["e"], "n": r["n"], "c": r["c"]}) for r in val_records]
    keys = list(tr_terms[0].keys())

    tr_mat = {k: np.array([t[k] for t in tr_terms], dtype=float) for k in keys}
    va_mat = {k: np.array([t[k] for t in va_terms], dtype=float) for k in keys}

    targets = {
        "p_over_isqrt_n": (
            np.array([safe_ratio(r["p"], max(1, math.isqrt(r["n"]))) for r in train_records], dtype=float),
            np.array([safe_ratio(r["p"], max(1, math.isqrt(r["n"]))) for r in val_records], dtype=float),
        ),
        "log_q_over_p": (
            np.array([r["log_ratio"] for r in train_records], dtype=float),
            np.array([r["log_ratio"] for r in val_records], dtype=float),
        ),
    }

    ops = [
        ("+", lambda a, b: a + b),
        ("-", lambda a, b: a - b),
        ("*", lambda a, b: a * b),
        ("/+", lambda a, b: a / (np.abs(b) + 0.15)),
        ("diff_sq", lambda a, b: (a - b) ** 2),
    ]

    discovered = []
    for target_name, (y_tr, y_va) in targets.items():
        pool = []
        for _ in range(36):
            k1, k2 = rng.sample(keys, 2)
            op_name, fn = rng.choice(ops)
            expr = f"({k1} {op_name} {k2})"
            v_tr = fn(tr_mat[k1], tr_mat[k2])
            pool.append((_safe_corr(v_tr, y_tr), expr, v_tr, fn(va_mat[k1], va_mat[k2])))

        pool.sort(key=lambda x: x[0], reverse=True)
        elites = pool[:6]
        children = list(elites)
        for _, expr, v_tr, v_va in elites:
            for _ in range(4):
                k3 = rng.choice(keys)
                op_name, fn = rng.choice(ops)
                c_expr = f"({expr} {op_name} {k3})"
                cv_tr = fn(v_tr, tr_mat[k3])
                cv_va = fn(v_va, va_mat[k3])
                children.append((_safe_corr(cv_tr, y_tr), c_expr, cv_tr, cv_va))

        children.sort(key=lambda x: x[0], reverse=True)
        best_tr, best_expr, _, best_va_vec = children[0]
        best_va = _safe_corr(best_va_vec, y_va)
        verified = 1 if (best_tr >= 0.18 and best_va >= 0.12) else 0
        save_evolved_equation(bits, "python_genetic", target_name, best_expr, best_tr, best_va, verified)
        discovered.append({
            "target_name": target_name,
            "expression": best_expr,
            "train_score": round(best_tr, 4),
            "test_score": round(best_va, 4),
            "verified": verified,
        })
    return discovered
def _ratio_quantiles_to_multipliers(q15: float, q50: float, q85: float, count: int = 18) -> list[int]:
    multipliers, seen = [], set()
    grid = np.linspace(max(0.0, q15), max(0.05, q85), 16).tolist()
    for lr in [max(0.0, q50)] + sorted(grid, key=lambda x: abs(x - q50)):
        ratio = math.exp(min(lr, 8.0))
        for max_den in (4, 9, 16):
            frac = Fraction(ratio).limit_denominator(max_den)
            k = frac.numerator * frac.denominator
            if 1 <= k <= 512 and k not in seen:
                seen.add(k)
                multipliers.append(k)
                if len(multipliers) >= count:
                    return multipliers
    if 1 not in seen:
        multipliers.insert(0, 1)
    return multipliers[:count]


def _rank_squfof_multipliers(n: int, ratio_est: float) -> list[int]:
    scored: list[tuple[float, int]] = []
    for k in SQUAREFREE_K_CANDIDATES:
        if math.gcd(k, n) != 1:
            continue
        kn_mod4_bonus = 2.0 if ((k * n) & 3) == 1 else 0.0
        ratio_align = 1.5 / (1.0 + abs(math.log(max(1.0, float(k))) - math.log(max(1.0, min(ratio_est, 90.0)))))
        size_penalty = 0.03 * math.sqrt(float(k))
        scored.append((kn_mod4_bonus + ratio_align - size_penalty, k))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [k for _, k in scored[:12]]


def _select_lucas_seeds(n: int, c: int, count: int = 3) -> list[int]:
    if (n & 1) == 0 or n < 15:
        return [5, 7]
    seeds: list[int] = []
    start_p = (c % 19) + 3
    for offset in range(60):
        cand_p = start_p + offset
        disc = (cand_p * cand_p - 4) % n
        if disc > 0 and math.gcd(disc, n) == 1 and int(jacobi_symbol(disc, n)) == -1:
            seeds.append(cand_p)
            if len(seeds) >= count:
                break
    return seeds if seeds else [5, 7, 9]


def _exact_algebraic_a_mod12(n: int) -> list[int]:
    squares_mod24 = {0, 1, 4, 9, 12, 16}
    return [a for a in range(12) if ((a * a - n) % 24) in squares_mod24]


def _build_p_bit_beam(bit_probs: dict[str, float], max_p: int, beam_width: int = 14) -> list[int]:
    if not bit_probs:
        return []
    ordered_bits = sorted((int(k), float(v)) for k, v in bit_probs.items())
    base_val = 1
    uncertainties = []
    for b_idx, prob_one in ordered_bits:
        if prob_one >= 0.5:
            base_val |= (1 << b_idx)
        uncertainties.append((abs(prob_one - 0.5), b_idx))

    uncertainties.sort(key=lambda x: x[0])
    flip_bits = [b for _, b in uncertainties[:5]]

    cands, seen = [], set()
    masks = [0] + [1 << i for i in range(len(flip_bits))]
    for i in range(len(flip_bits)):
        for j in range(i + 1, len(flip_bits)):
            masks.append((1 << i) | (1 << j))

    for mask in masks:
        val = base_val
        for bit_pos, b_idx in enumerate(flip_bits):
            if (mask >> bit_pos) & 1:
                val ^= (1 << b_idx)
        if 3 <= val <= max_p and val not in seen:
            seen.add(val)
            cands.append(val)
            if len(cands) >= beam_width:
                break
    return cands


def _frac_to_seq_index(pred_frac: float, max_seq_idx: int) -> int:
    frac_clamped = min(1.0, max(0.0, float(pred_frac)))
    log2_target = frac_clamped * math.log2(max(2, int(max_seq_idx)) + 2)
    int_bits = int(log2_target)
    rem = log2_target - int_bits
    return max(1, scale_big_int(1 << int_bits, 2.0 ** rem) - 1)


def train_open_book_brain(
    bits: int,
    train_records: list[dict],
    strategy_code: str | None = None,
    record_db: bool = True,
) -> dict:
    extract_fn, refine_fn, feat_names = load_strategy_functions(strategy_code)

    if record_db:
        elim_batch = []
        mod210_batch = []
        for r in train_records:
            c_jac = int(jacobi_symbol(r["c"], r["n"])) if (r["n"] & 1) == 1 else 0
            _, elim30 = legal_prime_pairs_mod30(r["n"], r["e"])
            elim_batch.append({
                "n_mod_30": r["n"] % 30,
                "e_val": r["e"],
                "c_jacobi": c_jac,
                "p_mod_30": r["p"] % 30,
                "q_mod_30": r["q"] % 30,
                "sample_n": r["n"],
                "sample_c": r["c"],
                "sample_p": r["p"],
                "sample_q": r["q"],
                "crossed_off_pct": elim30,
                "last_bits": bits,
            })
            mod210_batch.append({
                "n_mod_210": r["n"] % 210,
                "e_val": r["e"],
                "c_jacobi": c_jac,
                "p_mod_210": r["p"] % 210,
                "q_mod_210": r["q"] % 210,
                "crossed_off_pct": r["crossed_off_pct"],
                "last_bits": bits,
            })
        record_prime_elimination_batch(elim_batch)
        record_mod210_batch(mod210_batch)

    X_train = np.array([
        extract_public_features({"e": r["e"], "n": r["n"], "c": r["c"]}, extract_fn)
        for r in train_records
    ])
    y_ratio = np.array([r["log_ratio"] for r in train_records])
    y_pidx = np.array([
        r.get(
            "p_idx_frac",
            math.log(prime_to_sequence_index(r["p"]) + 1.0)
            / max(1.0, math.log(prime_to_sequence_index(math.isqrt(r["n"])) + 2.0)),
        )
        for r in train_records
    ])
    y_amod = np.array([r["a_mod12"] for r in train_records])
    y_pmod30 = np.array([r["p"] % 30 for r in train_records])
    y_pmod210 = np.array([r["p"] % 210 for r in train_records])
    y_lap = np.array([r["low_lap"] for r in train_records])

    reg_q50 = GradientBoostingRegressor(loss="squared_error", n_estimators=95, max_depth=4, random_state=42).fit(X_train, y_ratio)
    reg_q15 = GradientBoostingRegressor(loss="quantile", alpha=0.15, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    reg_q85 = GradientBoostingRegressor(loss="quantile", alpha=0.85, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    reg_p_idx = GradientBoostingRegressor(loss="squared_error", n_estimators=85, max_depth=4, random_state=42).fit(X_train, y_pidx)

    min_leaf = min(10, max(2, len(train_records) // 12))

    def fit_clf(y_arr: np.ndarray, max_iter: int = 55):
        if len(set(y_arr.tolist())) < 2:
            return _ConstModel(int(y_arr[0]))
        return HistGradientBoostingClassifier(
            max_iter=max_iter, max_depth=4, min_samples_leaf=min_leaf, random_state=42
        ).fit(X_train, y_arr)

    clf_amod = fit_clf(y_amod)
    clf_pmod30 = fit_clf(y_pmod30)
    clf_pmod210 = fit_clf(y_pmod210, max_iter=45)
    clf_lap = fit_clf(y_lap, max_iter=45)

    max_p_bits = min(14, max(3, (bits // 2) + 1))
    bit_clfs = {}
    for b_idx in range(1, max_p_bits):
        y_bit = np.array([(r["p"] >> b_idx) & 1 for r in train_records])
        bit_clfs[b_idx] = fit_clf(y_bit, max_iter=45)

    top_idx = np.argsort(reg_q50.feature_importances_)[::-1][:6]
    top_features = [{"name": str(feat_names[i]), "importance": float(reg_q50.feature_importances_[i])} for i in top_idx]

    return {
        "reg_q50": reg_q50, "reg_q15": reg_q15, "reg_q85": reg_q85, "reg_p_idx": reg_p_idx,
        "clf_amod": clf_amod, "clf_pmod30": clf_pmod30, "clf_pmod210": clf_pmod210, "clf_lap": clf_lap,
        "bit_clfs": bit_clfs, "top_features": top_features,
        "extract_fn": extract_fn, "refine_fn": refine_fn,
    }


def predict_hints_from_public_only(models: dict, public_challenges: list[dict]) -> tuple[list[dict], np.ndarray]:
    """ROOM 2 (BLIND, 2048-bit safe): Produces strictly public AI, SQUFOF & Lucas hints."""
    extract_fn = models["extract_fn"]
    refine_fn = models["refine_fn"]

    X_pub = np.array([extract_public_features(pub, extract_fn) for pub in public_challenges])
    p15 = models["reg_q15"].predict(X_pub)
    p50 = models["reg_q50"].predict(X_pub)
    p85 = models["reg_q85"].predict(X_pub)
    p_idx_fracs = models["reg_p_idx"].predict(X_pub)

    amod_probs = models["clf_amod"].predict_proba(X_pub)
    amod_classes = list(models["clf_amod"].classes_)
    pmod30_probs = models["clf_pmod30"].predict_proba(X_pub)
    pmod30_classes = list(models["clf_pmod30"].classes_)
    pmod210_probs = models["clf_pmod210"].predict_proba(X_pub)
    pmod210_classes = list(models["clf_pmod210"].classes_)

    lap_classes = list(models["clf_lap"].classes_)
    lap_probs_all = models["clf_lap"].predict_proba(X_pub)
    lap_probs = lap_probs_all[:, lap_classes.index(1)] if 1 in lap_classes else np.zeros(len(public_challenges))

    bit_prob_matrices = {}
    for b_idx, clf in models["bit_clfs"].items():
        cls_list = list(clf.classes_)
        probs = clf.predict_proba(X_pub)
        bit_prob_matrices[b_idx] = probs[:, cls_list.index(1)] if 1 in cls_list else np.zeros(len(public_challenges))

    formula_pack = _load_active_evolved_formula()
    hints = []
    for i, pub in enumerate(public_challenges):
        n, e, c = int(pub["n"]), int(pub["e"]), int(pub["c"])
        root = math.isqrt(n)
        c_jac = int(jacobi_symbol(c, n)) if (n & 1) == 1 else 0

        legal_pairs_30, _ = legal_prime_pairs_mod30(n, e)
        db30 = get_prime_elimination_priors(n % 30, e, c_jac)
        hits30 = {row["p_mod_30"]: int(row["hits"]) for row in db30}
        legal_p30 = sorted({r for pair in legal_pairs_30 for r in pair})
        ranked_p_mod30 = sorted(
            legal_p30,
            key=lambda rv: (
                (float(pmod30_probs[i][pmod30_classes.index(rv)]) if rv in pmod30_classes else 0.0)
                + 0.02 * math.log1p(hits30.get(rv, 0))
            ),
            reverse=True,
        )

        legal_pairs_210, elim_pct_210 = legal_prime_pairs_mod210(n, e)
        db210 = get_mod210_priors(n % 210, e, c_jac)
        hits210 = {row["p_mod_210"]: int(row["hits"]) for row in db210}
        legal_p210 = sorted({r for pair in legal_pairs_210 for r in pair})
        ranked_p_mod210 = sorted(
            legal_p210,
            key=lambda rv: (
                (float(pmod210_probs[i][pmod210_classes.index(rv)]) if rv in pmod210_classes else 0.0)
                + 0.03 * math.log1p(hits210.get(rv, 0))
            ),
            reverse=True,
        )

        lr = min(max(0.0, float(p50[i])), 40.0)
        r_est = math.exp(min(lr, 20.0))
        p_est_ratio = max(3, min(root, scale_big_int(root, math.exp(-0.5 * lr))))
        a_center = max(root + 1, scale_big_int(root, 0.5 * (math.exp(0.5 * lr) + math.exp(-0.5 * lr))))

        max_seq_idx = max(1, prime_to_sequence_index(root))
        pred_seq_idx = _frac_to_seq_index(float(p_idx_fracs[i]), max_seq_idx)
        p_est_atlas = max(3, min(root, sequence_index_to_prime_est(pred_seq_idx)))

        atlas_cands = get_prime_candidates_near(
            p_est_atlas, n, e, ranked_mod210=ranked_p_mod210, max_candidates=12
        )
        if abs(p_est_ratio - p_est_atlas) > 60:
            extra_cands = get_prime_candidates_near(
                p_est_ratio, n, e, ranked_mod210=ranked_p_mod210, max_candidates=8
            )
            seen_a = set(atlas_cands)
            for cand in extra_cands:
                if cand not in seen_a:
                    atlas_cands.append(cand)
                    seen_a.add(cand)
        atlas_cands = atlas_cands[:16]

        p_bit_probs = {str(b_idx): round(float(bit_prob_matrices[b_idx][i]), 4) for b_idx in models["bit_clfs"]}
        p_beam = _build_p_bit_beam(p_bit_probs, max_p=root, beam_width=14)
        mults = _ratio_quantiles_to_multipliers(float(p15[i]), float(p50[i]), float(p85[i]))
        sq_mults = _rank_squfof_multipliers(n, r_est)
        lucas_seeds = _select_lucas_seeds(n, c, count=3)

        alg_valid_a = set(_exact_algebraic_a_mod12(n))
        ranked_a_mod12 = sorted(
            alg_valid_a,
            key=lambda cls: float(amod_probs[i][amod_classes.index(cls)]) if cls in amod_classes else 0.0,
            reverse=True,
        )
        base_hint = {
            "crossed_off_pct": round(elim_pct_210, 2),
            "ranked_p_mod30": ranked_p_mod30,
            "ranked_p_mod210": ranked_p_mod210[:16],
            "atlas_prime_candidates": atlas_cands,
            "pred_p_atlas": p_est_atlas,
            "p_bit_probs": p_bit_probs,
            "p_beam_candidates": p_beam,
            "pred_p_est": p_est_ratio,
            "pred_ratio_q50": r_est,
            "pred_a_center": a_center,
            "lehman_multipliers": mults,
            "squfof_multipliers": sq_mults,
            "lucas_seeds": lucas_seeds,
            "valid_a_mod12": ranked_a_mod12 if ranked_a_mod12 else list(alg_valid_a),
            "cand_laps": [0, 1, 2, 3] if float(lap_probs[i]) > 0.25 else [0],
        }
        if formula_pack is not None and n.bit_length() >= 96 and _pb is not None and hasattr(_pb, "extract_smoothness_features"):
            try:
                s_feat = _pb.extract_smoothness_features(n)
                comp_z, tail_z, blind_z = _eval_formula_pack(formula_pack, s_feat)
                base_hint["compression_z"] = comp_z
                base_hint["tail_risk_z"] = tail_z
                base_hint["blindspot_z"] = blind_z
                base_hint["compression_formula_expr"] = str(formula_pack.get("expression", ""))[:64]
            except Exception:
                pass
        try:
            refined = refine_fn(e, n, c, base_hint)
            if isinstance(refined, dict):
                base_hint.update(refined)
        except Exception:
            pass
        hints.append(base_hint)
    return hints, p50


def _const_mult_chain_len(node: ast.AST) -> int:
    """Counts integer-constant factors in a chained `*` product (blocks hardcoded primorials)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
        return 1
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
        left_n = _const_mult_chain_len(node.left)
        right_n = _const_mult_chain_len(node.right)
        if left_n > 0 and right_n > 0:
            return left_n + right_n
    return 0


def _is_metered_budget_call(node: ast.AST) -> bool:
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr in METERED_BUDGET_METHODS
    )


def _walk_direct_loop_body(stmts: list[ast.stmt]):
    """Yields AST nodes inside a loop body WITHOUT descending into nested loops or inner defs."""
    stack = list(stmts)
    while stack:
        cur = stack.pop()
        if isinstance(cur, (ast.For, ast.While, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        yield cur
        for child in ast.iter_child_nodes(cur):
            if not isinstance(child, (ast.For, ast.While, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                stack.append(child)


def _count_unmetered_heavy_ops(loop_node: ast.For | ast.While) -> int:
    """
    Counts unmetered modular/pow/gcd/isqrt ops in ONE direct loop iteration (excluding
    nested loops, metered budget.* calls, and one-time exit calls to _derive_private_and_decrypt).
    """
    ops = 0
    for node in _walk_direct_loop_body(loop_node.body):
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Mod, ast.Pow)):
            ops += 1
        elif isinstance(node, ast.Call):
            if _is_metered_budget_call(node):
                continue
            if isinstance(node.func, ast.Name):
                if node.func.id == "pow":
                    ops += 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in {"gcd", "isqrt", "pow"}:
                    ops += 1
    return ops


def _is_pure_non_arithmetic_for_loop(loop_node: ast.For) -> bool:
    """
    Returns True if a `for` loop only performs pure non-arithmetic setup/filtering
    (e.g. unpacking/deduplicating ml_hints) with zero %, **, *, //, /, pow, gcd, isqrt,
    and no nested loops.
    """
    math_ops = (ast.Mod, ast.Pow, ast.Mult, ast.FloorDiv, ast.Div)
    for sub in ast.walk(loop_node):
        if sub is loop_node:
            continue
        if isinstance(sub, (ast.For, ast.While)):
            return False
        if isinstance(sub, ast.BinOp) and isinstance(sub.op, math_ops):
            return False
        if isinstance(sub, ast.AugAssign) and isinstance(sub.op, math_ops):
            return False
        if isinstance(sub, ast.Call):
            if isinstance(sub.func, ast.Name) and sub.func.id in {"pow", "gcd", "isqrt"}:
                return False
            if isinstance(sub.func, ast.Attribute) and sub.func.attr in {"pow", "gcd", "isqrt"}:
                return False
    return True


def validate_code_safety(code: str) -> tuple[bool, str]:
    """
    Calibrated Path-B AST gate (v7.3.1):
      - Blocks unauthorized imports, dangerous builtins, dunder access, and >=64-bit primorials.
      - Computes transitive metered helper functions via fixed-point iteration.
      - Allows outer loops that wrap metered inner loops/helpers (every inner loop is still
        validated individually) and allows pure non-arithmetic `for` setup/filtering loops.
      - Enforces <= MAX_HEAVY_OPS_PER_LOOP (18) unmetered heavy ops per direct loop body so
        honest Mod-210 / 3-curve ECM, 4-stream Lucas, SQUFOF, and GF(2) pass while loop-unrolling
        stays strictly blocked.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc}"

    defined_funcs: dict[str, ast.FunctionDef] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            defined_funcs[node.name] = node
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_SOLVER_IMPORTS:
                    return False, f"Blocked import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_SOLVER_IMPORTS:
                return False, f"Blocked import-from: {node.module}"
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__"):
            return False, f"Blocked dunder attribute: {node.attr}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"open", "eval", "exec", "__import__", "compile", "getattr", "setattr", "globals", "locals"}:
                return False, f"Blocked builtin: {node.func.id}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, int) and not isinstance(node.value, bool):
            if abs(node.value).bit_length() >= 64:
                return False, f"Giant constant >= 64 bits blocked at line {node.lineno}"
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mult):
            chain_len = _const_mult_chain_len(node)
            if chain_len > 6:
                return False, f"Hardcoded primorial product ({chain_len} constants) blocked at line {node.lineno}"

    if "crack_public_key" not in defined_funcs:
        return False, "Missing required function `crack_public_key`"

    # Identify helper functions that meter via budget.* directly or transitively (fixed-point)
    metered_funcs: set[str] = set()
    for fname, fnode in defined_funcs.items():
        if any(_is_metered_budget_call(sub) for sub in ast.walk(fnode)):
            metered_funcs.add(fname)

    changed = True
    while changed:
        changed = False
        for fname, fnode in defined_funcs.items():
            if fname in metered_funcs:
                continue
            for sub in ast.walk(fnode):
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in metered_funcs:
                    metered_funcs.add(fname)
                    changed = True
                    break

    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While)):
            has_meter = False
            for sub in ast.walk(node):
                if sub is node:
                    continue
                if _is_metered_budget_call(sub):
                    has_meter = True
                    break
                if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name) and sub.func.id in metered_funcs:
                    has_meter = True
                    break

            if not has_meter:
                if isinstance(node, ast.For) and _is_pure_non_arithmetic_for_loop(node):
                    continue
                return False, f"Loop at line {node.lineno} missing required metered `budget.*` call"

            heavy_ops = _count_unmetered_heavy_ops(node)
            if heavy_ops > MAX_HEAVY_OPS_PER_LOOP:
                return False, (
                    f"Loop unrolling blocked at line {node.lineno}: "
                    f"{heavy_ops} heavy ops per step (max {MAX_HEAVY_OPS_PER_LOOP})"
                )

    return True, "OK"


def _compute_vault_timeout_s(public_challenges: list[dict], timeout_s: int | None = None) -> int:
    """Computes an adaptive wall-clock timeout so 168b–200b+ vaults never false-timeout."""
    if timeout_s is not None and int(timeout_s) > 0:
        return int(timeout_s)
    import os
    env_override = os.getenv("VAULT_TIMEOUT_SEC", "").strip()
    if env_override.isdigit() and int(env_override) > 0:
        return int(env_override)
    max_bits = max((int(p.get("n", 0)).bit_length() for p in public_challenges), default=64)
    n_keys = max(1, len(public_challenges))
    if max_bits <= 120:
        base = 60
    elif max_bits <= 155:
        base = 120
    elif max_bits <= 170:
        base = 240
    elif max_bits <= 185:
        base = 420
    elif max_bits <= 195:
        base = 600
    elif max_bits <= 204:
        base = 780
    elif max_bits <= 212:
        base = 1080
    else:
        base = 1380
    # Scale gently for larger vaults, while keeping a safe floor for single-key decrypts
    scaled = int(round(base * max(1.0, n_keys / 72.0)))
    floor_s = 90 if max_bits >= 156 else 45
    return max(floor_s, scaled)


def run_blind_subprocess(
    code: str,
    public_challenges: list[dict],
    hints: list[dict],
    probe_limit: int = FAIR_PROBE_LIMIT,
    timeout_s: int | None = None,
) -> dict:
    """Runs solver in a separate OS process receiving ONLY public (e, n, c) and public AI hints."""
    safe, reason = validate_code_safety(code)
    if not safe:
        return {"ok": False, "error": reason, "outputs": [], "elapsed_s": 0.0}

    for pub in public_challenges:
        if FORBIDDEN_SECRET_KEYS.intersection(pub.keys()):
            raise AssertionError("SECURITY VIOLATION: Secret fields detected in subprocess payload!")

    eff_timeout = _compute_vault_timeout_s(public_challenges, timeout_s)
    src_dir = str(Path("src").resolve())
    harness = f"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, {src_dir!r})
import probe_budget
from probe_budget import ProbeBudget, BudgetExceeded
import candidate

def _solve_one(task):
    pub, hint, limit = task
    budget = ProbeBudget(limit=limit)
    m_rec, d_rec, tag = None, None, "error"
    try:
        res = candidate.crack_public_key(pub["e"], pub["n"], pub["c"], hint, budget)
        if isinstance(res, tuple) and len(res) == 3:
            m_rec, d_rec, tag = res
        elif isinstance(res, tuple) and len(res) == 2:
            m_rec, tag = res
        else:
            m_rec, tag = res, "custom"
    except BudgetExceeded:
        tag = "budget_exceeded"
    except Exception as exc:
        tag = f"exc:{{type(exc).__name__}}"
    return {{"m": m_rec, "d": d_rec, "tag": tag, "probes": min(budget.used, limit)}}

def main():
    payload = json.loads(sys.stdin.read())
    pubs = payload["public"]
    hints = payload["hints"]
    limit = payload["limit"]
    tasks = [(p, h, limit) for p, h in zip(pubs, hints)]
    n_cpu = max(1, min(16, os.cpu_count() or 1))
    max_bits = max((int(p["n"]).bit_length() for p in pubs), default=0)
    use_pool = (
        getattr(probe_budget, "SIQS_SUPPORTS_FORK_POOL", False)
        and n_cpu >= 2
        and len(tasks) >= 8
        and max_bits >= 120
    )
    t0 = time.perf_counter()
    if use_pool:
        # Warm C shared library ONCE before forking workers with 1 thread/worker (zero oversubscription)
        os.environ["SIQS_THREADS"] = "1"
        if hasattr(probe_budget, "_get_siqs_c_lib"):
            try:
                probe_budget._get_siqs_c_lib()
            except Exception:
                pass
        with ProcessPoolExecutor(max_workers=n_cpu) as ex:
            outputs = list(ex.map(_solve_one, tasks, chunksize=1))
    else:
        outputs = [_solve_one(t) for t in tasks]
    elapsed_s = time.perf_counter() - t0
    print(json.dumps({{"ok": True, "outputs": outputs, "elapsed_s": elapsed_s}}))

if __name__ == "__main__":
    main()
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        Path(f"{tmpdir}/candidate.py").write_text(code)
        Path(f"{tmpdir}/harness.py").write_text(harness)
        try:
            proc = subprocess.run(
                [sys.executable, f"{tmpdir}/harness.py"],
                input=json.dumps({"public": public_challenges, "hints": hints, "limit": probe_limit}),
                text=True, capture_output=True, timeout=eff_timeout,
            )
            if proc.returncode != 0:
                return {"ok": False, "error": proc.stderr[-300:], "outputs": [], "elapsed_s": 0.0}
            return json.loads(proc.stdout.strip())
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Timeout > {eff_timeout}s", "outputs": [], "elapsed_s": float(eff_timeout)}


def evaluate_blind_vault(
    code: str,
    vault: SealedChallengeVault,
    hints: list[dict] | None,
    probe_limit: int = FAIR_PROBE_LIMIT,
    timeout_s: int | None = None,
) -> dict:
    eff_hints = hints if hints is not None else [{} for _ in vault.public_challenges]
    sub = run_blind_subprocess(
        code, vault.public_challenges, eff_hints, probe_limit=probe_limit, timeout_s=timeout_s
    )
    if not sub["ok"]:
        return {
            "ok": False, "error": sub["error"], "accuracy": 0.0,
            "avg_probes": float(probe_limit), "keys_per_sec": 0.0,
            "avg_eliminated_pct": 0.0, "bit_accuracy_map": {},
            "methods": {}, "failures": [], "audit_traces": [],
        }
    return vault.verify_after_decryption(sub["outputs"], eff_hints, sub["elapsed_s"])


SHRINK_CURRICULUM_PATH = Path("data/shrink_curriculum.json")


def run_2048_shrink_curriculum(
    bits: int,
    seed: int = 42,
    state_path: Path = SHRINK_CURRICULUM_PATH,
) -> dict:
    """
    v18.0 Weak-to-Hard 2048-Bit Number-Shrinking & GNFS Adaptive Curriculum (<0.4s, £0.00):
      1. Starts on weak 2048-bit structured RSA keys and automatically escalates difficulty
         tier-by-tier as each rung passes 100%:
           - Wiener Small-d Ladder (2048-bit): climbs d/N exponent 0.210 -> 0.248
           - Fermat / Multi-k Close-Prime Ladder (2048-bit): climbs |q - k*p| gap 2^460 -> 2^510
           - Shared-Prime Batch-GCD + Smooth-(p-1) 2048-bit checks
      2. Degree-d GNFS Algebraic Norm Shrinker (2048-bit + current frontier modulus):
         Evolves skewed polynomial rotations f(x) + (u*x + v)*(x - m) to maximize Murphy's alpha
         and learns the optimal rotation search scale across cycles!
    """
    if _pb is None or not hasattr(_pb, "ProbeBudget") or not hasattr(_pb, "gnfs_poly_shrink_search"):
        return {}

    st = {
        "wiener_exp": 0.210,
        "wiener_best_exp": 0.0,
        "fermat_gap_bits": 460,
        "fermat_best_gap_bits": 0,
        "gnfs_rot_scale": 1.0,
        "gnfs_best_alpha_bits_2048": 0.0,
        "total_2048_cracked": 0,
        "history": [],
    }
    if state_path.exists():
        try:
            loaded = json.loads(state_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                st.update(loaded)
        except Exception:
            pass

    rng = random.Random(seed + bits * 97 + int(st["total_2048_cracked"]))

    def _p1024():
        return int(nextprime(rng.getrandbits(1024) | (1 << 1023) | 1))

    t0 = time.perf_counter()
    p1 = _p1024()
    q1 = _p1024()
    n1 = p1 * q1
    phi1 = (p1 - 1) * (q1 - 1)

    # 1. Wiener Small-d 2048-bit Rung (escalates d-bits up to 2048 * 0.248 = 508 bits!)
    w_exp = min(0.248, max(0.18, float(st["wiener_exp"])))
    d_bits = max(256, min(508, int(2048 * w_exp)))
    d_w = rng.getrandbits(d_bits) | (1 << (d_bits - 1)) | 1
    while math.gcd(d_w, phi1) != 1:
        d_w += 2
    e_w = pow(d_w, -1, phi1)
    bud_w = _pb.ProbeBudget(256)
    f_w, tag_w = bud_w.algebraic_shrink(e_w, n1, 0)
    w_ok = (1 < f_w < n1 and n1 % f_w == 0)

    # 2. Fermat Close-Prime 2048-bit Rung (escalates |q - p| gap up to 2^510!)
    fg_bits = min(510, max(400, int(st["fermat_gap_bits"])))
    p2 = _p1024()
    q2 = int(nextprime(p2 + (rng.getrandbits(fg_bits) | (1 << (fg_bits - 1)))))
    n2 = p2 * q2
    bud_f = _pb.ProbeBudget(256)
    f_f, tag_f = bud_f.algebraic_shrink(65537, n2, 0, max_fermat=32)
    f_ok = (1 < f_f < n2 and n2 % f_f == 0)

    # 3. Shared-Prime Batch-GCD 2048-bit Rung
    n3_a = p1 * _p1024()
    n3_b = p1 * _p1024()
    bud_g = _pb.ProbeBudget(256)
    f_g, tag_g = bud_g.algebraic_shrink(65537, n3_a, 0, extra_moduli=[n2, n3_b])
    g_ok = (f_g == p1)

    # 4. Degree-6 GNFS Norm-Shrinking Evolution on REAL 2048-bit modulus n1!
    rot_sc = float(st.get("gnfs_rot_scale", 1.0))
    gnfs_2048 = _pb.gnfs_poly_shrink_search(n1, degree=6, n_trials=28, seed=seed + 11, learned_scale=rot_sc)
    gnfs_front = _pb.gnfs_poly_shrink_search(
        int(nextprime(rng.getrandbits(bits // 2) | (1 << (bits // 2 - 1)) | 1))
        * int(nextprime(rng.getrandbits(bits - bits // 2) | (1 << (bits - bits // 2 - 1)) | 1)),
        degree=3 if bits < 350 else 4,
        n_trials=24,
        seed=seed + 29,
        learned_scale=rot_sc,
    )

    dt_ms = round((time.perf_counter() - t0) * 1000.0, 1)
    cracked_now = int(w_ok) + int(f_ok) + int(g_ok)
    st["total_2048_cracked"] = int(st.get("total_2048_cracked", 0)) + cracked_now

    # Self-escalate weak->hard curriculum rungs automatically!
    if w_ok:
        st["wiener_best_exp"] = max(float(st.get("wiener_best_exp", 0.0)), round(w_exp, 4))
        st["wiener_exp"] = round(min(0.248, w_exp + 0.008), 4)
    if f_ok:
        st["fermat_best_gap_bits"] = max(int(st.get("fermat_best_gap_bits", 0)), fg_bits)
        st["fermat_gap_bits"] = min(510, fg_bits + 8)

    # Self-tune GNFS rotation search span toward highest Murphy-alpha smoothness gain
    a_saved = float(gnfs_2048.get("alpha_bits_saved", 0.0))
    if a_saved > float(st.get("gnfs_best_alpha_bits_2048", 0.0)):
        st["gnfs_best_alpha_bits_2048"] = a_saved
    else:
        st["gnfs_rot_scale"] = round(0.65 if rot_sc > 1.25 else (1.50 if rot_sc < 0.85 else 1.25), 2)

    snap = {
        "bits_frontier": int(bits),
        "wiener_2048": f"{'PASS' if w_ok else 'MISS'} (d={d_bits}b, n^{w_exp:.3f}, {tag_w})",
        "fermat_2048": f"{'PASS' if f_ok else 'MISS'} (gap=2^{fg_bits}, {tag_f})",
        "batch_gcd_2048": f"{'PASS' if g_ok else 'MISS'} ({tag_g})",
        "gnfs_2048_shrink": (
            f"2048b -> deg-{gnfs_2048['degree']} {gnfs_2048['gnfs_norm_bits']:.0f}b norm "
            f"({gnfs_2048['shrink_ratio']:.1f}x vs SIQS, alpha={gnfs_2048['best_alpha']:+.2f}, +{a_saved:.2f}b smooth)"
        ),
        "gnfs_frontier_shrink": (
            f"{bits}b -> deg-{gnfs_front['degree']} {gnfs_front['gnfs_norm_bits']:.0f}b norm "
            f"(alpha={gnfs_front['best_alpha']:+.2f}, +{gnfs_front['alpha_bits_saved']:.2f}b smooth)"
        ),
        "total_2048_cracked": st["total_2048_cracked"],
        "wiener_best_exp": st["wiener_best_exp"],
        "fermat_best_gap_bits": st["fermat_best_gap_bits"],
        "elapsed_ms": dt_ms,
    }
    hist = list(st.get("history") or [])
    hist.append(snap)
    st["history"] = hist[-20:]
    try:
        state_path.parent.mkdir(parents=True, exist_ok=True)
        state_path.write_text(json.dumps(st, indent=2), encoding="utf-8")
    except Exception:
        pass
    return snap
