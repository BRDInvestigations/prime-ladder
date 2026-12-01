import math
from sympy import jacobi_symbol

from db import get_conn, save_evolved_equation
from prime_atlas import safe_ratio

# Smooth prime powers up to 97 for fast Stage-1 (p-1) and (p+1) loop-around resonance
SMOOTH_PRIME_POWERS = (
    64, 81, 25, 49, 121, 169, 17, 19, 23, 29, 31,
    37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)


def _lucas_v_fast(P: int, k: int, n: int) -> int:
    """Internal fast Lucas V_k(P, 1) mod n evaluator for local simulation."""
    if k <= 0:
        return 2 % n
    if k == 1:
        return P % n
    v0, v1 = 2, P % n
    P_mod = v1
    for bit_idx in range(k.bit_length() - 1, -1, -1):
        if (k >> bit_idx) & 1:
            v0, v1 = (v0 * v1 - P_mod) % n, (v1 * v1 - 2) % n
        else:
            v0, v1 = (v0 * v0 - 2) % n, (v0 * v1 - P_mod) % n
    return v0


def load_simulation_corpus(train_records: list[dict], excluded_moduli: set[int], max_rows: int = 90) -> list[dict]:
    """
    Builds a strictly leak-free simulation dataset from:
      1) Historical unsealed failures & audit keys in SQLite (excluding any current held-out test moduli)
      2) Current cycle's Open-Book training keys (focused on harder non-trivial primes p > 53)
    """
    corpus: list[dict] = []
    seen_n: set[int] = set()

    with get_conn() as conn:
        fail_rows = conn.execute(
            "SELECT e, n, c, true_p, true_q FROM failure_forensics ORDER BY fail_id DESC LIMIT 50"
        ).fetchall()
        audit_rows = conn.execute(
            "SELECT e, n, c, unsealed_p AS true_p, unsealed_q AS true_q FROM blind_audit_logs "
            "WHERE unsealed_p IS NOT NULL ORDER BY audit_id DESC LIMIT 50"
        ).fetchall()

    for r in list(fail_rows) + list(audit_rows):
        try:
            n, e, c = int(r["n"]), int(r["e"]), int(r["c"])
            p, q = int(r["true_p"]), int(r["true_q"])
        except (TypeError, ValueError):
            continue
        if n in excluded_moduli or n in seen_n or p <= 3 or q <= 3 or p * q != n:
            continue
        seen_n.add(n)
        corpus.append({"e": e, "n": n, "c": c, "p": min(p, q), "q": max(p, q)})
        if len(corpus) >= max_rows // 2:
            break

    # Prioritize harder training keys where p > 53 so simulations target big-prime structure
    hard_train = [r for r in train_records if r["p"] > 53 and r["n"] not in seen_n]
    fallback_train = [r for r in train_records if r["n"] not in seen_n]
    for r in (hard_train + fallback_train):
        if len(corpus) >= max_rows:
            break
        seen_n.add(r["n"])
        corpus.append({"e": r["e"], "n": r["n"], "c": r["c"], "p": r["p"], "q": r["q"]})

    return corpus


def run_algebraic_simulations(bits: int, train_records: list[dict], excluded_moduli: set[int]) -> dict:
    """
    Runs £0.00 local experiments across 4 algebraic loop-around families on real keys:
      1) Williams (p + 1) Lucas Resonance seeds
      2) Pollard (p - 1) Smooth Power bases
      3) Fair 1-step-per-probe Twisted Polynomial Orbits
      4) Empirical Rational Multiplier (u * v) Farey Resonance
    Saves discovered equations to SQLite and returns live guidance for ML + Gemini.
    """
    corpus = load_simulation_corpus(train_records, excluded_moduli, max_rows=80)
    if not corpus:
        return {"corpus_size": 0}

    n_total = len(corpus)

    # 1. Simulate Williams (p + 1) Lucas Seed Formulas: V_M(P, 1) == 2 (mod p)
    lucas_seed_rules = {
        "jacobi_nonres_first": lambda e, n, c: next(
            (P for P in range(3, 45) if (n & 1) == 1 and jacobi_symbol((P * P - 4) % n, n) == -1), 5
        ),
        "cipher_twist_P": lambda e, n, c: ((c ^ e) % 29) + 3,
        "fixed_P5_P7": lambda e, n, c: 5 if (n % 5) in (2, 3) else 7,
    }
    lucas_scores: dict[str, tuple[int, float]] = {}
    for name, seed_fn in lucas_seed_rules.items():
        hits, step_sum = 0, 0
        for rec in corpus:
            n = rec["n"]
            v = seed_fn(rec["e"], n, rec["c"])
            cracked_at = 0
            for idx, q_pow in enumerate(SMOOTH_PRIME_POWERS[:18], start=1):
                v = _lucas_v_fast(v, q_pow, n)
                if idx % 6 == 0:
                    g = math.gcd((v - 2) % n, n)
                    if 1 < g < n:
                        cracked_at = idx
                        break
            if cracked_at > 0:
                hits += 1
                step_sum += cracked_at
        lucas_scores[name] = (hits, round(hits / n_total, 4))

    best_lucas_rule = max(lucas_scores.items(), key=lambda kv: kv[1][0])

    # 2. Simulate Pollard (p - 1) Smooth Power Loop: a^M == 1 (mod p)
    p1_bases = {
        "base_2": lambda e, n, c: 2,
        "base_cipher_plus_2": lambda e, n, c: (c % (n - 3)) + 2 if n > 5 else 2,
    }
    p1_scores: dict[str, float] = {}
    for name, base_fn in p1_bases.items():
        hits = 0
        for rec in corpus:
            n = rec["n"]
            acc = base_fn(rec["e"], n, rec["c"])
            for idx, q_pow in enumerate(SMOOTH_PRIME_POWERS[:18], start=1):
                acc = pow(acc, q_pow, n)
                if idx % 6 == 0:
                    g = math.gcd((acc - 1) % n, n)
                    if 1 < g < n:
                        hits += 1
                        break
        p1_scores[name] = round(hits / n_total, 4)

    best_p1_rule = max(p1_scores.items(), key=lambda kv: kv[1])

    # 3. Simulate Fair 1-Step Twisted Orbits (48 fair steps max — no unrolling!)
    orbit_rules = {
        "shift_c_mod_29": lambda e, n, c: (c % 29) + 1,
        "shift_e_plus_n30": lambda e, n, c: (e + (n % 30)) | 1,
        "shift_unit_1": lambda e, n, c: 1,
    }
    orbit_scores: dict[str, float] = {}
    for name, shift_fn in orbit_rules.items():
        hits = 0
        for rec in corpus:
            n = rec["n"]
            shift = shift_fn(rec["e"], n, rec["c"])
            if shift % n in (0, n - 2):
                shift += 1
            x, y, prod = 2, 2, 1
            for step in range(1, 49):
                x = (x * x + shift) % n
                y = (y * y + shift) % n
                y = (y * y + shift) % n
                prod = (prod * abs(x - y)) % n
                if step % 8 == 0:
                    g = math.gcd(prod, n)
                    if 1 < g < n:
                        hits += 1
                        break
                    if g == n:
                        break
        orbit_scores[name] = round(hits / n_total, 4)

    best_orbit_rule = max(orbit_scores.items(), key=lambda kv: kv[1])

    # 4. Empirical Rational Multiplier Simulation on Real Prime Ratios (4*k*n = A^2 - B^2)
    cand_ks = (
        1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15, 18, 20,
        21, 24, 28, 30, 35, 36, 40, 42, 44, 45, 48, 55, 56, 60, 63, 70, 72, 84, 90,
    )
    k_hits: dict[int, int] = {k: 0 for k in cand_ks}
    for rec in corpus:
        n = rec["n"]
        for k in cand_ks:
            kn4 = 4 * k * n
            a0 = math.isqrt(kn4 - 1) + 1
            if (k & 1) == 1 and (a0 & 1) == 1:
                a0 += 1
            stride = 2 if (k & 1) == 1 else 1
            for off in range(4):
                a = a0 + off * stride
                b2 = a * a - kn4
                b = math.isqrt(b2)
                if b * b == b2 and 1 < math.gcd(a - b, n) < n:
                    k_hits[k] += 1
                    break

    ranked_emp_k = [k for k, _ in sorted(k_hits.items(), key=lambda kv: (kv[1], -kv[0]), reverse=True)[:20]]
    best_k_hit_rate = round(max(k_hits.values()) / n_total, 4) if k_hits else 0.0

    # Persist top simulated algebraic loop findings permanently to evolved_equations
    save_evolved_equation(
        bits,
        "python_algebra_sim",
        "p_plus_1_lucas_loop",
        f"gcd(V_M({best_lucas_rule[0]}, 1) - 2, n) over smooth q^a <= 97",
        best_lucas_rule[1][1],
        best_lucas_rule[1][1],
        1 if best_lucas_rule[1][1] > 0.05 else 0,
    )
    save_evolved_equation(
        bits,
        "python_algebra_sim",
        "p_minus_1_power_loop",
        f"gcd(({best_p1_rule[0]})^M - 1, n) over smooth q^a <= 97",
        best_p1_rule[1],
        best_p1_rule[1],
        1 if best_p1_rule[1] > 0.05 else 0,
    )

    sample_ratios = [round(safe_ratio(r["q"], r["p"]), 3) for r in corpus[:8]]
    return {
        "corpus_size": n_total,
        "lucas_p_plus_1_best": {"rule": best_lucas_rule[0], "hit_rate": best_lucas_rule[1][1]},
        "pollard_p_minus_1_best": {"rule": best_p1_rule[0], "hit_rate": best_p1_rule[1]},
        "fair_twisted_orbit_best": {"rule": best_orbit_rule[0], "hit_rate": best_orbit_rule[1]},
        "empirical_lehman_top_k": ranked_emp_k[:16],
        "empirical_lehman_peak_rate": best_k_hit_rate,
        "sample_hard_q_over_p_ratios": sample_ratios,
    }
