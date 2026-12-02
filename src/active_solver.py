import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (
    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
)
_SIGMAS_A = (6, 23, 11, 17, 29, 37)
_SIGMAS_B = (7, 13, 19, 31, 41, 43)
_SIGMAS_C = (47, 53, 59, 61)
_CAND_SQUFOF_K = (15, 5, 1, 3, 7, 11, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)


def _derive_private_and_decrypt(p: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None, None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    return pow(c, d, n), d


def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
    if val < 0 or e <= 0:
        return None
    if val <= 1:
        return val
    lo = 1 << ((val.bit_length() - 1) // e)
    hi = lo << 1
    while lo <= hi and budget.used < budget.limit:
        budget.step()
        mid = (lo + hi) >> 1
        p_val = pow(mid, e)
        if p_val == val:
            return mid
        lo, hi = (mid + 1, hi) if p_val < val else (lo, mid - 1)
    return None


def _jacobi(a: int, n: int, budget: ProbeBudget) -> int:
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    res = 1
    while a != 0 and budget.used < budget.limit:
        budget.step()
        tz = (a & -a).bit_length() - 1
        if tz:
            a >>= tz
            if (tz & 1) == 1 and (n & 7) in (3, 5):
                res = -res
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for q in powers:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= q
    return k


def _fermat_mod8(n: int, max_steps: int, budget: ProbeBudget) -> int:
    a = math.isqrt(n) + 1
    if (a & 1) != (1 if (n & 3) == 1 else 0):
        a += 1
    b2 = a * a - n
    for _ in range(max_steps):
        if budget.used >= budget.limit:
            break
        budget.step()
        if (b2 & 63) in _QR64:
            b = math.isqrt(b2)
            if b * b == b2 and 1 < a - b < n:
                return a - b
        b2 += (a << 2) + 4
        a += 2
    return 0


def _split_ecm_wave(x: int, z: int, a24: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cx, cz = x, z
    for q in primes:
        if budget.used + 3 >= budget.limit:
            break
        cx, cz = budget.ecm_mul(cx, cz, q, a24, n)
        g = budget.gcd(cz, n)
        if 1 < g < n:
            return g
    return 0


def _run_ecm_init(sigmas: tuple[int, ...], kw1: int, n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    c_w1 = (kw1.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for sigma in sigmas:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sigma, n)
        if x == 0:
            if 1 < z < n:
                return z, surv
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, _ECM_W1, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _advance_ecm_wave(curves: list[tuple[int, int, int]], kw: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    cost = (kw.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + cost + 2 > budget.limit:
            break
        x1, z1 = budget.ecm_mul(x, z, kw, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, primes, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xp60: int, xm60: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 2 >= budget.limit:
            break
        gz = budget.gcd(zc, n)
        if 1 < gz < n:
            return gz
        for xb, zb in babies:
            if budget.used >= budget.limit:
                break
            g = budget.gcd((xc * zb - zc * xb) % n, n)
            if 1 < g < n:
                return g
        u = ((xc - zc) * xp60) % n
        v = ((xc + zc) * xm60) % n
        xn = (zp * (u + v) * (u + v)) % n
        zn = (xp * (u - v) * (u - v)) % n
        xp, zp, xc, zc = xc, zc, xn, zn
    return 0


def _ecm_mod60_stage2(x: int, z: int, a24: int, n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
    babies: list[tuple[int, int]] = [(x, z)]
    z_acc = z
    for b in (7, 11, 13, 17, 19, 23, 29):
        if budget.used + 4 >= budget.limit:
            return 0
        xb, zb = budget.ecm_mul(x, z, b, a24, n)
        babies.append((xb, zb))
        z_acc = (z_acc * zb) % n
    if budget.used + 6 >= budget.limit:
        return 0
    x60, z60 = budget.ecm_mul(x, z, 60, a24, n)
    x_prev, z_prev = budget.ecm_mul(x, z, (k_start - 1) * 60, a24, n)
    x_cur, z_cur = budget.ecm_mul(x, z, k_start * 60, a24, n)
    gb = budget.gcd((z_acc * z60 * z_prev) % n, n)
    if 1 < gb < n:
        return gb
    if gb == n:
        return 0
    xp60, xm60 = (x60 + z60) % n, (x60 - z60) % n
    b0, b1, b2, b3, b4, b5, b6, b7 = babies
    prod, steps = 1, 0
    sx_p, sz_p, sx_c, sz_c = x_prev, z_prev, x_cur, z_cur
    for k in range(k_start, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        d1 = ((x_cur * b0[1] - z_cur * b0[0]) * (x_cur * b1[1] - z_cur * b1[0])) % n
        d2 = ((x_cur * b2[1] - z_cur * b2[0]) * (x_cur * b3[1] - z_cur * b3[0])) % n
        d3 = ((x_cur * b4[1] - z_cur * b4[0]) * (x_cur * b5[1] - z_cur * b5[0])) % n
        d4 = ((x_cur * b6[1] - z_cur * b6[0]) * (x_cur * b7[1] - z_cur * b7[0])) % n
        prod = (prod * d1 * d2 * d3 * d4 * z_cur) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return _ecm_s2_split(sx_p, sz_p, sx_c, sz_c, babies, xp60, xm60, n, steps, budget)
            prod, steps = 1, 0
        u = ((x_cur - z_cur) * xp60) % n
        v = ((x_cur + z_cur) * xm60) % n
        x_next = (z_prev * (u + v) * (u + v)) % n
        z_next = (x_prev * (u - v) * (u - v)) % n
        x_prev, z_prev, x_cur, z_cur = x_cur, z_cur, x_next, z_next
        if steps == 0:
            sx_p, sz_p, sx_c, sz_c = x_prev, z_prev, x_cur, z_cur
    if steps > 0 and prod != 1 and budget.used < budget.limit:
        g = budget.gcd(prod, n)
        if 1 < g < n:
            return g
        if g == n:
            return _ecm_s2_split(sx_p, sz_p, sx_c, sz_c, babies, xp60, xm60, n, steps, budget)
    return 0


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, max_rev: int, budget: ProbeBudget) -> int:
    if r <= 1 or budget.used >= budget.limit:
        return 0
    g = budget.gcd(r, n)
    if 1 < g < n:
        return g
    P_prev = ((S - P_sq) // r) * r + P_sq
    Q_prev, Q_cur = r, (D - P_prev * P_prev) // r
    for _ in range(min(max_rev, budget.limit - budget.used)):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_st = (S + P_prev) // Q_cur
        P_cur = q_st * Q_cur - P_prev
        if P_cur == P_prev:
            f = budget.gcd(Q_cur, n) if budget.used < budget.limit else 0
            return f if 1 < f < n else 0
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_prev + q_st * (P_prev - P_cur)
    return 0


def _adaptive_squfof(n: int, hints: dict, end_limit: int, max_steps: int, budget: ProbeBudget) -> int:
    scored: list[tuple[int, int]] = []
    seen: set[int] = set()
    cands = tuple(hints.get("squfof_multipliers", [])[:6]) + _CAND_SQUFOF_K
    for k in cands:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(k, int) and k > 0 and k not in seen:
            seen.add(k)
            kn = k * n
            sc = 4 if (kn & 7) == 1 else (2 if (kn & 3) == 1 else 0)
            sc += (2 if (kn % 3) == 1 else 0) + (1 if (kn % 5) in (1, 4) else 0)
            scored.append((sc, k))
    scored.sort(reverse=True)
    states: list[list] = []
    k_idx, idx = 0, 0
    while (states or k_idx < len(scored)) and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        if len(states) < 3 and k_idx < len(scored):
            k = scored[k_idx][1]
            k_idx += 1
            g = budget.gcd(k, n)
            if 1 < g < n:
                return g
            if g == 1:
                D = k * n
                S = math.isqrt(D)
                if S * S == D:
                    f = budget.gcd(S, n) if budget.used < budget.limit else 0
                    if 1 < f < n:
                        return f
                else:
                    states.append([D, S, 1, S, D - S * S, 0, k, set(), 2 * math.isqrt(2 * S)])
            if not states:
                continue
        idx = 0 if idx >= len(states) else idx
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i, k, bad, L = st
        if Q_cur <= 0:
            states.pop(idx)
            continue
        step_i += 1
        q_st = (S + P_prev) // Q_cur
        P_cur = q_st * Q_cur - P_prev
        Q_next = Q_prev + q_st * (P_prev - P_cur)
        if Q_cur <= L and len(bad) < 24:
            bad.add(Q_cur >> 1 if (Q_cur & 1) == 0 else Q_cur)
        if P_cur == P_prev:
            f = budget.gcd(Q_cur, n) if budget.used < budget.limit else 0
            if 1 < f < n:
                return f
            states.pop(idx)
            continue
        if Q_next == 1 or step_i >= max_steps:
            states.pop(idx)
            continue
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next and r > 1 and r not in bad and (2 * k) % r != 0:
                f = _squfof_reverse_restore(D, S, P_cur, r, n, step_i + 12, budget)
                if 1 < f < n:
                    return f
                if len(bad) < 24:
                    bad.add(r)
        st[2], st[3], st[4], st[5] = Q_cur, P_cur, Q_next, step_i
        idx += 1
    return 0


def _split_mod30_lucas(vp: int, vc: int, v1: int, v7: int, v11: int, v13: int, v30: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in (v1, v7, v11, v13):
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * v30 - vp) % n
    return 0


def _mod30_bsgs_stage2(v1: int, n: int, max_k: int, budget: ProbeBudget) -> int:
    if budget.used + 10 >= budget.limit:
        return 0
    v7, v11, v13 = budget.lucas_v(v1, 7, n), budget.lucas_v(v1, 11, n), budget.lucas_v(v1, 13, n)
    v30, vp, vc = budget.lucas_v(v1, 30, n), budget.lucas_v(v1, 90, n), budget.lucas_v(v1, 120, n)
    prod, steps, sp, sc = 1, 0, vp, vc
    for k_step in range(4, max_k + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        prod = (prod * (vc - v1) * (vc - v7) * (vc - v11) * (vc - v13)) % n
        steps += 1
        if (steps & 7) == 0 or k_step == max_k:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return _split_mod30_lucas(sp, sc, v1, v7, v11, v13, v30, n, steps, budget)
            prod, steps = 1, 0
        vp, vc = vc, (vc * v30 - vp) % n
        if steps == 0:
            sp, sc = vp, vc
    return 0


def _twisted_brent(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shifts = ((c % 29) + 1, (c % 89) + 3, (n % 53) + 5, 1, 7, 11, 17, 23)
    s_idx, shift = 0, shifts[0] + (1 if shifts[0] % n in (0, n - 2) else 0)
    y = x = ys = 2
    r_pow, q_prod, step_in_r, total_steps = 1, 1, 0, 0
    while budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        q_prod = (q_prod * (x - y if x >= y else y - x)) % n
        step_in_r, total_steps = step_in_r + 1, total_steps + 1
        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                return g_orb
            if g_orb == n or total_steps >= 1600:
                if g_orb == n:
                    for _ in range(16):
                        if budget.used + 2 > budget.limit:
                            break
                        budget.step()
                        ys = (ys * ys + shift) % n
                        g_back = budget.gcd(x - ys if x >= ys else ys - x, n)
                        if 1 < g_back < n:
                            return g_back
                        if g_back == n:
                            break
                s_idx = (s_idx + 1) % len(shifts)
                shift = shifts[s_idx] + (1 if shifts[s_idx] % n in (0, n - 2) else 0)
                y = x = ys = 2
                r_pow, q_prod, step_in_r, total_steps = 1, 1, 0, 0
                continue
            ys = y
        if step_in_r == r_pow:
            x, ys, r_pow, step_in_r = y, y, r_pow << 1, 0
    return 0


def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
    hints = ml_hints or {}
    def _solve(p: int, tag: str) -> tuple[int, int | None, str] | None:
        if 1 < p < n:
            m, d = _derive_private_and_decrypt(p, n, e, c)
            if m is not None:
                return m, d, tag
        return None
    root = math.isqrt(n)
    if root * root == n:
        res = _solve(root, "square_root")
        if res:
            return res
    if (n & 1) == 0:
        res = _solve(2, "small_prime_trial")
        if res:
            return res
    if budget.used < budget.limit:
        res = _solve(budget.gcd(c, n), "gcd_shared")
        if res:
            return res
    for ch in _SMALL_CHUNKS:
        if budget.used >= budget.limit:
            break
        g = budget.gcd(n, ch)
        if 1 < g < n:
            res = _solve(g, "small_prime_trial")
            if res:
                return res
        if g == n:
            for sp in _SMALL_PRIMES:
                if budget.used >= budget.limit:
                    break
                budget.step()
                if n % sp == 0:
                    res = _solve(sp, "small_prime_trial")
                    if res:
                        return res
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(p_cand, int) and 3 <= p_cand <= root and n % p_cand == 0:
            res = _solve(p_cand, "ml_bit_beam")
            if res:
                return res
    kw1 = _build_exp(_ECM_W1, budget)
    hit, surv1_a = _run_ecm_init(_SIGMAS_A, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    kw2 = _build_exp(_ECM_W2, budget)
    hit, surv2_a = _advance_ecm_wave(surv1_a, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, surv1_b = _run_ecm_init(_SIGMAS_B, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, surv2_b = _advance_ecm_wave(surv1_b, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    kw3 = _build_exp(_ECM_W3, budget)
    hit, surv3 = _advance_ecm_wave((surv2_a + surv2_b)[:10], kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    if budget.used + 72 < budget.limit:
        res = _solve(_fermat_mod8(n, 70, budget), "fermat_mod8")
        if res:
            return res
    k_s1 = kw1 * kw2 * kw3
    k_cost = (k_s1.bit_length() + 15) // 16
    p_seed = 5
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19):
        if budget.used + 20 >= budget.limit:
            break
        budget.step()
        if _jacobi(cand_s * cand_s - 4, n, budget) == -1:
            p_seed = cand_s
            break
    if budget.used + k_cost + 4 <= budget.limit:
        v = budget.lucas_v(p_seed % n, k_s1, n)
        g = budget.gcd((v - 2) % n, n)
        res = _solve(g, "lucas_p_plus_1")
        if res:
            return res
        if g == 1:
            res = _solve(_mod30_bsgs_stage2(v, n, 60, budget), "lucas_p_plus_1")
            if res:
                return res
    if budget.used + k_cost + 6 <= budget.limit:
        b = budget.powmod(2, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        res = _solve(g, "pollard_p_minus_1")
        if res:
            return res
        if g == 1 and b > 1 and budget.gcd(b, n) == 1:
            s1 = (b + pow(b, -1, n)) % n
            res = _solve(_mod30_bsgs_stage2(s1, n, 60, budget), "pollard_p_minus_1")
            if res:
                return res
    for x, z, a24 in surv3:
        if budget.used + 85 >= budget.limit:
            break
        res = _solve(_ecm_mod60_stage2(x, z, a24, n, 5, 65, budget), "ecm_stage2_mod60")
        if res:
            return res
    res = _solve(_adaptive_squfof(n, hints, min(budget.limit, budget.used + 360), 170, budget), "adaptive_mod8_squfof")
    if res:
        return res
    hit, surv1_c = _run_ecm_init(_SIGMAS_C, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, surv2_c = _advance_ecm_wave(surv1_c, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, surv3_c = _advance_ecm_wave(surv2_c, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    for x, z, a24 in surv3_c:
        if budget.used + 85 >= budget.limit:
            break
        res = _solve(_ecm_mod60_stage2(x, z, a24, n, 5, 65, budget), "ecm_stage2_mod60")
        if res:
            return res
    res = _solve(_twisted_brent(n, c, budget.limit, budget), "fair_brent_orbit")
    if res:
        return res
    return None, None, "budget_exhausted"