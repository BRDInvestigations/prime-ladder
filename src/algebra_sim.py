import math
from sympy import jacobi_symbol

from db import get_conn, save_evolved_equation
from prime_atlas import safe_ratio

# Smooth prime powers up to 97 for fast Stage-1 (p-1), (p+1) Lucas, and ECM curve simulation
SMOOTH_PRIME_POWERS = (
    64, 81, 25, 49, 121, 169, 17, 19, 23, 29, 31,
    37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
SQUFOF_SIM_K = (1, 3, 5, 7, 11, 15, 21, 33, 35)
_QR64 = frozenset((0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57))
_GF2_FACTOR_BASE = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
    41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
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


def _mont_dbl(x: int, z: int, a24: int, n: int) -> tuple[int, int]:
    t1 = (x + z) % n
    t2 = (x - z) % n
    aa = (t1 * t1) % n
    bb = (t2 * t2) % n
    diff = (aa - bb) % n
    return (aa * bb) % n, (diff * (bb + a24 * diff)) % n


def _mont_add(x1: int, z1: int, x2: int, z2: int, xd: int, zd: int, n: int) -> tuple[int, int]:
    u = ((x1 - z1) * (x2 + z2)) % n
    v = ((x1 + z1) * (x2 - z2)) % n
    add = (u + v) % n
    sub = (u - v) % n
    return (zd * add * add) % n, (xd * sub * sub) % n


def _ecm_mul_fast(x: int, z: int, k: int, a24: int, n: int) -> tuple[int, int]:
    if k <= 1 or z == 0:
        return x % n, z % n
    if k == 2:
        return _mont_dbl(x, z, a24, n)
    r0x, r0z = x % n, z % n
    r1x, r1z = _mont_dbl(r0x, r0z, a24, n)
    for bit_idx in range(k.bit_length() - 2, -1, -1):
        if (k >> bit_idx) & 1:
            r0x, r0z = _mont_add(r0x, r0z, r1x, r1z, x, z, n)
            r1x, r1z = _mont_dbl(r1x, r1z, a24, n)
        else:
            r1x, r1z = _mont_add(r0x, r0z, r1x, r1z, x, z, n)
            r0x, r0z = _mont_dbl(r0x, r0z, a24, n)
    return r0x, r0z


def _ecm_one_curve_fast(sigma: int, n: int, powers: tuple[int, ...]) -> bool:
    """Simulates one Suyama-Montgomery twisted curve of order (p + 1 - t) divisible by 12."""
    u = (sigma * sigma - 5) % n
    v = (4 * sigma) % n
    u3 = pow(u, 3, n)
    den = (16 * u3 * v) % n
    g = math.gcd(den, n)
    if 1 < g < n:
        return True
    if g == n or den == 0:
        return False
    a24 = (pow((v - u) % n, 3, n) * ((3 * u + v) % n) * pow(den, -1, n)) % n
    x, z = u3, pow(v, 3, n)
    for idx, q_pow in enumerate(powers, start=1):
        x, z = _ecm_mul_fast(x, z, q_pow, a24, n)
        if idx % 6 == 0 or idx == len(powers):
            g = math.gcd(z, n)
            if 1 < g < n:
                return True
            if g == n:
                return False
    return False


def _squfof_steps_fast(n: int, k: int, max_fwd: int = 160) -> int:
    """
    Simulates Shanks' SQUFOF Shrink-and-Restore on D = k * n.
    Returns number of forward compression steps if it restores a non-trivial factor, else 0.
    """
    g = math.gcd(k, n)
    if 1 < g < n:
        return 1
    if g != 1:
        return 0
    D = k * n
    S = math.isqrt(D)
    if S * S == D:
        return 1 if 1 < math.gcd(S, n) < n else 0

    Q_prev, P_prev, Q_cur = 1, S, D - S * S
    for step_i in range(1, max_fwd + 1):
        if Q_cur <= 0:
            return 0
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next and r > 1:
                b0 = (S - P_cur) // r
                Pr = b0 * r + P_cur
                Qr_prev = r
                Qr_cur = (D - Pr * Pr) // Qr_prev
                for _ in range(96):
                    if Qr_cur <= 0:
                        break
                    qs = (S + Pr) // Qr_cur
                    P_new = qs * Qr_cur - Pr
                    if P_new == Pr:
                        f = math.gcd(Qr_cur, n)
                        if 1 < f < n:
                            return step_i
                        break
                    Qr_next = Qr_prev + qs * (Pr - P_new)
                    Qr_prev, Pr, Qr_cur = Qr_cur, P_new, Qr_next
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def load_simulation_corpus(train_records: list[dict], excluded_moduli: set[int], max_rows: int = 80) -> list[dict]:
    """
    Builds a strictly leak-free simulation dataset from:
      1) Historical unsealed failures & audit keys in SQLite (excluding current held-out test moduli)
      2) Current cycle's Open-Book training keys (focused on harder large primes p > 53)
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
    £0.00 Local Theory & Compression Simulation Sandbox.
    Mines SQLite hard keys + current Open-Book keys across 6 mathematical families:
      1) Williams (p + 1) Lucas Resonance seeds
      2) Pollard (p - 1) Smooth Power bases
      3) Fair 1-step-per-probe Twisted Polynomial Orbits
      4) Empirical Rational Multiplier (u * v) Farey Resonance
      5) Suyama-Montgomery Elliptic Curve Compression (p + 1 - t twisted clocks)
      6) Shanks' SQUFOF Compression Depth & GF(2) Smooth-Relation Density
    Saves verified findings to `evolved_equations` and feeds live telemetry to Gemini Hydrogen.
    """
    corpus = load_simulation_corpus(train_records, excluded_moduli, max_rows=72)
    if not corpus:
        return {"corpus_size": 0}

    n_total = len(corpus)
    powers_18 = SMOOTH_PRIME_POWERS[:18]

    # 1. Williams (p + 1) Lucas Resonance Seeds
    lucas_seed_rules = {
        "jacobi_nonres_first": lambda e, n, c: next(
            (P for P in range(3, 45) if (n & 1) == 1 and jacobi_symbol((P * P - 4) % n, n) == -1), 5
        ),
        "cipher_twist_P": lambda e, n, c: ((c ^ e) % 29) + 3,
        "fixed_P5_P7": lambda e, n, c: 5 if (n % 5) in (2, 3) else 7,
    }
    lucas_scores: dict[str, tuple[int, float]] = {}
    lucas_solved_ids: set[int] = set()
    for name, seed_fn in lucas_seed_rules.items():
        hits = 0
        for rec_i, rec in enumerate(corpus):
            n = rec["n"]
            v = seed_fn(rec["e"], n, rec["c"])
            for idx, q_pow in enumerate(powers_18, start=1):
                v = _lucas_v_fast(v, q_pow, n)
                if idx % 6 == 0:
                    g = math.gcd((v - 2) % n, n)
                    if 1 < g < n:
                        hits += 1
                        lucas_solved_ids.add(rec_i)
                        break
        lucas_scores[name] = (hits, round(hits / n_total, 4))
    best_lucas_rule = max(lucas_scores.items(), key=lambda kv: kv[1][0])

    # 2. Pollard (p - 1) Smooth Power Loop
    p1_bases = {
        "base_2": lambda e, n, c: 2,
        "base_cipher_plus_2": lambda e, n, c: (c % (n - 3)) + 2 if n > 5 else 2,
    }
    p1_scores: dict[str, float] = {}
    p1_solved_ids: set[int] = set()
    for name, base_fn in p1_bases.items():
        hits = 0
        for rec_i, rec in enumerate(corpus):
            n = rec["n"]
            acc = base_fn(rec["e"], n, rec["c"])
            for idx, q_pow in enumerate(powers_18, start=1):
                acc = pow(acc, q_pow, n)
                if idx % 6 == 0:
                    g = math.gcd((acc - 1) % n, n)
                    if 1 < g < n:
                        hits += 1
                        p1_solved_ids.add(rec_i)
                        break
        p1_scores[name] = round(hits / n_total, 4)
    best_p1_rule = max(p1_scores.items(), key=lambda kv: kv[1])

    # 3. Fair 1-Step Twisted Orbits (48 fair steps max)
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

    # 4. Empirical Rational Multiplier Simulation (4*k*n = A^2 - B^2)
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

    # 5. Suyama-Montgomery ECM Twisted Curves (p + 1 - t) on 24-key subset (tracks unique rescues!)
    ecm_sample = corpus[:24]
    ecm_powers = SMOOTH_PRIME_POWERS[:14]
    ecm_hits_any = 0
    ecm_rescued_rigid = 0
    rigid_total = 0
    best_sigma_hits = {s: 0 for s in (6, 11, 17, 23)}
    for rec_i, rec in enumerate(ecm_sample):
        is_rigid = (rec_i not in lucas_solved_ids) and (rec_i not in p1_solved_ids)
        if is_rigid:
            rigid_total += 1
        cracked_ecm = False
        for sig in (6, 11, 17, 23):
            if _ecm_one_curve_fast(sig, rec["n"], ecm_powers):
                best_sigma_hits[sig] += 1
                cracked_ecm = True
        if cracked_ecm:
            ecm_hits_any += 1
            if is_rigid:
                ecm_rescued_rigid += 1

    ecm_hit_rate = round(ecm_hits_any / max(1, len(ecm_sample)), 4)
    ecm_rescue_rate = round(ecm_rescued_rigid / max(1, rigid_total), 4) if rigid_total else 0.0
    top_ecm_sigmas = [s for s, _ in sorted(best_sigma_hits.items(), key=lambda kv: kv[1], reverse=True)]

    # 6. Shanks' SQUFOF Compression Depth Profiler (tracks hit rate + median steps per multiplier k)
    sq_sample = corpus[:24]
    sq_hits_by_k: dict[int, list[int]] = {k: [] for k in SQUFOF_SIM_K}
    sq_any_solved = 0
    for rec in sq_sample:
        solved_this = False
        for k in SQUFOF_SIM_K:
            st = _squfof_steps_fast(rec["n"], k, max_fwd=140)
            if st > 0:
                sq_hits_by_k[k].append(st)
                solved_this = True
        if solved_this:
            sq_any_solved += 1

    ranked_sq_k = sorted(
        SQUFOF_SIM_K,
        key=lambda k: (len(sq_hits_by_k[k]), -(sum(sq_hits_by_k[k]) / max(1, len(sq_hits_by_k[k])))),
        reverse=True,
    )
    all_sq_depths = sorted(d for lst in sq_hits_by_k.values() for d in lst)
    median_sq_depth = all_sq_depths[len(all_sq_depths) // 2] if all_sq_depths else 0
    sq_hit_rate = round(sq_any_solved / max(1, len(sq_sample)), 4)

    # 7. GF(2) Bit-Vector Smooth-Relation Density Probe (Quadratic Sieve feasibility around isqrt(n))
    gf2_sample = corpus[:16]
    full_smooth = 0
    partial_smooth = 0
    total_trials = 0
    for rec in gf2_sample:
        n = rec["n"]
        root = math.isqrt(n)
        for off in range(1, 65):
            total_trials += 1
            rem = (root + off) * (root + off) - n
            if rem <= 0:
                continue
            for p_fb in _GF2_FACTOR_BASE:
                while rem % p_fb == 0:
                    rem //= p_fb
            if rem == 1:
                full_smooth += 1
            elif rem < 2000:
                partial_smooth += 1
    gf2_smooth_rate = round(full_smooth / max(1, total_trials), 4)
    gf2_partial_rate = round((full_smooth + partial_smooth) / max(1, total_trials), 4)

    # Persist top verified algebraic & compression discoveries permanently to SQLite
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
    save_evolved_equation(
        bits,
        "python_algebra_sim",
        "ecm_suyama_twisted_clock",
        f"4-curve Suyama ECM sigma={top_ecm_sigmas} (B1=97, rigid_rescue={ecm_rescue_rate:.2f})",
        ecm_hit_rate,
        ecm_rescue_rate,
        1 if ecm_hit_rate > 0.15 else 0,
    )
    save_evolved_equation(
        bits,
        "python_algebra_sim",
        "squfof_compress_profile",
        f"SQUFOF k={ranked_sq_k[:5]} (<=140 steps, median_depth={median_sq_depth})",
        sq_hit_rate,
        sq_hit_rate,
        1 if sq_hit_rate > 0.15 else 0,
    )

    sample_ratios = [round(safe_ratio(r["q"], r["p"]), 3) for r in corpus[:8]]
    return {
        "corpus_size": n_total,
        "lucas_p_plus_1_best": {"rule": best_lucas_rule[0], "hit_rate": best_lucas_rule[1][1]},
        "pollard_p_minus_1_best": {"rule": best_p1_rule[0], "hit_rate": best_p1_rule[1]},
        "fair_twisted_orbit_best": {"rule": best_orbit_rule[0], "hit_rate": best_orbit_rule[1]},
        "empirical_lehman_top_k": ranked_emp_k[:16],
        "empirical_lehman_peak_rate": best_k_hit_rate,
        "ecm_suyama_4curve": {
            "hit_rate": ecm_hit_rate,
            "rigid_key_rescue_rate": ecm_rescue_rate,
            "top_sigmas": top_ecm_sigmas,
        },
        "squfof_compression_profile": {
            "hit_rate_140_steps": sq_hit_rate,
            "median_depth": median_sq_depth,
            "top_multipliers": ranked_sq_k[:6],
        },
        "gf2_smooth_density": {
            "fb_97_smooth_rate": gf2_smooth_rate,
            "with_1_large_prime_rate": gf2_partial_rate,
        },
        "sample_hard_q_over_p_ratios": sample_ratios,
    }