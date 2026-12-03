import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_W1_CHUNKS = (1024 * 729 * 625 * 343, 121 * 169 * 289 * 361, 23 * 29 * 31 * 37, 41 * 43 * 47)
_W2_CHUNKS = (53 * 59 * 61 * 67, 71 * 73 * 79 * 83, 89 * 97 * 101 * 103, 107 * 109 * 113 * 127, 131 * 137 * 139)
_W3_CHUNKS = (
    149 * 151 * 157 * 163, 167 * 173 * 179 * 181, 191 * 193 * 197 * 199, 211 * 223 * 227 * 229,
    233 * 239 * 241 * 251, 257 * 263 * 269 * 271, 277 * 281 * 283 * 293, 307 * 311 * 313,
)
_W4_EXT_CHUNKS = (
    317 * 331 * 337 * 347, 349 * 353 * 359 * 367, 373 * 379 * 383 * 389, 397 * 401 * 409 * 419,
    421 * 431 * 433 * 439, 443 * 449 * 457 * 461, 463 * 467 * 479 * 487, 491 * 499 * 503 * 509,
    521 * 523 * 541 * 547, 557 * 563 * 569 * 571, 577 * 587 * 593 * 599, 601 * 607 * 613 * 617,
    619 * 631 * 641 * 643, 647 * 653 * 659 * 661, 673 * 677 * 683 * 691, 701 * 709 * 719 * 727,
    733 * 739 * 743 * 751, 757 * 761 * 769 * 773, 787 * 797 * 809 * 811, 821 * 823 * 827 * 829,
    839 * 853 * 857 * 859, 863 * 877 * 881 * 883, 887 * 907 * 911 * 919, 929 * 937 * 941 * 947,
    953 * 967 * 971 * 977, 983 * 991 * 997 * 1009, 1013 * 1019 * 1021 * 1031, 1033 * 1039 * 1049 * 1051,
    1061 * 1063 * 1069 * 1087, 1091 * 1093 * 1097 * 1103, 1109 * 1117 * 1123 * 1129, 1151 * 1153 * 1163 * 1171,
    1181 * 1187 * 1193 * 1201, 1213 * 1217 * 1223 * 1229, 1231 * 1237 * 1249 * 1259, 1277 * 1279 * 1283 * 1289,
    1291 * 1297 * 1301 * 1303, 1307 * 1319 * 1321 * 1327,
)
_P_W1 = (1024, 729, 625, 343, 121, 169, 289, 361, 23, 29, 31, 37, 41, 43, 47)
_P_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_P_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD210_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_T16_CURVES = ((83521, 57600, 18, 1), (62742241, 38937600, 32, 9))
_DEF_VANGUARD = (6, 23, 11)
_DEF_BATCH_B = (17, 29, 37, 7, 13)
_DEF_BATCH_C = (19, 31, 41, 43, 47)
_DEF_BATCH_D = (53, 59, 61, 67, 71)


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
    rb = (val.bit_length() - 1) // e
    if rb <= 50 and val.bit_length() <= 500:
        budget.step()
        est = int(round(math.exp(math.log(val) / float(e))))
        if est > 1 and pow(est, e) == val:
            return est
        if est > 2 and pow(est - 1, e) == val:
            return est - 1
        if pow(est + 1, e) == val:
            return est + 1
        return None
    lo = 1 << rb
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


def _clean_sigmas(raw, fallback: tuple[int, ...], need: int) -> tuple[int, ...]:
    if not isinstance(raw, (list, tuple)):
        return fallback
    out = [int(s) for s in raw if isinstance(s, int) and 6 <= s <= 1000000]
    if len(out) < need:
        return fallback
    return tuple(out[:need])


def _split_s1_stream(seed: int, is_pollard: bool, exps: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cur = seed % n
    sub = 1 if is_pollard else 2
    for ek in exps:
        if budget.used + 4 >= budget.limit:
            break
        nxt = budget.powmod(cur, ek, n) if is_pollard else budget.lucas_v(cur, ek, n)
        g = budget.gcd((nxt - sub) % n, n)
        if 1 < g < n:
            return g
        if g == n:
            return 0
        cur = nxt
    return 0


def _split_ecm_wave(x: int, z: int, a24: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cx, cz = x, z
    for q in primes:
        if budget.used + 2 >= budget.limit:
            break
        cx, cz = budget.ecm_mul(cx, cz, q, a24, n)
        g = budget.gcd(cz, n)
        if 1 < g < n:
            return g
    return 0


def _advance_ecm_wave(curves: list[tuple[int, int, int]], kw: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    cost = (kw.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + cost + 2 > budget.limit:
            break
        x1, z1 = budget.ecm_mul(x, z, kw, a24, n)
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


def _init_curve_pool(sigmas: tuple[int, ...], use_t16: bool, kw1: int, n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    c_w1 = (kw1.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    if use_t16:
        for an, ad, x0, z0 in _T16_CURVES:
            if budget.used + c_w1 + 3 > budget.limit:
                break
            g0 = budget.gcd(ad, n)
            if 1 < g0 < n:
                return g0, surv
            if g0 != 1:
                continue
            a24 = (an * pow(ad, -1, n)) % n
            x1, z1 = budget.ecm_mul(x0, z0, kw1, a24, n)
            g = budget.gcd(z1, n)
            if 1 < g < n:
                return g, surv
            if g == n:
                f = _split_ecm_wave(x0, z0, a24, _P_W1, n, budget)
                if 1 < f < n:
                    return f, surv
            elif g == 1:
                surv.append((x1, z1, a24))
    for sig in sigmas:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sig, n)
        if x == 0:
            if 1 < z < n:
                return z, surv
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, _P_W1, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _build_3curve_mod210_babies(c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int], n: int, budget: ProbeBudget) -> tuple[list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]], int]:
    x0, z0, k0 = c0
    x1, z1, k1 = c1
    x2, z2, k2 = c2
    x5_0, z5_0 = budget.ecm_mul(x0, z0, 5, k0, n)
    x6_0, z6_0 = budget.ecm_mul(x0, z0, 6, k0, n)
    x7_0, z7_0 = budget.ecm_mul(x0, z0, 7, k0, n)
    x5_1, z5_1 = budget.ecm_mul(x1, z1, 5, k1, n)
    x6_1, z6_1 = budget.ecm_mul(x1, z1, 6, k1, n)
    x7_1, z7_1 = budget.ecm_mul(x1, z1, 7, k1, n)
    x5_2, z5_2 = budget.ecm_mul(x2, z2, 5, k2, n)
    x6_2, z6_2 = budget.ecm_mul(x2, z2, 6, k2, n)
    x7_2, z7_2 = budget.ecm_mul(x2, z2, 7, k2, n)
    xp6_0, xm6_0 = (x6_0 + z6_0) % n, (x6_0 - z6_0) % n
    xp6_1, xm6_1 = (x6_1 + z6_1) % n, (x6_1 - z6_1) % n
    xp6_2, xm6_2 = (x6_2 + z6_2) % n, (x6_2 - z6_2) % n
    b0, b1, b2 = [(x0, z0)], [(x1, z1)], [(x2, z2)]
    za = (z0 * z6_0 * z1 * z6_1 * z2 * z6_2) % n
    mxp0, mzp0, mxc0, mzc0 = x0, z0, x5_0, z5_0
    pxp0, pzp0, pxc0, pzc0 = x0, z0, x7_0, z7_0
    mxp1, mzp1, mxc1, mzc1 = x1, z1, x5_1, z5_1
    pxp1, pzp1, pxc1, pzc1 = x1, z1, x7_1, z7_1
    mxp2, mzp2, mxc2, mzc2 = x2, z2, x5_2, z5_2
    pxp2, pzp2, pxc2, pzc2 = x2, z2, x7_2, z7_2
    for m in range(2, 18):
        if budget.used >= budget.limit:
            break
        budget.step()
        u0a, v0a = (mxc0 - mzc0) * xp6_0, (mxc0 + mzc0) * xm6_0
        mxp0, mzp0, mxc0, mzc0 = mxc0, mzc0, (mzp0 * (u0a + v0a) * (u0a + v0a)) % n, (mxp0 * (u0a - v0a) * (u0a - v0a)) % n
        u0b, v0b = (pxc0 - pzc0) * xp6_0, (pxc0 + pzc0) * xm6_0
        pxp0, pzp0, pxc0, pzc0 = pxc0, pzc0, (pzp0 * (u0b + v0b) * (u0b + v0b)) % n, (pxp0 * (u0b - v0b) * (u0b - v0b)) % n
        u1a, v1a = (mxc1 - mzc1) * xp6_1, (mxc1 + mzc1) * xm6_1
        mxp1, mzp1, mxc1, mzc1 = mxc1, mzc1, (mzp1 * (u1a + v1a) * (u1a + v1a)) % n, (mxp1 * (u1a - v1a) * (u1a - v1a)) % n
        u1b, v1b = (pxc1 - pzc1) * xp6_1, (pxc1 + pzc1) * xm6_1
        pxp1, pzp1, pxc1, pzc1 = pxc1, pzc1, (pzp1 * (u1b + v1b) * (u1b + v1b)) % n, (pxp1 * (u1b - v1b) * (u1b - v1b)) % n
        u2a, v2a = (mxc2 - mzc2) * xp6_2, (mxc2 + mzc2) * xm6_2
        mxp2, mzp2, mxc2, mzc2 = mxc2, mzc2, (mzp2 * (u2a + v2a) * (u2a + v2a)) % n, (mxp2 * (u2a - v2a) * (u2a - v2a)) % n
        u2b, v2b = (pxc2 - pzc2) * xp6_2, (pxc2 + pzc2) * xm6_2
        pxp2, pzp2, pxc2, pzc2 = pxc2, pzc2, (pzp2 * (u2b + v2b) * (u2b + v2b)) % n, (pxp2 * (u2b - v2b) * (u2b - v2b)) % n
        if (6 * m - 1) in _MOD210_RES:
            b0.append((mxc0, mzc0))
            b1.append((mxc1, mzc1))
            b2.append((mxc2, mzc2))
            za = (za * mzc0 * mzc1 * mzc2) % n
        if (6 * m + 1) in _MOD210_RES:
            b0.append((pxc0, pzc0))
            b1.append((pxc1, pzc1))
            b2.append((pxc2, pzc2))
            za = (za * pzc0 * pzc1 * pzc2) % n
    return b0, b1, b2, za


def _build_2curve_mod210_babies(cA: tuple[int, int, int], cB: tuple[int, int, int], n: int, budget: ProbeBudget) -> tuple[list[tuple[int, int]], list[tuple[int, int]], int]:
    xA, zA, kA = cA
    xB, zB, kB = cB
    x5A, z5A = budget.ecm_mul(xA, zA, 5, kA, n)
    x6A, z6A = budget.ecm_mul(xA, zA, 6, kA, n)
    x7A, z7A = budget.ecm_mul(xA, zA, 7, kA, n)
    x5B, z5B = budget.ecm_mul(xB, zB, 5, kB, n)
    x6B, z6B = budget.ecm_mul(xB, zB, 6, kB, n)
    x7B, z7B = budget.ecm_mul(xB, zB, 7, kB, n)
    xp6A, xm6A = (x6A + z6A) % n, (x6A - z6A) % n
    xp6B, xm6B = (x6B + z6B) % n, (x6B - z6B) % n
    bA, bB = [(xA, zA)], [(xB, zB)]
    za = (zA * z6A * zB * z6B) % n
    mxpA, mzpA, mxcA, mzcA = xA, zA, x5A, z5A
    pxpA, pzpA, pxcA, pzcA = xA, zA, x7A, z7A
    mxpB, mzpB, mxcB, mzcB = xB, zB, x5B, z5B
    pxpB, pzpB, pxcB, pzcB = xB, zB, x7B, z7B
    for m in range(2, 18):
        if budget.used >= budget.limit:
            break
        budget.step()
        u1A, v1A = (mxcA - mzcA) * xp6A, (mxcA + mzcA) * xm6A
        mxpA, mzpA, mxcA, mzcA = mxcA, mzcA, (mzpA * (u1A + v1A) * (u1A + v1A)) % n, (mxpA * (u1A - v1A) * (u1A - v1A)) % n
        u2A, v2A = (pxcA - pzcA) * xp6A, (pxcA + pzcA) * xm6A
        pxpA, pzpA, pxcA, pzcA = pxcA, pzcA, (pzpA * (u2A + v2A) * (u2A + v2A)) % n, (pxpA * (u2A - v2A) * (u2A - v2A)) % n
        u1B, v1B = (mxcB - mzcB) * xp6B, (mxcB + mzcB) * xm6B
        mxpB, mzpB, mxcB, mzcB = mxcB, mzcB, (mzpB * (u1B + v1B) * (u1B + v1B)) % n, (mxpB * (u1B - v1B) * (u1B - v1B)) % n
        u2B, v2B = (pxcB - pzcB) * xp6B, (pxcB + pzcB) * xm6B
        pxpB, pzpB, pxcB, pzcB = pxcB, pzcB, (pzpB * (u2B + v2B) * (u2B + v2B)) % n, (pxpB * (u2B - v2B) * (u2B - v2B)) % n
        if (6 * m - 1) in _MOD210_RES:
            bA.append((mxcA, mzcA))
            bB.append((mxcB, mzcB))
            za = (za * mzcA * mzcB) % n
        if (6 * m + 1) in _MOD210_RES:
            bA.append((pxcA, pzcA))
            bB.append((pxcB, pzcB))
            za = (za * pzcA * pzcB) % n
    return bA, bB, za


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
        u, v = (xc - zc) * xpS, (xc + zc) * xmS
        xp, zp, xc, zc = xc, zc, (zp * (u + v) * (u + v)) % n, (xp * (u - v) * (u - v)) % n
    return 0


def _ecm5_mod210_stage2(curves: list[tuple[int, int, int]], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(curves) < 5 or budget.used + 65 >= budget.limit:
        return 0
    c0, c1, c2, c3, c4 = curves[0], curves[1], curves[2], curves[3], curves[4]
    b0, b1, b2, za012 = _build_3curve_mod210_babies(c0, c1, c2, n, budget)
    b3, b4, za34 = _build_2curve_mod210_babies(c3, c4, n, budget)
    if len(b0) < 24 or len(b3) < 24 or budget.used + 16 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(c0[0], c0[1], 210, c0[2], n)
    xc0, zc0 = budget.ecm_mul(c0[0], c0[1], 420, c0[2], n)
    xS1, zS1 = budget.ecm_mul(c1[0], c1[1], 210, c1[2], n)
    xc1, zc1 = budget.ecm_mul(c1[0], c1[1], 420, c1[2], n)
    xS2, zS2 = budget.ecm_mul(c2[0], c2[1], 210, c2[2], n)
    xc2, zc2 = budget.ecm_mul(c2[0], c2[1], 420, c2[2], n)
    xS3, zS3 = budget.ecm_mul(c3[0], c3[1], 210, c3[2], n)
    xc3, zc3 = budget.ecm_mul(c3[0], c3[1], 420, c3[2], n)
    xS4, zS4 = budget.ecm_mul(c4[0], c4[1], 210, c4[2], n)
    xc4, zc4 = budget.ecm_mul(c4[0], c4[1], 420, c4[2], n)
    for zchk, b_all in (
        (za012 * zS0 * zc0 * zS1 * zc1 * zS2 * zc2, b0 + b1 + b2),
        (za34 * zS3 * zc3 * zS4 * zc4, b3 + b4),
    ):
        gb = budget.gcd(zchk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            for _, zb in b_all:
                if budget.used >= budget.limit:
                    break
                g2 = budget.gcd(zb, n)
                if 1 < g2 < n:
                    return g2
    xp0, zp0, xp1, zp1, xp2, zp2, xp3, zp3, xp4, zp4 = xS0, zS0, xS1, zS1, xS2, zS2, xS3, zS3, xS4, zS4
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    xpS3, xmS3 = (xS3 + zS3) % n, (xS3 - zS3) % n
    xpS4, xmS4 = (xS4 + zS4) % n, (xS4 - zS4) % n
    prod, steps = 1, 0
    s0, s1, s2, s3, s4 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4)
    for k in range(2, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        d0 = ((xc0 * b0[0][1] - zc0 * b0[0][0]) * (xc0 * b0[1][1] - zc0 * b0[1][0]) * (xc0 * b0[2][1] - zc0 * b0[2][0]) * (xc0 * b0[3][1] - zc0 * b0[3][0]) * (xc0 * b0[4][1] - zc0 * b0[4][0]) * (xc0 * b0[5][1] - zc0 * b0[5][0]) * (xc0 * b0[6][1] - zc0 * b0[6][0]) * (xc0 * b0[7][1] - zc0 * b0[7][0]) * (xc0 * b0[8][1] - zc0 * b0[8][0]) * (xc0 * b0[9][1] - zc0 * b0[9][0]) * (xc0 * b0[10][1] - zc0 * b0[10][0]) * (xc0 * b0[11][1] - zc0 * b0[11][0]) * (xc0 * b0[12][1] - zc0 * b0[12][0]) * (xc0 * b0[13][1] - zc0 * b0[13][0]) * (xc0 * b0[14][1] - zc0 * b0[14][0]) * (xc0 * b0[15][1] - zc0 * b0[15][0]) * (xc0 * b0[16][1] - zc0 * b0[16][0]) * (xc0 * b0[17][1] - zc0 * b0[17][0]) * (xc0 * b0[18][1] - zc0 * b0[18][0]) * (xc0 * b0[19][1] - zc0 * b0[19][0]) * (xc0 * b0[20][1] - zc0 * b0[20][0]) * (xc0 * b0[21][1] - zc0 * b0[21][0]) * (xc0 * b0[22][1] - zc0 * b0[22][0]) * (xc0 * b0[23][1] - zc0 * b0[23][0])) % n
        d1 = ((xc1 * b1[0][1] - zc1 * b1[0][0]) * (xc1 * b1[1][1] - zc1 * b1[1][0]) * (xc1 * b1[2][1] - zc1 * b1[2][0]) * (xc1 * b1[3][1] - zc1 * b1[3][0]) * (xc1 * b1[4][1] - zc1 * b1[4][0]) * (xc1 * b1[5][1] - zc1 * b1[5][0]) * (xc1 * b1[6][1] - zc1 * b1[6][0]) * (xc1 * b1[7][1] - zc1 * b1[7][0]) * (xc1 * b1[8][1] - zc1 * b1[8][0]) * (xc1 * b1[9][1] - zc1 * b1[9][0]) * (xc1 * b1[10][1] - zc1 * b1[10][0]) * (xc1 * b1[11][1] - zc1 * b1[11][0]) * (xc1 * b1[12][1] - zc1 * b1[12][0]) * (xc1 * b1[13][1] - zc1 * b1[13][0]) * (xc1 * b1[14][1] - zc1 * b1[14][0]) * (xc1 * b1[15][1] - zc1 * b1[15][0]) * (xc1 * b1[16][1] - zc1 * b1[16][0]) * (xc1 * b1[17][1] - zc1 * b1[17][0]) * (xc1 * b1[18][1] - zc1 * b1[18][0]) * (xc1 * b1[19][1] - zc1 * b1[19][0]) * (xc1 * b1[20][1] - zc1 * b1[20][0]) * (xc1 * b1[21][1] - zc1 * b1[21][0]) * (xc1 * b1[22][1] - zc1 * b1[22][0]) * (xc1 * b1[23][1] - zc1 * b1[23][0])) % n
        d2 = ((xc2 * b2[0][1] - zc2 * b2[0][0]) * (xc2 * b2[1][1] - zc2 * b2[1][0]) * (xc2 * b2[2][1] - zc2 * b2[2][0]) * (xc2 * b2[3][1] - zc2 * b2[3][0]) * (xc2 * b2[4][1] - zc2 * b2[4][0]) * (xc2 * b2[5][1] - zc2 * b2[5][0]) * (xc2 * b2[6][1] - zc2 * b2[6][0]) * (xc2 * b2[7][1] - zc2 * b2[7][0]) * (xc2 * b2[8][1] - zc2 * b2[8][0]) * (xc2 * b2[9][1] - zc2 * b2[9][0]) * (xc2 * b2[10][1] - zc2 * b2[10][0]) * (xc2 * b2[11][1] - zc2 * b2[11][0]) * (xc2 * b2[12][1] - zc2 * b2[12][0]) * (xc2 * b2[13][1] - zc2 * b2[13][0]) * (xc2 * b2[14][1] - zc2 * b2[14][0]) * (xc2 * b2[15][1] - zc2 * b2[15][0]) * (xc2 * b2[16][1] - zc2 * b2[16][0]) * (xc2 * b2[17][1] - zc2 * b2[17][0]) * (xc2 * b2[18][1] - zc2 * b2[18][0]) * (xc2 * b2[19][1] - zc2 * b2[19][0]) * (xc2 * b2[20][1] - zc2 * b2[20][0]) * (xc2 * b2[21][1] - zc2 * b2[21][0]) * (xc2 * b2[22][1] - zc2 * b2[22][0]) * (xc2 * b2[23][1] - zc2 * b2[23][0])) % n
        d3 = ((xc3 * b3[0][1] - zc3 * b3[0][0]) * (xc3 * b3[1][1] - zc3 * b3[1][0]) * (xc3 * b3[2][1] - zc3 * b3[2][0]) * (xc3 * b3[3][1] - zc3 * b3[3][0]) * (xc3 * b3[4][1] - zc3 * b3[4][0]) * (xc3 * b3[5][1] - zc3 * b3[5][0]) * (xc3 * b3[6][1] - zc3 * b3[6][0]) * (xc3 * b3[7][1] - zc3 * b3[7][0]) * (xc3 * b3[8][1] - zc3 * b3[8][0]) * (xc3 * b3[9][1] - zc3 * b3[9][0]) * (xc3 * b3[10][1] - zc3 * b3[10][0]) * (xc3 * b3[11][1] - zc3 * b3[11][0]) * (xc3 * b3[12][1] - zc3 * b3[12][0]) * (xc3 * b3[13][1] - zc3 * b3[13][0]) * (xc3 * b3[14][1] - zc3 * b3[14][0]) * (xc3 * b3[15][1] - zc3 * b3[15][0]) * (xc3 * b3[16][1] - zc3 * b3[16][0]) * (xc3 * b3[17][1] - zc3 * b3[17][0]) * (xc3 * b3[18][1] - zc3 * b3[18][0]) * (xc3 * b3[19][1] - zc3 * b3[19][0]) * (xc3 * b3[20][1] - zc3 * b3[20][0]) * (xc3 * b3[21][1] - zc3 * b3[21][0]) * (xc3 * b3[22][1] - zc3 * b3[22][0]) * (xc3 * b3[23][1] - zc3 * b3[23][0])) % n
        d4 = ((xc4 * b4[0][1] - zc4 * b4[0][0]) * (xc4 * b4[1][1] - zc4 * b4[1][0]) * (xc4 * b4[2][1] - zc4 * b4[2][0]) * (xc4 * b4[3][1] - zc4 * b4[3][0]) * (xc4 * b4[4][1] - zc4 * b4[4][0]) * (xc4 * b4[5][1] - zc4 * b4[5][0]) * (xc4 * b4[6][1] - zc4 * b4[6][0]) * (xc4 * b4[7][1] - zc4 * b4[7][0]) * (xc4 * b4[8][1] - zc4 * b4[8][0]) * (xc4 * b4[9][1] - zc4 * b4[9][0]) * (xc4 * b4[10][1] - zc4 * b4[10][0]) * (xc4 * b4[11][1] - zc4 * b4[11][0]) * (xc4 * b4[12][1] - zc4 * b4[12][0]) * (xc4 * b4[13][1] - zc4 * b4[13][0]) * (xc4 * b4[14][1] - zc4 * b4[14][0]) * (xc4 * b4[15][1] - zc4 * b4[15][0]) * (xc4 * b4[16][1] - zc4 * b4[16][0]) * (xc4 * b4[17][1] - zc4 * b4[17][0]) * (xc4 * b4[18][1] - zc4 * b4[18][0]) * (xc4 * b4[19][1] - zc4 * b4[19][0]) * (xc4 * b4[20][1] - zc4 * b4[20][0]) * (xc4 * b4[21][1] - zc4 * b4[21][0]) * (xc4 * b4[22][1] - zc4 * b4[22][0]) * (xc4 * b4[23][1] - zc4 * b4[23][0])) % n
        prod = (prod * d0 * d1 * d2 * d3 * d4 * zc0 * zc1 * zc2 * zc3 * zc4) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in (
                    (s0, b0, xpS0, xmS0), (s1, b1, xpS1, xmS1), (s2, b2, xpS2, xmS2),
                    (s3, b3, xpS3, xmS3), (s4, b4, xpS4, xmS4),
                ):
                    f = _ecm_s2_split(sx[0], sx[1], sx[2], sx[3], bx, xpSx, xmSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        u0, v0 = (xc0 - zc0) * xpS0, (xc0 + zc0) * xmS0
        xp0, zp0, xc0, zc0 = xc0, zc0, (zp0 * (u0 + v0) * (u0 + v0)) % n, (xp0 * (u0 - v0) * (u0 - v0)) % n
        u1, v1 = (xc1 - zc1) * xpS1, (xc1 + zc1) * xmS1
        xp1, zp1, xc1, zc1 = xc1, zc1, (zp1 * (u1 + v1) * (u1 + v1)) % n, (xp1 * (u1 - v1) * (u1 - v1)) % n
        u2, v2 = (xc2 - zc2) * xpS2, (xc2 + zc2) * xmS2
        xp2, zp2, xc2, zc2 = xc2, zc2, (zp2 * (u2 + v2) * (u2 + v2)) % n, (xp2 * (u2 - v2) * (u2 - v2)) % n
        u3, v3 = (xc3 - zc3) * xpS3, (xc3 + zc3) * xmS3
        xp3, zp3, xc3, zc3 = xc3, zc3, (zp3 * (u3 + v3) * (u3 + v3)) % n, (xp3 * (u3 - v3) * (u3 - v3)) % n
        u4, v4 = (xc4 - zc4) * xpS4, (xc4 + zc4) * xmS4
        xp4, zp4, xc4, zc4 = xc4, zc4, (zp4 * (u4 + v4) * (u4 + v4)) % n, (xp4 * (u4 - v4) * (u4 - v4)) % n
        if steps == 0:
            s0, s1, s2, s3, s4 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4)
    return 0


def _split_lucas_series(vp: int, vc: int, babies: list[int], vS: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in babies:
            if budget.used >= budget.limit:
                break
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * vS - vp) % n
    return 0


def _lucas5_mod210_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(v_list) < 5 or budget.used + 45 >= budget.limit:
        return 0
    v0, v1, v2, v3, v4 = v_list[0], v_list[1], v_list[2], v_list[3], v_list[4]
    b0, b1, b2, b3, b4 = [v0], [v1], [v2], [v3], [v4]
    budget.step()
    v2_0, v2_1, v2_2, v2_3, v2_4 = (v0 * v0 - 2) % n, (v1 * v1 - 2) % n, (v2 * v2 - 2) % n, (v3 * v3 - 2) % n, (v4 * v4 - 2) % n
    v3_0, v3_1, v3_2, v3_3, v3_4 = (v2_0 * v0 - v0) % n, (v2_1 * v1 - v1) % n, (v2_2 * v2 - v2) % n, (v2_3 * v3 - v3) % n, (v2_4 * v4 - v4) % n
    budget.step()
    v5_0, v5_1, v5_2, v5_3, v5_4 = (v3_0 * v2_0 - v0) % n, (v3_1 * v2_1 - v1) % n, (v3_2 * v2_2 - v2) % n, (v3_3 * v2_3 - v3) % n, (v3_4 * v2_4 - v4) % n
    v6_0, v6_1, v6_2, v6_3, v6_4 = (v3_0 * v3_0 - 2) % n, (v3_1 * v3_1 - 2) % n, (v3_2 * v3_2 - 2) % n, (v3_3 * v3_3 - 2) % n, (v3_4 * v3_4 - 2) % n
    v7_0, v7_1, v7_2, v7_3, v7_4 = (v6_0 * v0 - v5_0) % n, (v6_1 * v1 - v5_1) % n, (v6_2 * v2 - v5_2) % n, (v6_3 * v3 - v5_3) % n, (v6_4 * v4 - v5_4) % n
    mp0, mc0, pp0, pc0 = v0, v5_0, v0, v7_0
    mp1, mc1, pp1, pc1 = v1, v5_1, v1, v7_1
    mp2, mc2, pp2, pc2 = v2, v5_2, v2, v7_2
    mp3, mc3, pp3, pc3 = v3, v5_3, v3, v7_3
    mp4, mc4, pp4, pc4 = v4, v5_4, v4, v7_4
    for m in range(2, 18):
        if budget.used >= budget.limit:
            break
        budget.step()
        mp0, mc0 = mc0, (mc0 * v6_0 - mp0) % n
        pp0, pc0 = pc0, (pc0 * v6_0 - pp0) % n
        mp1, mc1 = mc1, (mc1 * v6_1 - mp1) % n
        pp1, pc1 = pc1, (pc1 * v6_1 - pp1) % n
        mp2, mc2 = mc2, (mc2 * v6_2 - mp2) % n
        pp2, pc2 = pc2, (pc2 * v6_2 - pp2) % n
        mp3, mc3 = mc3, (mc3 * v6_3 - mp3) % n
        pp3, pc3 = pc3, (pc3 * v6_3 - pp3) % n
        mp4, mc4 = mc4, (mc4 * v6_4 - mp4) % n
        pp4, pc4 = pc4, (pc4 * v6_4 - pp4) % n
        if (6 * m - 1) in _MOD210_RES:
            b0.append(mc0)
            b1.append(mc1)
            b2.append(mc2)
            b3.append(mc3)
            b4.append(mc4)
        if (6 * m + 1) in _MOD210_RES:
            b0.append(pc0)
            b1.append(pc1)
            b2.append(pc2)
            b3.append(pc3)
            b4.append(pc4)
    if len(b0) < 24 or budget.used + 12 >= budget.limit:
        return 0
    vS0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, 420, n)
    vS1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, 420, n)
    vS2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, 420, n)
    vS3, vc3 = budget.lucas_v(v3, 210, n), budget.lucas_v(v3, 420, n)
    vS4, vc4 = budget.lucas_v(v4, 210, n), budget.lucas_v(v4, 420, n)
    vp0, vp1, vp2, vp3, vp4 = vS0, vS1, vS2, vS3, vS4
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d0 = ((vc0 - b0[0]) * (vc0 - b0[1]) * (vc0 - b0[2]) * (vc0 - b0[3]) * (vc0 - b0[4]) * (vc0 - b0[5]) * (vc0 - b0[6]) * (vc0 - b0[7]) * (vc0 - b0[8]) * (vc0 - b0[9]) * (vc0 - b0[10]) * (vc0 - b0[11]) * (vc0 - b0[12]) * (vc0 - b0[13]) * (vc0 - b0[14]) * (vc0 - b0[15]) * (vc0 - b0[16]) * (vc0 - b0[17]) * (vc0 - b0[18]) * (vc0 - b0[19]) * (vc0 - b0[20]) * (vc0 - b0[21]) * (vc0 - b0[22]) * (vc0 - b0[23])) % n
        d1 = ((vc1 - b1[0]) * (vc1 - b1[1]) * (vc1 - b1[2]) * (vc1 - b1[3]) * (vc1 - b1[4]) * (vc1 - b1[5]) * (vc1 - b1[6]) * (vc1 - b1[7]) * (vc1 - b1[8]) * (vc1 - b1[9]) * (vc1 - b1[10]) * (vc1 - b1[11]) * (vc1 - b1[12]) * (vc1 - b1[13]) * (vc1 - b1[14]) * (vc1 - b1[15]) * (vc1 - b1[16]) * (vc1 - b1[17]) * (vc1 - b1[18]) * (vc1 - b1[19]) * (vc1 - b1[20]) * (vc1 - b1[21]) * (vc1 - b1[22]) * (vc1 - b1[23])) % n
        d2 = ((vc2 - b2[0]) * (vc2 - b2[1]) * (vc2 - b2[2]) * (vc2 - b2[3]) * (vc2 - b2[4]) * (vc2 - b2[5]) * (vc2 - b2[6]) * (vc2 - b2[7]) * (vc2 - b2[8]) * (vc2 - b2[9]) * (vc2 - b2[10]) * (vc2 - b2[11]) * (vc2 - b2[12]) * (vc2 - b2[13]) * (vc2 - b2[14]) * (vc2 - b2[15]) * (vc2 - b2[16]) * (vc2 - b2[17]) * (vc2 - b2[18]) * (vc2 - b2[19]) * (vc2 - b2[20]) * (vc2 - b2[21]) * (vc2 - b2[22]) * (vc2 - b2[23])) % n
        d3 = ((vc3 - b3[0]) * (vc3 - b3[1]) * (vc3 - b3[2]) * (vc3 - b3[3]) * (vc3 - b3[4]) * (vc3 - b3[5]) * (vc3 - b3[6]) * (vc3 - b3[7]) * (vc3 - b3[8]) * (vc3 - b3[9]) * (vc3 - b3[10]) * (vc3 - b3[11]) * (vc3 - b3[12]) * (vc3 - b3[13]) * (vc3 - b3[14]) * (vc3 - b3[15]) * (vc3 - b3[16]) * (vc3 - b3[17]) * (vc3 - b3[18]) * (vc3 - b3[19]) * (vc3 - b3[20]) * (vc3 - b3[21]) * (vc3 - b3[22]) * (vc3 - b3[23])) % n
        d4 = ((vc4 - b4[0]) * (vc4 - b4[1]) * (vc4 - b4[2]) * (vc4 - b4[3]) * (vc4 - b4[4]) * (vc4 - b4[5]) * (vc4 - b4[6]) * (vc4 - b4[7]) * (vc4 - b4[8]) * (vc4 - b4[9]) * (vc4 - b4[10]) * (vc4 - b4[11]) * (vc4 - b4[12]) * (vc4 - b4[13]) * (vc4 - b4[14]) * (vc4 - b4[15]) * (vc4 - b4[16]) * (vc4 - b4[17]) * (vc4 - b4[18]) * (vc4 - b4[19]) * (vc4 - b4[20]) * (vc4 - b4[21]) * (vc4 - b4[22]) * (vc4 - b4[23])) % n
        prod = (prod * d0 * d1 * d2 * d3 * d4) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for spx, scx, bx, vSx in (
                    (sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2),
                    (sp3, sc3, b3, vS3), (sp4, sc4, b4, vS4),
                ):
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        vp3, vc3 = vc3, (vc3 * vS3 - vp3) % n
        vp4, vc4 = vc4, (vc4 * vS4 - vp4) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    return 0


def _run_lucas5_phase(
    kw1: int, kw2: int, kw3_full: int, kw4: int,
    seeds: tuple[int, ...], lucas_k_max: int, n: int, budget: ProbeBudget,
) -> tuple[int, str]:
    k_b1 = kw1 * kw2 * kw3_full * kw4 * (19 * 23 * 29 * 31)
    k_cost = (k_b1.bit_length() + 15) // 16
    v_list: list[int] = []
    if budget.used + k_cost * 5 + 14 > budget.limit:
        return 0, ""
    for ps in seeds:
        v = budget.lucas_v(ps % n, k_b1, n)
        g = budget.gcd((v - 2) % n, n)
        if 1 < g < n:
            return g, "lucas5_b1"
        if g == n:
            f = _split_s1_stream(ps, False, (kw1, kw2, kw3_full, kw4), n, budget)
            if 1 < f < n:
                return f, "lucas5_b1"
        elif g == 1:
            v_list.append(v)
    b = budget.powmod(2, k_b1, n)
    g = budget.gcd((b - 1) % n, n)
    if 1 < g < n:
        return g, "pollard_p_minus_1"
    if g == n:
        f = _split_s1_stream(2, True, (kw1, kw2, kw3_full, kw4), n, budget)
        if 1 < f < n:
            return f, "pollard_p_minus_1"
    elif g == 1 and b > 1 and budget.gcd(b, n) == 1:
        v_list.append((b + pow(b, -1, n)) % n)
    if len(v_list) == 5:
        hit = _lucas5_mod210_stage2(v_list, n, lucas_k_max, budget)
        if 1 < hit < n:
            return hit, "parallel5_lucas_pm1_pp1"
    return 0, ""


def _run_ecm_batch_s1(
    sigmas: tuple[int, ...], use_t16: bool,
    kw1: int, kw2: int, kw3_ecm: int, p_w3_ecm: tuple[int, ...],
    n: int, budget: ProbeBudget,
) -> tuple[int, str, list[tuple[int, int, int]]]:
    hit, pool = _init_curve_pool(sigmas, use_t16, kw1, n, budget)
    if hit:
        return hit, "ecm_wave1", pool
    hit, pool = _advance_ecm_wave(pool, kw2, _P_W2, n, budget)
    if hit:
        return hit, "ecm_wave2", pool
    if kw3_ecm > 1:
        hit, pool = _advance_ecm_wave(pool, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return hit, "ecm_wave3", pool
    return 0, "", pool


def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
    hints = ml_hints or {}
    gmap = hints.get("genome") if isinstance(hints.get("genome"), dict) else {}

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

    n_bits = n.bit_length()
    chunks = _SMALL_CHUNKS if n_bits <= 48 else (_SMALL_CHUNKS[0],)
    for ch in chunks:
        if budget.used >= budget.limit:
            break
        g = budget.gcd(n, ch)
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

    if n_bits <= 36:
        for p_cand in hints.get("p_beam_candidates", [])[:6]:
            if budget.used >= budget.limit:
                break
            if isinstance(p_cand, int) and 1 < p_cand < n:
                res = _solve(budget.gcd(p_cand, n), "ml_bit_beam")
                if res:
                    return res

    if e <= 7:
        for k in hints.get("cand_laps", [0])[:2]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"

    phase_order = str(gmap.get("phase_order") or "vanguard_first")
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 30))))
    lucas_k_max = max(80, min(320, int(gmap.get("lucas_k_max", 215))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 8))))
    ecm_k_van = max(40, min(180, int(gmap.get("ecm_k_vanguard", 124))))
    ecm_k_bat = max(40, min(180, int(gmap.get("ecm_k_batch", 130))))
    max_extra = max(1, min(3, int(gmap.get("ecm_max_extra_batches", 2))))
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, 3)
    b_sigs = _clean_sigmas(gmap.get("batch_b_sigmas"), _DEF_BATCH_B, 5)
    c_sigs = _clean_sigmas(gmap.get("batch_c_sigmas"), _DEF_BATCH_C, 5)
    d_sigs = _clean_sigmas(gmap.get("batch_d_sigmas"), _DEF_BATCH_D, 5)

    kw1 = _build_exp(_W1_CHUNKS, budget)
    kw2 = _build_exp(_W2_CHUNKS, budget)
    kw3_ecm = _build_exp(_W3_CHUNKS[:ecm_w3_n], budget)
    p_w3_ecm = _P_W3[:ecm_w3_n * 4]
    kw3_tail = _build_exp(_W3_CHUNKS[ecm_w3_n:], budget) if ecm_w3_n < len(_W3_CHUNKS) else 1
    kw3_full = kw3_ecm * kw3_tail
    kw4 = _build_exp(_W4_EXT_CHUNKS[:lucas_b1_n], budget)

    raw_seeds = hints.get("lucas_seeds") or (3, 4, 5, 6)
    seeds = tuple(raw_seeds)[:4] if len(raw_seeds) >= 4 else (3, 4, 5, 6)

    vanguard: list[tuple[int, int, int]] = []
    if phase_order == "lucas_first":
        hit, tag = _run_lucas5_phase(kw1, kw2, kw3_full, kw4, seeds, lucas_k_max, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        hit, tag, vanguard = _run_ecm_batch_s1(v_sigs, True, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
    else:
        hit, tag, vanguard = _run_ecm_batch_s1(v_sigs, True, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        hit, tag = _run_lucas5_phase(kw1, kw2, kw3_full, kw4, seeds, lucas_k_max, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    if len(vanguard) >= 5 and budget.limit - budget.used >= 85:
        k_ecm = min(ecm_k_van, ((budget.limit - budget.used - 64) * 16) // 17)
        if k_ecm >= 12:
            res = _solve(_ecm5_mod210_stage2(vanguard, n, k_ecm, budget), "ecm5_mod210_stage2")
            if res:
                return res

    s1_est = 5 * (23 + ((kw3_ecm.bit_length() + 11) // 12)) + 85
    extra_pools = (b_sigs, c_sigs, d_sigs)[:max_extra]
    for b_idx, batch_sigmas in enumerate(extra_pools):
        if budget.limit - budget.used < s1_est:
            break
        hit, tag, pool = _run_ecm_batch_s1(batch_sigmas, False, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        rem = budget.limit - budget.used
        if len(pool) >= 5 and rem >= 85:
            cap_k = ecm_k_bat + 12 if b_idx == len(extra_pools) - 1 else ecm_k_bat
            k_ecm = min(cap_k, ((rem - 64) * 16) // 17)
            if k_ecm >= 12:
                res = _solve(_ecm5_mod210_stage2(pool, n, k_ecm, budget), "ecm5_mod210_stage2")
                if res:
                    return res

    return None, None, "budget_exhausted"