import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_ECM_W1 = (512, 729, 625, 343, 121, 169, 289, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD120_BABIES = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59)
_MOD210_BABIES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_SIGMAS_1 = (6, 23, 11, 17, 29, 37, 7, 13, 19)
_SIGMAS_2 = (31, 41, 43, 47, 53, 59, 61, 67, 71)
_SIGMAS_3 = (73, 79, 83, 89)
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


def _lehman_farey_scan(n: int, hints: dict, budget: ProbeBudget) -> int:
    mults = tuple(hints.get("lehman_multipliers", [])[:8]) + (1, 2, 3, 6)
    for k in mults[:10]:
        if budget.used + 3 >= budget.limit:
            break
        budget.step()
        if not isinstance(k, int) or k <= 0:
            continue
        kn4 = (k * n) << 2
        a = math.isqrt(kn4) + 1
        for _ in range(3):
            if budget.used >= budget.limit:
                break
            budget.step()
            b2 = a * a - kn4
            if (b2 & 63) in _QR64:
                b = math.isqrt(b2)
                if b * b == b2:
                    g = budget.gcd(a - b, n)
                    if 1 < g < n:
                        return g
            a += 1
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


def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xpS: int, xmS: int, n: int, steps: int, budget: ProbeBudget) -> int:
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
        u = ((xc - zc) * xpS) % n
        v = ((xc + zc) * xmS) % n
        xn = (zp * (u + v) * (u + v)) % n
        zn = (xp * (u - v) * (u - v)) % n
        xp, zp, xc, zc = xc, zc, xn, zn
    return 0


def _paired_ecm_mod120_stage2(cA: tuple[int, int, int], cB: tuple[int, int, int], n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
    xA, zA, a24A = cA
    xB, zB, a24B = cB
    babA: list[tuple[int, int]] = [(xA, zA)]
    babB: list[tuple[int, int]] = [(xB, zB)]
    zaccA, zaccB = zA, zB
    for b in _MOD120_BABIES:
        if budget.used + 6 >= budget.limit:
            return 0
        xa, za = budget.ecm_mul(xA, zA, b, a24A, n)
        xb, zb = budget.ecm_mul(xB, zB, b, a24B, n)
        babA.append((xa, za))
        babB.append((xb, zb))
        zaccA = (zaccA * za) % n
        zaccB = (zaccB * zb) % n
    if budget.used + 10 >= budget.limit:
        return 0
    xSA, zSA = budget.ecm_mul(xA, zA, 120, a24A, n)
    xpA, zpA = budget.ecm_mul(xA, zA, (k_start - 1) * 120, a24A, n)
    xcA, zcA = budget.ecm_mul(xA, zA, k_start * 120, a24A, n)
    xSB, zSB = budget.ecm_mul(xB, zB, 120, a24B, n)
    xpB, zpB = budget.ecm_mul(xB, zB, (k_start - 1) * 120, a24B, n)
    xcB, zcB = budget.ecm_mul(xB, zB, k_start * 120, a24B, n)
    for za_chk, c_orig in ((zaccA * zSA * zpA, cA), (zaccB * zSB * zpB, cB)):
        gb = budget.gcd(za_chk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            f = _split_ecm_wave(c_orig[0], c_orig[1], c_orig[2], _MOD120_BABIES + (120,), n, budget)
            if 1 < f < n:
                return f
    xpSA, xmSA = (xSA + zSA) % n, (xSA - zSA) % n
    xpSB, xmSB = (xSB + zSB) % n, (xSB - zSB) % n
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15 = babA
    b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15 = babB
    prod, steps = 1, 0
    sA = (xpA, zpA, xcA, zcA)
    sB = (xpB, zpB, xcB, zcB)
    for k in range(k_start, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        dA1 = ((xcA * a0[1] - zcA * a0[0]) * (xcA * a1[1] - zcA * a1[0]) * (xcA * a2[1] - zcA * a2[0]) * (xcA * a3[1] - zcA * a3[0]) * (xcA * a4[1] - zcA * a4[0]) * (xcA * a5[1] - zcA * a5[0]) * (xcA * a6[1] - zcA * a6[0]) * (xcA * a7[1] - zcA * a7[0])) % n
        dA2 = ((xcA * a8[1] - zcA * a8[0]) * (xcA * a9[1] - zcA * a9[0]) * (xcA * a10[1] - zcA * a10[0]) * (xcA * a11[1] - zcA * a11[0]) * (xcA * a12[1] - zcA * a12[0]) * (xcA * a13[1] - zcA * a13[0]) * (xcA * a14[1] - zcA * a14[0]) * (xcA * a15[1] - zcA * a15[0])) % n
        dB1 = ((xcB * b0[1] - zcB * b0[0]) * (xcB * b1[1] - zcB * b1[0]) * (xcB * b2[1] - zcB * b2[0]) * (xcB * b3[1] - zcB * b3[0]) * (xcB * b4[1] - zcB * b4[0]) * (xcB * b5[1] - zcB * b5[0]) * (xcB * b6[1] - zcB * b6[0]) * (xcB * b7[1] - zcB * b7[0])) % n
        dB2 = ((xcB * b8[1] - zcB * b8[0]) * (xcB * b9[1] - zcB * b9[0]) * (xcB * b10[1] - zcB * b10[0]) * (xcB * b11[1] - zcB * b11[0]) * (xcB * b12[1] - zcB * b12[0]) * (xcB * b13[1] - zcB * b13[0]) * (xcB * b14[1] - zcB * b14[0]) * (xcB * b15[1] - zcB * b15[0])) % n
        prod = (prod * dA1 * dA2 * dB1 * dB2 * zcA * zcB) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                fA = _ecm_s2_split(sA[0], sA[1], sA[2], sA[3], babA, xpSA, xmSA, n, steps, budget)
                if 1 < fA < n:
                    return fA
                return _ecm_s2_split(sB[0], sB[1], sB[2], sB[3], babB, xpSB, xmSB, n, steps, budget)
            prod, steps = 1, 0
        uA, vA = ((xcA - zcA) * xpSA) % n, ((xcA + zcA) * xmSA) % n
        xnA, znA = (zpA * (uA + vA) * (uA + vA)) % n, (xpA * (uA - vA) * (uA - vA)) % n
        xpA, zpA, xcA, zcA = xcA, zcA, xnA, znA
        uB, vB = ((xcB - zcB) * xpSB) % n, ((xcB + zcB) * xmSB) % n
        xnB, znB = (zpB * (uB + vB) * (uB + vB)) % n, (xpB * (uB - vB) * (uB - vB)) % n
        xpB, zpB, xcB, zcB = xcB, zcB, xnB, znB
        if steps == 0:
            sA = (xpA, zpA, xcA, zcA)
            sB = (xpB, zpB, xcB, zcB)
    return 0


def _split_lucas_series(vp: int, vc: int, babies: list[int], vS: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in babies:
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * vS - vp) % n
    return 0


def _parallel3_mod210_lucas_stage2(v_list: list[int], n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
    if len(v_list) < 3 or budget.used + 80 >= budget.limit:
        return 0
    v0, v1, v2 = v_list[0], v_list[1], v_list[2]
    b0, b1, b2 = [v0], [v1], [v2]
    for r in _MOD210_BABIES:
        if budget.used + 8 >= budget.limit:
            return 0
        b0.append(budget.lucas_v(v0, r, n))
        b1.append(budget.lucas_v(v1, r, n))
        b2.append(budget.lucas_v(v2, r, n))
    vS0, vp0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, (k_start - 1) * 210, n), budget.lucas_v(v0, k_start * 210, n)
    vS1, vp1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, (k_start - 1) * 210, n), budget.lucas_v(v1, k_start * 210, n)
    vS2, vp2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, (k_start - 1) * 210, n), budget.lucas_v(v2, k_start * 210, n)
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2 = vp0, vc0, vp1, vc1, vp2, vc2
    for k in range(k_start, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d0a = ((vc0 - b0[0]) * (vc0 - b0[1]) * (vc0 - b0[2]) * (vc0 - b0[3]) * (vc0 - b0[4]) * (vc0 - b0[5]) * (vc0 - b0[6]) * (vc0 - b0[7]) * (vc0 - b0[8]) * (vc0 - b0[9]) * (vc0 - b0[10]) * (vc0 - b0[11])) % n
        d0b = ((vc0 - b0[12]) * (vc0 - b0[13]) * (vc0 - b0[14]) * (vc0 - b0[15]) * (vc0 - b0[16]) * (vc0 - b0[17]) * (vc0 - b0[18]) * (vc0 - b0[19]) * (vc0 - b0[20]) * (vc0 - b0[21]) * (vc0 - b0[22]) * (vc0 - b0[23])) % n
        d1a = ((vc1 - b1[0]) * (vc1 - b1[1]) * (vc1 - b1[2]) * (vc1 - b1[3]) * (vc1 - b1[4]) * (vc1 - b1[5]) * (vc1 - b1[6]) * (vc1 - b1[7]) * (vc1 - b1[8]) * (vc1 - b1[9]) * (vc1 - b1[10]) * (vc1 - b1[11])) % n
        d1b = ((vc1 - b1[12]) * (vc1 - b1[13]) * (vc1 - b1[14]) * (vc1 - b1[15]) * (vc1 - b1[16]) * (vc1 - b1[17]) * (vc1 - b1[18]) * (vc1 - b1[19]) * (vc1 - b1[20]) * (vc1 - b1[21]) * (vc1 - b1[22]) * (vc1 - b1[23])) % n
        d2a = ((vc2 - b2[0]) * (vc2 - b2[1]) * (vc2 - b2[2]) * (vc2 - b2[3]) * (vc2 - b2[4]) * (vc2 - b2[5]) * (vc2 - b2[6]) * (vc2 - b2[7]) * (vc2 - b2[8]) * (vc2 - b2[9]) * (vc2 - b2[10]) * (vc2 - b2[11])) % n
        d2b = ((vc2 - b2[12]) * (vc2 - b2[13]) * (vc2 - b2[14]) * (vc2 - b2[15]) * (vc2 - b2[16]) * (vc2 - b2[17]) * (vc2 - b2[18]) * (vc2 - b2[19]) * (vc2 - b2[20]) * (vc2 - b2[21]) * (vc2 - b2[22]) * (vc2 - b2[23])) % n
        prod = (prod * d0a * d0b * d1a * d1b * d2a * d2b) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for spx, scx, bx, vSx in ((sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2)):
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2 = vp0, vc0, vp1, vc1, vp2, vc2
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
    if e <= 11:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    res = _solve(_lehman_farey_scan(n, hints, budget), "ml_lehman_farey")
    if res:
        return res
    kw1 = _build_exp(_ECM_W1, budget)
    hit, s1_a = _run_ecm_init(_SIGMAS_1, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    kw2 = _build_exp(_ECM_W2, budget)
    hit, s2_a = _advance_ecm_wave(s1_a, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, s1_b = _run_ecm_init(_SIGMAS_2, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, s2_b = _advance_ecm_wave(s1_b, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    kw3 = _build_exp(_ECM_W3, budget)
    hit, s3_all = _advance_ecm_wave(s2_a + s2_b, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    k_s1 = kw1 * kw2 * kw3
    k_cost = (k_s1.bit_length() + 15) // 16
    s_neg, s_pos = 0, 0
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if budget.used + 20 >= budget.limit or (s_neg and s_pos):
            break
        budget.step()
        d_jac = cand_s * cand_s - 4
        j = _jacobi(d_jac, n, budget)
        if j == 0:
            res = _solve(budget.gcd(d_jac, n), "lucas_p_plus_1")
            if res:
                return res
        elif j == -1 and s_neg == 0:
            s_neg = cand_s
        elif j == 1 and s_pos == 0:
            s_pos = cand_s
    v_list: list[int] = []
    if budget.used + k_cost * 3 + 10 <= budget.limit:
        for p_seed in (s_neg or 5, s_pos or 7):
            v = budget.lucas_v(p_seed % n, k_s1, n)
            g = budget.gcd((v - 2) % n, n)
            res = _solve(g, "lucas_p_plus_1")
            if res:
                return res
            if g == 1:
                v_list.append(v)
        b = budget.powmod(2, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        res = _solve(g, "pollard_p_minus_1")
        if res:
            return res
        if g == 1 and b > 1 and budget.gcd(b, n) == 1:
            v_list.append((b + pow(b, -1, n)) % n)
    if len(v_list) == 3:
        res = _solve(_parallel3_mod210_lucas_stage2(v_list, n, 2, 50, budget), "parallel3_lucas_pm1_pp1")
        if res:
            return res
    for idx in range(0, len(s3_all) - 1, 2):
        if budget.used + 112 >= budget.limit:
            break
        res = _solve(_paired_ecm_mod120_stage2(s3_all[idx], s3_all[idx + 1], n, 3, 70, budget), "ecm_paired_mod120")
        if res:
            return res
    hit, s1_c = _run_ecm_init(_SIGMAS_3, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, s2_c = _advance_ecm_wave(s1_c, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, s3_c = _advance_ecm_wave(s2_c, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    for idx in range(0, len(s3_c) - 1, 2):
        if budget.used + 95 >= budget.limit:
            break
        res = _solve(_paired_ecm_mod120_stage2(s3_c[idx], s3_c[idx + 1], n, 3, 55, budget), "ecm_paired_mod120")
        if res:
            return res
    return None, None, "budget_exhausted"