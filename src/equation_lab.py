import ast
import hashlib
import json
import math
import random
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor, HistGradientBoostingClassifier
from sympy import isprime, jacobi_symbol

from db import get_prime_elimination_priors, record_prime_elimination_batch, save_evolved_equation

SMALL_ODD_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
COPRIME_30 = (1, 7, 11, 13, 17, 19, 23, 29)
EXPONENTS = (3, 5, 7, 11, 13, 17, 23, 29, 257)
ALLOWED_SOLVER_IMPORTS = {"math", "probe_budget"}
ALLOWED_STRATEGY_IMPORTS = {"math"}
FORBIDDEN_SECRET_KEYS = {"p", "q", "d", "phi", "m", "k_laps", "kd_wrap"}
STRATEGY_PATH = Path("src/ml_strategies.py")


def _safe_math_import(name, globals=None, locals=None, fromlist=(), level=0):
    if name == "math":
        return math
    raise ImportError(f"Blocked import in strategy sandbox: {name}")


_SAFE_STRATEGY_BUILTINS = {
    "__import__": _safe_math_import,
    "abs": abs,
    "all": all,
    "any": any,
    "bool": bool,
    "dict": dict,
    "enumerate": enumerate,
    "float": float,
    "int": int,
    "isinstance": isinstance,
    "len": len,
    "list": list,
    "max": max,
    "min": min,
    "pow": pow,
    "range": range,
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

    # Smoke-test on public-only sample (7, 77, 51) before trusting
    vals, names = extract_fn(7, 77, 51)
    if not isinstance(vals, (list, tuple)) or not isinstance(names, (list, tuple)) or len(vals) != len(names) or len(vals) < 4:
        raise ValueError("extract_custom_features must return matching non-empty (values, names) lists.")
    test_refined = refine_fn(7, 77, 51, {"p_beam_candidates": [7], "pred_p_est": 7})
    if not isinstance(test_refined, dict):
        raise ValueError("refine_hints_from_public must return a dict.")
    return extract_fn, refine_fn, names


def legal_prime_pairs_mod30(n: int, e: int) -> tuple[list[tuple[int, int]], float]:
    """Reverse Remainder Eliminator: returns legal (p%30, q%30) buckets and % search space crossed off."""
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
    Cryptographic blind referee: strips (p, q, phi, d, m) BEFORE ML inference and solver
    execution, locking them behind SHA-256 hashes until the solver finishes blind decryption.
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
                    "true_ratio": round(secret["q"] / secret["p"], 4),
                    "pred_ratio_q50": round(hint.get("pred_ratio_q50", 1.0), 4),
                    "probes_used": used, "reason": tag,
                })

            if len(audit_traces) < 3:
                audit_traces.append({
                    "e": pub["e"], "n": pub["n"], "c": pub["c"],
                    "ml_hint_summary": (
                        f"elim={hint.get('crossed_off_pct', 0.0):.1f}%, "
                        f"beam_p={hint.get('p_beam_candidates', [])[:3]}, "
                        f"q/p={hint.get('pred_ratio_q50', 1.0):.2f}"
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


def generate_single_keypair_for_message(bits: int, m_val: int, seed: int | None = None) -> dict:
    """Generates a valid B-bit RSA keypair with n > m_val for interactive blind user testing."""
    rng = random.Random(seed)
    low_n = max(1 << (bits - 1), m_val + 2)
    high_n = (1 << bits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    for _ in range(30000):
        p = rng.randint(3, sqrt_high) | 1
        if not isprime(p):
            continue
        q_min = max(p + 2, (low_n + p - 1) // p)
        q_max = high_n // p
        if q_min > q_max:
            continue
        q = rng.randint(q_min, q_max) | 1
        if p == q or not isprime(q):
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
    n = p * q
    phi = (p - 1) * (q - 1)
    valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
    if not valid_es:
        return None
    e = rng.choice(valid_es)
    d = pow(e, -1, phi)
    if rng.random() < 0.20 and e <= 7:
        max_m = max(3, int((18 * n) ** (1.0 / e)))
        m = rng.randint(2, min(n - 1, max_m))
    else:
        m = rng.randint(2, n - 1)
    if math.gcd(m, n) != 1:
        return None
    c = pow(m, e, n)
    _, elim_pct = legal_prime_pairs_mod30(n, e)
    return {
        "n": n, "e": e, "c": c,
        "p": min(p, q), "q": max(p, q), "phi": phi, "d": d, "m": m,
        "log_ratio": math.log(max(p, q) / min(p, q)),
        "a_mod12": ((p + q) // 2) % 12,
        "kd_wrap": (e * d - 1) // phi,
        "low_lap": 1 if (e <= 7 and (m ** e) // n < 16) else 0,
        "crossed_off_pct": elim_pct,
    }


def generate_bit_splits(bits: int, target_unique_n: int = 360, seed: int = 42):
    """Generates Open-Book Train + Sealed Practice + Sealed Test splits for exact B-bit RSA."""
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
        attempts = 0
        while len(unique_pairs) < target_unique_n and attempts < target_unique_n * 80:
            attempts += 1
            log_p = rng.uniform(math.log(3.0), math.log(sqrt_high))
            p_cand = max(3, int(round(math.exp(log_p))) | 1)
            p = next((p_cand + d for d in range(0, 48, 2) if p_cand + d <= sqrt_high and isprime(p_cand + d)), None)
            if p is None:
                continue
            q_min, q_max = max(p + 2, (low_n + p - 1) // p), high_n // p
            if q_min > q_max:
                continue
            q_cand = rng.randint(q_min, q_max) | 1
            q = next((q_cand + d for d in range(0, 64, 2) if q_cand + d <= q_max and isprime(q_cand + d)), None)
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
    """Calls the evolvable ml_strategies feature extractor on strictly public (e, n, c) ONLY."""
    leaked = FORBIDDEN_SECRET_KEYS.intersection(pub_packet.keys())
    if leaked:
        raise AssertionError(f"SECURITY VIOLATION: Secret field(s) {leaked} leaked into public feature extractor!")

    vals, _ = extract_fn(int(pub_packet["e"]), int(pub_packet["n"]), int(pub_packet["c"]))
    return [0.0 if (math.isnan(float(v)) or math.isinf(float(v))) else float(v) for v in vals]


def _public_terminals(pub: dict) -> dict[str, float]:
    n, e, c = pub["n"], pub["e"], pub["c"]
    r = float(max(1, math.isqrt(n)))
    rem_sq = float(n - int(r) * int(r))
    res = float(pow(c, n + 1, n))
    return {
        "r_norm": r / float(max(1, 1 << (n.bit_length() // 2))),
        "sq_gap": rem_sq / r,
        "n_mod30": float(n % 30) / 30.0,
        "n_mod24": float(n % 24) / 24.0,
        "n_mod210": float(n % 210) / 210.0,
        "xor_r": float((n ^ c) % max(2, int(r))) / r,
        "euler_res": res / float(n),
        "c_ratio": float(c) / float(n),
        "pop_diff": float(n.bit_count() - c.bit_count()) / float(max(1, n.bit_length())),
        "e_inv": 1.0 / float(e),
        "jac_c": float(jacobi_symbol(c, n)) if n % 2 == 1 else 0.0,
        "n_mod7": float(n % 7) / 7.0,
    }


def _safe_corr(x: np.ndarray, y: np.ndarray) -> float:
    if len(x) < 4 or np.std(x) < 1e-9 or np.std(y) < 1e-9:
        return 0.0
    val = float(np.corrcoef(x, y)[0, 1])
    return 0.0 if math.isnan(val) else abs(val)


def evolve_public_equations(bits: int, train_records: list[dict], val_records: list[dict], seed: int = 42) -> list[dict]:
    """Out-of-the-Box Genetic Equation Evolver ($0 API) over nonlinear public-only expressions."""
    rng = random.Random(seed + bits * 31)
    tr_terms = [_public_terminals({"e": r["e"], "n": r["n"], "c": r["c"]}) for r in train_records]
    va_terms = [_public_terminals({"e": r["e"], "n": r["n"], "c": r["c"]}) for r in val_records]
    keys = list(tr_terms[0].keys())

    tr_mat = {k: np.array([t[k] for t in tr_terms], dtype=float) for k in keys}
    va_mat = {k: np.array([t[k] for t in va_terms], dtype=float) for k in keys}

    targets = {
        "p_over_isqrt_n": (
            np.array([r["p"] / max(1, math.isqrt(r["n"])) for r in train_records], dtype=float),
            np.array([r["p"] / max(1, math.isqrt(r["n"])) for r in val_records], dtype=float),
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


def train_open_book_brain(
    bits: int,
    train_records: list[dict],
    strategy_code: str | None = None,
    record_db: bool = True,
) -> dict:
    """
    ROOM 1 (OPEN BOOK): Uses evolvable ml_strategies.py features + private labels (p, q, d, phi, m)
    to train bit-by-bit prime classifiers, ratio quantile regressors, and residue classifiers.
    """
    extract_fn, refine_fn, feat_names = load_strategy_functions(strategy_code)

    if record_db:
        elim_batch = []
        for r in train_records:
            c_jac = int(jacobi_symbol(r["c"], r["n"])) if r["n"] % 2 == 1 else 0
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
                "crossed_off_pct": r["crossed_off_pct"],
                "last_bits": bits,
            })
        record_prime_elimination_batch(elim_batch)

    X_train = np.array([
        extract_public_features({"e": r["e"], "n": r["n"], "c": r["c"]}, extract_fn)
        for r in train_records
    ])
    y_ratio = np.array([r["log_ratio"] for r in train_records])
    y_amod = np.array([r["a_mod12"] for r in train_records])
    y_pmod30 = np.array([r["p"] % 30 for r in train_records])
    y_lap = np.array([r["low_lap"] for r in train_records])

    reg_q50 = GradientBoostingRegressor(loss="squared_error", n_estimators=95, max_depth=4, random_state=42).fit(X_train, y_ratio)
    reg_q15 = GradientBoostingRegressor(loss="quantile", alpha=0.15, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    reg_q85 = GradientBoostingRegressor(loss="quantile", alpha=0.85, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)

    def fit_clf(y_arr: np.ndarray, max_iter: int = 55):
        if len(set(y_arr.tolist())) < 2:
            return _ConstModel(int(y_arr[0]))
        return HistGradientBoostingClassifier(max_iter=max_iter, max_depth=4, random_state=42).fit(X_train, y_arr)

    clf_amod = fit_clf(y_amod)
    clf_pmod30 = fit_clf(y_pmod30)
    clf_lap = fit_clf(y_lap, max_iter=45)

    max_p_bits = min(14, max(3, (bits // 2) + 1))
    bit_clfs = {}
    for b_idx in range(1, max_p_bits):
        y_bit = np.array([(r["p"] >> b_idx) & 1 for r in train_records])
        bit_clfs[b_idx] = fit_clf(y_bit, max_iter=45)

    top_idx = np.argsort(reg_q50.feature_importances_)[::-1][:6]
    top_features = [{"name": str(feat_names[i]), "importance": float(reg_q50.feature_importances_[i])} for i in top_idx]

    return {
        "reg_q50": reg_q50, "reg_q15": reg_q15, "reg_q85": reg_q85,
        "clf_amod": clf_amod, "clf_pmod30": clf_pmod30, "clf_lap": clf_lap,
        "bit_clfs": bit_clfs, "top_features": top_features,
        "extract_fn": extract_fn, "refine_fn": refine_fn,
    }


def predict_hints_from_public_only(models: dict, public_challenges: list[dict]) -> tuple[list[dict], np.ndarray]:
    """
    ROOM 2 (BLIND): Uses ONLY public (e, n, c) + SQLite priors + evolvable refine_hints_from_public.
    """
    extract_fn = models["extract_fn"]
    refine_fn = models["refine_fn"]

    X_pub = np.array([extract_public_features(pub, extract_fn) for pub in public_challenges])
    p15 = models["reg_q15"].predict(X_pub)
    p50 = models["reg_q50"].predict(X_pub)
    p85 = models["reg_q85"].predict(X_pub)

    amod_probs = models["clf_amod"].predict_proba(X_pub)
    amod_classes = list(models["clf_amod"].classes_)
    pmod_probs = models["clf_pmod30"].predict_proba(X_pub)
    pmod_classes = list(models["clf_pmod30"].classes_)

    lap_classes = list(models["clf_lap"].classes_)
    lap_probs_all = models["clf_lap"].predict_proba(X_pub)
    lap_probs = lap_probs_all[:, lap_classes.index(1)] if 1 in lap_classes else np.zeros(len(public_challenges))

    bit_prob_matrices = {}
    for b_idx, clf in models["bit_clfs"].items():
        cls_list = list(clf.classes_)
        probs = clf.predict_proba(X_pub)
        bit_prob_matrices[b_idx] = probs[:, cls_list.index(1)] if 1 in cls_list else np.zeros(len(public_challenges))

    hints = []
    for i, pub in enumerate(public_challenges):
        n, e, c = pub["n"], pub["e"], pub["c"]
        root = math.isqrt(n)
        legal_pairs, elim_pct = legal_prime_pairs_mod30(n, e)
        c_jac = int(jacobi_symbol(c, n)) if n % 2 == 1 else 0
        db_priors = get_prime_elimination_priors(n % 30, e, c_jac)
        prior_hits = {row["p_mod_30"]: int(row["hits"]) for row in db_priors}

        legal_p_res = sorted({r for pair in legal_pairs for r in pair})
        ranked_p_mod30 = sorted(
            legal_p_res,
            key=lambda r_val: (
                (float(pmod_probs[i][pmod_classes.index(r_val)]) if r_val in pmod_classes else 0.0)
                + 0.02 * math.log1p(prior_hits.get(r_val, 0))
            ),
            reverse=True,
        )

        p_bit_probs = {str(b_idx): round(float(bit_prob_matrices[b_idx][i]), 4) for b_idx in models["bit_clfs"]}
        p_beam = _build_p_bit_beam(p_bit_probs, max_p=root, beam_width=14)

        r_est = math.exp(min(max(0.0, float(p50[i])), 8.0))
        p_est = max(3, int(round(math.sqrt(n / r_est))))
        a_center = int(round(0.5 * math.sqrt(n) * (math.sqrt(r_est) + 1.0 / math.sqrt(r_est))))
        mults = _ratio_quantiles_to_multipliers(float(p15[i]), float(p50[i]), float(p85[i]))

        alg_valid_a = set(_exact_algebraic_a_mod12(n))
        ranked_a_mod12 = sorted(
            alg_valid_a,
            key=lambda cls: float(amod_probs[i][amod_classes.index(cls)]) if cls in amod_classes else 0.0,
            reverse=True,
        )
        base_hint = {
            "crossed_off_pct": round(elim_pct, 2),
            "ranked_p_mod30": ranked_p_mod30,
            "p_bit_probs": p_bit_probs,
            "p_beam_candidates": p_beam,
            "pred_p_est": p_est,
            "pred_ratio_q50": r_est,
            "pred_a_center": a_center,
            "lehman_multipliers": mults,
            "valid_a_mod12": ranked_a_mod12 if ranked_a_mod12 else list(alg_valid_a),
            "cand_laps": [0, 1, 2, 3] if float(lap_probs[i]) > 0.25 else [0],
        }
        try:
            refined = refine_fn(e, n, c, base_hint)
            if isinstance(refined, dict):
                base_hint.update(refined)
        except Exception:
            pass
        hints.append(base_hint)
    return hints, p50


def _loop_calls_budget_step(loop_node: ast.AST) -> bool:
    for child in ast.walk(loop_node):
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute) and child.func.attr == "step":
            return True
    return False


def validate_code_safety(code: str) -> tuple[bool, str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_SOLVER_IMPORTS:
                    return False, f"Blocked import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_SOLVER_IMPORTS:
                return False, f"Blocked import-from: {node.module}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"open", "eval", "exec", "__import__", "compile"}:
                return False, f"Blocked builtin: {node.func.id}"
        elif isinstance(node, (ast.For, ast.While)) and not _loop_calls_budget_step(node):
            return False, f"Loop at line {node.lineno} missing required `budget.step()` call"
    return True, "OK"


def run_blind_subprocess(
    code: str,
    public_challenges: list[dict],
    hints: list[dict],
    probe_limit: int = 128,
    timeout_s: int = 15,
) -> dict:
    """Runs solver in a separate OS process receiving ONLY public (e, n, c) and public AI hints."""
    safe, reason = validate_code_safety(code)
    if not safe:
        return {"ok": False, "error": reason, "outputs": [], "elapsed_s": 0.0}

    for pub in public_challenges:
        if FORBIDDEN_SECRET_KEYS.intersection(pub.keys()):
            raise AssertionError("SECURITY VIOLATION: Secret fields detected in subprocess payload!")

    src_dir = str(Path("src").resolve())
    harness = f"""
import json, sys, time
sys.path.insert(0, {src_dir!r})
from probe_budget import ProbeBudget, BudgetExceeded
import candidate

payload = json.loads(sys.stdin.read())
outputs = []
t0 = time.perf_counter()
for pub, hint in zip(payload["public"], payload["hints"]):
    budget = ProbeBudget(limit=payload["limit"])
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
    outputs.append({{"m": m_rec, "d": d_rec, "tag": tag, "probes": min(budget.used, payload["limit"])}})
elapsed_s = time.perf_counter() - t0
print(json.dumps({{"ok": True, "outputs": outputs, "elapsed_s": elapsed_s}}))
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        Path(f"{tmpdir}/candidate.py").write_text(code)
        Path(f"{tmpdir}/harness.py").write_text(harness)
        try:
            proc = subprocess.run(
                [sys.executable, f"{tmpdir}/harness.py"],
                input=json.dumps({"public": public_challenges, "hints": hints, "limit": probe_limit}),
                text=True, capture_output=True, timeout=timeout_s,
            )
            if proc.returncode != 0:
                return {"ok": False, "error": proc.stderr[-300:], "outputs": [], "elapsed_s": 0.0}
            return json.loads(proc.stdout.strip())
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Timeout > {timeout_s}s", "outputs": [], "elapsed_s": float(timeout_s)}


def evaluate_blind_vault(code: str, vault: SealedChallengeVault, hints: list[dict] | None, probe_limit: int = 128) -> dict:
    eff_hints = hints if hints is not None else [{} for _ in vault.public_challenges]
    sub = run_blind_subprocess(code, vault.public_challenges, eff_hints, probe_limit=probe_limit)
    if not sub["ok"]:
        return {
            "ok": False, "error": sub["error"], "accuracy": 0.0,
            "avg_probes": float(probe_limit), "keys_per_sec": 0.0,
            "avg_eliminated_pct": 0.0, "bit_accuracy_map": {},
            "methods": {}, "failures": [], "audit_traces": [],
        }
    return vault.verify_after_decryption(sub["outputs"], eff_hints, sub["elapsed_s"])
