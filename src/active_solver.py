import math
from probe_budget import ProbeBudget

_W1_CHUNKS = (512 * 729 * 625 * 343, 121 * 169 * 289 * 19, 23 * 29 * 31 * 37, 41 * 43 * 47)
_W2_CHUNKS = (53 * 59 * 61 * 67, 71 * 73 * 79 * 83, 89 * 97 * 101 * 103, 107 * 109 * 113 * 127, 131 * 137 * 139)
_W3_CHUNKS = (
    149 * 151 * 157 * 163, 167 * 173 * 179 * 181, 191 * 193 * 197 * 199, 211 * 223 * 227 * 229,
    233 * 239 * 241 * 251, 257 * 263 * 269 * 271, 277 * 281 * 283 * 293, 307 * 311 * 313,
)
_W4_CHUNKS = (
    317 * 331 * 337 * 347, 349 * 353 * 359 * 367, 373 * 379 * 383 * 389, 397 * 401 * 409 * 419,
    421 * 431 * 433 * 439, 443 * 449 * 457 * 461, 463 * 467 * 479 * 487, 491 * 499 * 503 * 509,
    521 * 523 * 541 * 547, 557 * 563 * 569 * 571, 577 * 587 * 593 * 599, 601 * 607 * 613 * 617,
    619 * 631 * 641 * 643, 647 * 653 * 659 * 661, 673 * 677 * 683 * 691, 701 * 709 * 719 * 727,
    733 * 739 * 743 * 751, 757 * 761 * 769 * 773, 787 * 797 * 809 * 811, 821 * 823 * 827 * 829,
    839 * 853 * 857 * 859, 863 * 877 * 881 * 883, 887 * 907 * 911 * 919, 929 * 937 * 941 * 947,
    953 * 967 * 971 * 977, 983 * 991 * 997,
)
_ECM_W1 = (512, 729, 625, 343, 121, 169, 289, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD210_BABIES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_SIGMAS_1 = (6, 23, 11, 17, 29, 37, 7, 13, 19)
_SIGMAS_2 = (31, 41, 43, 47, 53, 59)
_FB = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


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


def _build_exp(chunks: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for ch in chunks:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= ch
    return k


def _gf2_smooth_square(n: int, mults: tuple[int, ...], budget: ProbeBudget) -> int:
    masks, rx, rv = [], [], []
    for km in mults[:2]:
        kn = km * n
        s = math.isqrt(kn)
        for dx in range(-40, 41):
            if budget.used + 8 >= budget.limit or len(masks) >= 19:
                break
            budget.step()
            x = s + dx
            val = x * x - kn
            if val == 0:
                g = budget.gcd(x, n)
                if 1 < g < n:
                    return g
                continue
            mask = (1 << 15) if val < 0 else 0
            v = -val if val < 0 else val
            av = v
            for i in range(15):
                p = _FB[i]
                while v % p == 0:
                    budget.step()
                    v //= p
                    mask ^= (1 << i)
            if v == 1:
                masks.append(mask)
                rx.append(x)
                rv.append(av)
    if len(masks) >= 16 and budget.used + 10 < budget.limit:
        for dep in budget.gf2_combine(masks, max_deps=4):
            xs, ys_prod = 1, 1
            for idx in dep:
                if budget.used >= budget.limit:
                    break
                budget.step()
                xs = (xs * rx[idx]) % n
                ys_prod *= rv[idx]
            y = math.isqrt(ys_prod)
            if y * y == ys_prod and budget.used < budget.limit:
                g = budget.gcd((xs - y) % n, n)
                if 1 < g < n:
                    return g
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
        u, v = ((xc - zc) * xpS) % n, ((xc + zc) * xmS) % n
        xp, zp, xc, zc = xc, zc, (zp * (u + v) * (u + v)) % n, (xp * (u - v) * (u - v)) % n
    return 0


def _ecm3_mod210_stage2(c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int], n: int, k_max: int, budget: ProbeBudget) -> int:
    x0, z0, k0 = c0
    x1, z1, k1 = c1
    x2, z2, k2 = c2
    bab0, bab1, bab2 = [(x0, z0)], [(x1, z1)], [(x2, z2)]
    za0, za1, za2 = z0, z1, z2
    for b in _MOD210_BABIES:
        if budget.used + 10 >= budget.limit:
            return 0
        p0 = budget.ecm_mul(x0, z0, b, k0, n)
        p1 = budget.ecm_mul(x1, z1, b, k1, n)
        p2 = budget.ecm_mul(x2, z2, b, k2, n)
        bab0.append(p0)
        bab1.append(p1)
        bab2.append(p2)
        za0, za1, za2 = (za0 * p0[1]) % n, (za1 * p1[1]) % n, (za2 * p2[1]) % n
    if budget.used + 12 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(x0, z0, 210, k0, n)
    xc0, zc0 = budget.ecm_mul(x0, z0, 420, k0, n)
    xS1, zS1 = budget.ecm_mul(x1, z1, 210, k1, n)
    xc1, zc1 = budget.ecm_mul(x1, z1, 420, k1, n)
    xS2, zS2 = budget.ecm_mul(x2, z2, 210, k2, n)
    xc2, zc2 = budget.ecm_mul(x2, z2, 420, k2, n)
    xp0, zp0, xp1, zp1, xp2, zp2 = xS0, zS0, xS1, zS1, xS2, zS2
    for zc_chk, co in ((za0 * zS0 * zc0, c0), (za1 * zS1 * zc1, c1), (za2 * zS2 * zc2, c2)):
        gb = budget.gcd(zc_chk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            f = _split_ecm_wave(co[0], co[1], co[2], _MOD210_BABIES + (210, 420), n, budget)
            if 1 < f < n:
                return f
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23 = bab0
    b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23 = bab1
    q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21, q22, q23 = bab2
    prod, steps = 1, 0
    s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
    for k in range(2, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        d0 = ((xc0 * a0[1] - zc0 * a0[0]) * (xc0 * a1[1] - zc0 * a1[0]) * (xc0 * a2[1] - zc0 * a2[0]) * (xc0 * a3[1] - zc0 * a3[0]) * (xc0 * a4[1] - zc0 * a4[0]) * (xc0 * a5[1] - zc0 * a5[0]) * (xc0 * a6[1] - zc0 * a6[0]) * (xc0 * a7[1] - zc0 * a7[0]) * (xc0 * a8[1] - zc0 * a8[0]) * (xc0 * a9[1] - zc0 * a9[0]) * (xc0 * a10[1] - zc0 * a10[0]) * (xc0 * a11[1] - zc0 * a11[0]) * (xc0 * a12[1] - zc0 * a12[0]) * (xc0 * a13[1] - zc0 * a13[0]) * (xc0 * a14[1] - zc0 * a14[0]) * (xc0 * a15[1] - zc0 * a15[0]) * (xc0 * a16[1] - zc0 * a16[0]) * (xc0 * a17[1] - zc0 * a17[0]) * (xc0 * a18[1] - zc0 * a18[0]) * (xc0 * a19[1] - zc0 * a19[0]) * (xc0 * a20[1] - zc0 * a20[0]) * (xc0 * a21[1] - zc0 * a21[0]) * (xc0 * a22[1] - zc0 * a22[0]) * (xc0 * a23[1] - zc0 * a23[0])) % n
        d1 = ((xc1 * b0[1] - zc1 * b0[0]) * (xc1 * b1[1] - zc1 * b1[0]) * (xc1 * b2[1] - zc1 * b2[0]) * (xc1 * b3[1] - zc1 * b3[0]) * (xc1 * b4[1] - zc1 * b4[0]) * (xc1 * b5[1] - zc1 * b5[0]) * (xc1 * b6[1] - zc1 * b6[0]) * (xc1 * b7[1] - zc1 * b7[0]) * (xc1 * b8[1] - zc1 * b8[0]) * (xc1 * b9[1] - zc1 * b9[0]) * (xc1 * b10[1] - zc1 * b10[0]) * (xc1 * b11[1] - zc1 * b11[0]) * (xc1 * b12[1] - zc1 * b12[0]) * (xc1 * b13[1] - zc1 * b13[0]) * (xc1 * b14[1] - zc1 * b14[0]) * (xc1 * b15[1] - zc1 * b15[0]) * (xc1 * b16[1] - zc1 * b16[0]) * (xc1 * b17[1] - zc1 * b17[0]) * (xc1 * b18[1] - zc1 * b18[0]) * (xc1 * b19[1] - zc1 * b19[0]) * (xc1 * b20[1] - zc1 * b20[0]) * (xc1 * b21[1] - zc1 * b21[0]) * (xc1 * b22[1] - zc1 * b22[0]) * (xc1 * b23[1] - zc1 * b23[0])) % n
        d2a = (xc2 * q0[1] - zc2 * q0[0]) * (xc2 * q1[1] - zc2 * q1[0]) * (xc2 * q2[1] - zc2 * q2[0]) * (xc2 * q3[1] - zc2 * q3[0]) * (xc2 * q4[1] - zc2 * q4[0]) * (xc2 * q5[1] - zc2 * q5[0]) * (xc2 * q6[1] - zc2 * q6[0]) * (xc2 * q7[1] - zc2 * q7[0]) * (xc2 * q8[1] - zc2 * q8[0]) * (xc2 * q9[1] - zc2 * q9[0]) * (xc2 * q10[1] - zc2 * q10[0]) * (xc2 * q11[1] - zc2 * q11[0])
        d2b = (xc2 * q12[1] - zc2 * q12[0]) * (xc2 * q13[1] - zc2 * q13[0]) * (xc2 * q14[1] - zc2 * q14[0]) * (xc2 * q15[1] - zc2 * q15[0]) * (xc2 * q16[1] - zc2 * q16[0]) * (xc2 * q17[1] - zc2 * q17[0]) * (xc2 * q18[1] - zc2 * q18[0]) * (xc2 * q19[1] - zc2 * q19[0]) * (xc2 * q20[1] - zc2 * q20[0]) * (xc2 * q21[1] - zc2 * q21[0]) * (xc2 * q22[1] - zc2 * q22[0]) * (xc2 * q23[1] - zc2 * q23[0])
        prod = (prod * d0 * d1 * d2a * d2b * zc0 * zc1 * zc2) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in ((s0, bab0, xpS0, xmS0), (s1, bab1, xpS1, xmS1), (s2, bab2, xpS2, xmS2)):
                    f = _ecm_s2_split(sx[0], sx[1], sx[2], sx[3], bx, xpSx, xmSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        u0, v0 = ((xc0 - zc0) * xpS0) % n, ((xc0 + zc0) * xmS0) % n
        xp0, zp0, xc0, zc0 = xc0, zc0, (zp0 * (u0 + v0) * (u0 + v0)) % n, (xp0 * (u0 - v0) * (u0 - v0)) % n
        u1, v1 = ((xc1 - zc1) * xpS1) % n, ((xc1 + zc1) * xmS1) % n
        xp1, zp1, xc1, zc1 = xc1, zc1, (zp1 * (u1 + v1) * (u1 + v1)) % n, (xp1 * (u1 - v1) * (u1 - v1)) % n
        u2, v2 = ((xc2 - zc2) * xpS2) % n, ((xc2 + zc2) * xmS2) % n
        xp2, zp2, xc2, zc2 = xc2, zc2, (zp2 * (u2 + v2) * (u2 + v2)) % n, (xp2 * (u2 - v2) * (u2 - v2)) % n
        if steps == 0:
            s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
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


def _parallel3_mod210_lucas_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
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
    vS0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, 420, n)
    vS1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, 420, n)
    vS2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, 420, n)
    vp0, vp1, vp2 = vS0, vS1, vS2
    prod, steps, sp0, sc0, sp1, sc1, sp2, sc2 = 1, 0, vp0, vc0, vp1, vc1, vp2, vc2
    for k in range(2, k_max + 1):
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
    for val_g, tag_g in ((c, "gcd_shared"), (15015, "small_prime_trial")):
        if budget.used < budget.limit:
            res = _solve(budget.gcd(val_g, n), tag_g)
            if res:
                return res
    for p_cand in hints.get("p_beam_candidates", [])[:3]:
        if budget.used >= budget.limit:
            break
        if isinstance(p_cand, int) and 1 < p_cand < n:
            res = _solve(budget.gcd(p_cand, n), "small_prime_trial")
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
    if 12 <= n.bit_length() <= 50:
        res = _solve(_gf2_smooth_square(n, tuple(hints.get("squfof_multipliers") or (1, 3, 5, 7)), budget), "gf2_smooth_square")
        if res:
            return res
    kw1 = _build_exp(_W1_CHUNKS, budget)
    hit, s1_a = _run_ecm_init(_SIGMAS_1, kw1, n, budget)
    if hit:
        return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
    kw2 = _build_exp(_W2_CHUNKS, budget)
    hit, s2_a = _advance_ecm_wave(s1_a, kw2, _ECM_W2, n, budget)
    if hit:
        return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
    hit, s1_b = _run_ecm_init(_SIGMAS_2, kw1, n, budget)
    if hit:
        return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
    hit, s2_b = _advance_ecm_wave(s1_b, kw2, _ECM_W2, n, budget)
    if hit:
        return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
    kw3 = _build_exp(_W3_CHUNKS, budget)
    hit, s3_all = _advance_ecm_wave(s2_a + s2_b, kw3, _ECM_W3, n, budget)
    if hit:
        return _solve(hit, "ecm_wave3") or (None, None, "budget_exhausted")
    k_313 = kw1 * kw2 * kw3 * (19 * 23 * 29 * 31)
    k313_cost = (k_313.bit_length() + 15) // 16
    seeds = tuple(hints.get("lucas_seeds") or (3, 4))[:2]
    v_list: list[int] = []
    if budget.used + k313_cost * 3 + 10 <= budget.limit:
        for ps in seeds:
            v = budget.lucas_v(ps % n, k_313, n)
            res = _solve(budget.gcd((v - 2) % n, n), "lucas_p_plus_1")
            if res:
                return res
            v_list.append(v)
        b = budget.powmod(2, k_313, n)
        res = _solve(budget.gcd((b - 1) % n, n), "pollard_p_minus_1")
        if res:
            return res
        if b > 1 and budget.gcd(b, n) == 1:
            v_list.append((b + pow(b, -1, n)) % n)
        k_997 = _build_exp(_W4_CHUNKS, budget)
        k997_cost = (k_997.bit_length() + 15) // 16
        if len(v_list) == 3 and budget.used + k997_cost * 3 + 10 <= budget.limit:
            v_ext: list[int] = []
            for v_cur in v_list:
                vn = budget.lucas_v(v_cur, k_997, n)
                res = _solve(budget.gcd((vn - 2) % n, n), "lucas_p_plus_1_b997")
                if res:
                    return res
                v_ext.append(vn)
            v_list = v_ext
    if len(v_list) == 3:
        res = _solve(_parallel3_mod210_lucas_stage2(v_list, n, 80, budget), "parallel3_lucas_pm1_pp1")
        if res:
            return res
    for idx in range(0, len(s3_all) - 2, 3):
        rem = budget.limit - budget.used
        if rem < 120:
            break
        k_ecm3 = min(145, ((rem - 82) * 8) // 9)
        res = _solve(_ecm3_mod210_stage2(s3_all[idx], s3_all[idx + 1], s3_all[idx + 2], n, k_ecm3, budget), "ecm3_mod210_stage2")
        if res:
            return res
    return None, None, "budget_exhausted"