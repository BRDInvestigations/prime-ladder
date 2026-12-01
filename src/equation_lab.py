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
ALLOWED_IMPORTS = {"math", "probe_budget"}
FORBIDDEN_SECRET_KEYS = {"p", "q", "d", "phi", "m", "k_laps", "kd_wrap"}


def legal_prime_pairs_mod30(n: int, e: int) -> tuple[list[tuple[int, int]], float]:
    """
    Reverse Remainder Eliminator: given only public (n, e), returns every algebraically
    possible unordered (p mod 30, q mod 30) bucket and the % of odd-prime pairs crossed off.
    """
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

    # Out of 120 unordered odd-residue pairs mod 30, usually only 4 survive (~96.7%),
    # plus RSA requires p mod e != 1 and q mod e != 1 for odd prime e.
    mod30_survival = len(pairs) / 120.0
    e_survival = ((e - 2) / (e - 1)) ** 2 if (e >= 3 and isprime(e)) else 1.0
    crossed_off_pct = max(0.0, min(99.9, (1.0 - mod30_survival * e_survival) * 100.0))
    return pairs, crossed_off_pct


class _ConstModel:
    """Safe fallback classifier when a bit or class is 100% constant in training."""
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

            # Score AI's blind bit-by-bit predictions against unsealed true prime p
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
    """
    Generates Open-Book Train + Sealed Practice + Sealed Test splits for exact B-bit RSA.
    For bits >= 8, strictly enforces 100% disjoint moduli `n` across splits.
    For tiny 6–7 bit universes where < 15 valid semiprimes exist, splits by disjoint (n, e, m).
    """
    rng = random.Random(seed + bits * 1009)
    low_n, high_n = 1 << (bits - 1), (1 << bits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    unique_pairs: dict[int, tuple[int, int]] = {}
    if bits <= 10:
        # Exhaustive scan of small bit-ranges ensures every valid semiprime is discovered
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
        # Tiny 6-7 bit universe: generate unique (n, e, m) challenges and split cleanly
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


def extract_public_features(pub_packet: dict) -> list[float]:
    """Scale-invariant public features from (e, n, c) ONLY. Hard-crashes on any secret leakage."""
    leaked = FORBIDDEN_SECRET_KEYS.intersection(pub_packet.keys())
    if leaked:
        raise AssertionError(f"SECURITY VIOLATION: Secret field(s) {leaked} leaked into public feature extractor!")

    n, e, c = pub_packet["n"], pub_packet["e"], pub_packet["c"]
    root = math.isqrt(n)
    bit_len = max(1, n.bit_length())

    mantissa = n / float(1 << bit_len)
    frac_above_sq = (n - root * root) / float(max(1, root))
    c_norm = c / float(n)
    c_res_pow = pow(c, n + 1, n) / float(n)
    xor_norm = (n ^ c) / float(1 << bit_len)
    pop_n = n.bit_count() / float(bit_len)
    pop_c = c.bit_count() / float(bit_len)

    # Low & high public binary bits of n (captures local parity and top-bit shape)
    n_low_bits = [float((n >> i) & 1) for i in range(8)]
    mod_feats = [(n % sp) / float(sp) for sp in SMALL_ODD_PRIMES]
    jac_n = [float(jacobi_symbol(n % sp, sp)) for sp in SMALL_ODD_PRIMES]
    jac_c = [float(jacobi_symbol(c, n)) if n % 2 == 1 else 0.0]
    wheel_feats = [(n % 24) / 24.0, (n % 30) / 30.0, (n % 60) / 60.0, math.log(e + 1.0)]

    lap_signals = []
    for k in range(4):
        if e <= 17:
            approx = (c + k * n) ** (1.0 / e)
            lap_signals.append(abs(approx - round(approx)))
        else:
            lap_signals.append(0.5)

    return (
        [mantissa, frac_above_sq, c_norm, c_res_pow, xor_norm, pop_n, pop_c]
        + n_low_bits + mod_feats + jac_n + jac_c + wheel_feats + lap_signals
    )


def feature_names() -> list[str]:
    return (
        ["mantissa_2", "frac_above_isqrt", "c_over_n", "euler_resonance_c_n1", "xor_nc_norm", "popcount_n", "popcount_c"]
        + [f"n_low_bit_{i}" for i in range(8)]
        + [f"n_mod_{sp}" for sp in SMALL_ODD_PRIMES]
        + [f"legendre_n_{sp}" for sp in SMALL_ODD_PRIMES]
        + ["jacobi_c_n", "n_mod_24", "n_mod_30", "n_mod_60", "log_e"]
        + [f"lap_root_err_k{k}" for k in range(4)]
    )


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
        "n_mod12": float(n % 12) / 12.0,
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
    """
    Out-of-the-Box Genetic Equation Evolver ($0 API): mutates nonlinear & bitwise public-only
    expressions to discover shortcuts correlating with hidden prime ratio `log(q/p)` and `p/isqrt(n)`.
    """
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
        # Generation 1: 36 random two-term formulas + Generation 2: mutate top 6 into 3-term equations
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
        verified = 1 if (best_tr >= 0.18 and best_
