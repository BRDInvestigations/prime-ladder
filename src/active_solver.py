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
_W3B_CHUNKS = (
    317 * 331 * 337 * 347, 349 * 353 * 359 * 367, 373 * 379 * 383 * 389,
    397 * 401 * 409 * 419, 421 * 431 * 433 * 439, 443 * 449 * 457 * 461,
)
_W4_REST_CHUNKS = (
    463 * 467 * 479 * 487, 491 * 499 * 503 * 509, 521 * 523 * 541 * 547, 557 * 563 * 569 * 571,
    577 * 587 * 593 * 599, 601 * 607 * 613 * 617, 619 * 631 * 641 * 643, 647 * 653 * 659 * 661,
    673 * 677 * 683 * 691, 701 * 709 * 719 * 727, 733 * 739 * 743 * 751, 757 * 761 * 769 * 773,
    787 * 797 * 809 * 811, 821 * 823 * 827 * 829, 839 * 853 * 857 * 859, 863 * 877 * 881 * 883,
    887 * 907 * 911 * 919, 929 * 937 * 941 * 947, 953 * 967 * 971 * 977, 983 * 991 * 997,
    1009 * 1013 * 1019 * 1021, 1031 * 1033 * 1039 * 1049, 1051 * 1061 * 1063 * 1069,
    1087 * 1091 * 1093 * 1097, 1103 * 1109 * 1117 * 1123, 1129 * 1151 * 1153 * 1163,
    1171 * 1181 * 1187 * 1193, 1201 * 1213 * 1217 * 1223,
)
_P_W1 = (1024, 729, 625, 343, 121, 169, 289, 361, 23, 29, 31, 37, 41, 43, 47)
_P_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_P_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_P_W3B = (317, 331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419, 421, 431, 433, 439, 443, 449, 457, 461)
_MOD210_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_T16_CURVES = ((83521, 57600, 18, 1), (62742241, 38937600, 32, 9))
_SUYAMA_POOL_A = (6, 23, 11, 17, 29, 37, 7, 13, 19, 31)
_SUYAMA_POOL_B = (41, 43, 47, 53)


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


def _build_2curve_mod210_babies(cA: tuple[int, int, int], cB: tuple[int, int, int], n: int, budget: ProbeBudget) -> tuple[list[tuple[int, int]], int, list[tuple[int, int]], int]:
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
    bA: list[tuple[int, int]] = [(xA, zA)]
    bB: list[tuple[int, int]] = [(xB, zB)]
    zaA, zaB = (zA * z6A) % n, (zB * z6B) % n
    mxpA, mzpA, mxcA, mzcA = xA, zA, x5A, z5A
    pxpA, pzpA, pxcA, pzcA = xA, zA, x7A, z7A
    mxpB, mzpB, mxcB, mzcB = xB, zB, x5B, z5B
    pxpB, pzpB, pxcB, pzcB = xB, zB, x7B, z7B
    for m in range(2, 18):
        if budget.used >= budget.limit:
            break
        budget.step()
        u1A, v1A = (mxcA - mzcA) * xp6A, (mxcA + mzcA) * xm6A
        mxnA, mznA = (mzpA * (u1A + v1A) * (u1A + v1A)) % n, (mxpA * (u1A - v1A) * (u1A - v1A)) % n
        u2A, v2A = (pxcA - pzcA) * xp6A, (pxcA + pzcA) * xm6A
        pxnA, pznA = (pzpA * (u2A + v2A) * (u2A + v2A)) % n, (pxpA * (u2A - v2A) * (u2A - v2A)) % n
        u1B, v1B = (mxcB - mzcB) * xp6B, (mxcB + mzcB) * xm6B
        mxnB, mznB = (mzpB * (u1B + v1B) * (u1B + v1B)) % n, (mxpB * (u1B - v1B) * (u1B - v1B)) % n
        u2B, v2B = (pxcB - pzcB) * xp6B, (pxcB + pzcB) * xm6B
        pxnB, pznB = (pzpB * (u2B + v2B) * (u2B + v2B)) % n, (pxpB * (u2B - v2B) * (u2B - v2B)) % n
        mxpA, mzpA, mxcA, mzcA = mxcA, mzcA, mxnA, mznA
        pxpA, pzpA, pxcA, pzcA = pxcA, pzcA, pxnA, pznA
        mxpB, mzpB, mxcB, mzcB = mxcB, mzcB, mxnB, mznB
        pxpB, pzpB, pxcB, pzcB = pxcB, pzcB, pxnB, pznB
        if (6 * m - 1) in _MOD210_RES:
            bA.append((mxcA, mzcA))
            bB.append((mxcB, mzcB))
            zaA = (zaA * mzcA) % n
            zaB = (zaB * mzcB) % n
        if (6 * m + 1) in _MOD210_RES:
            bA.append((pxcA, pzcA))
            bB.append((pxcB, pzcB))
            zaA = (zaA * pzcA) % n
            zaB = (zaB * pzcB) % n
    return bA, zaA, bB, zaB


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


def _ecm4_mod210_stage2(c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int], c3: tuple[int, int, int], n: int, k_max: int, budget: ProbeBudget) -> int:
    if budget.used + 65 >= budget.limit:
        return 0
    b0, za0, b1, za1 = _build_2curve_mod210_babies(c0, c1, n, budget)
    b2, za2, b3, za3 = _build_2curve_mod210_babies(c2, c3, n, budget)
    if len(b0) < 24 or len(b2) < 24 or budget.used + 16 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(c0[0], c0[1], 210, c0[2], n)
    xc0, zc0 = budget.ecm_mul(c0[0], c0[1], 420, c0[2], n)
    xS1, zS1 = budget.ecm_mul(c1[0], c1[1], 210, c1[2], n)
    xc1, zc1 = budget.ecm_mul(c1[0], c1[1], 420, c1[2], n)
    xS2, zS2 = budget.ecm_mul(c2[0], c2[1], 210, c2[2], n)
    xc2, zc2 = budget.ecm_mul(c2[0], c2[1], 420, c2[2], n)
    xS3, zS3 = budget.ecm_mul(c3[0], c3[1], 210, c3[2], n)
    xc3, zc3 = budget.ecm_mul(c3[0], c3[1], 420, c3[2], n)
    for zchk, bx in ((za0 * zS0 * zc0, b0), (za1 * zS1 * zc1, b1), (za2 * zS2 * zc2, b2), (za3 * zS3 * zc3, b3)):
        gb = budget.gcd(zchk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            for _, zb in bx:
                if budget.used >= budget.limit:
                    break
                g2 = budget.gcd(zb, n)
                if 1 < g2 < n:
                    return g2
    xp0, zp0, xp1, zp1, xp2, zp2, xp3, zp3 = xS0, zS0, xS1, zS1, xS2, zS2, xS3, zS3
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    xpS3, xmS3 = (xS3 + zS3) % n, (xS3 - zS3) % n
    prod, steps = 1, 0
    s0, s1, s2, s3 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3)
    for k in range(2, k_max + 1):
        if budget.used + 5 >= budget.limit:
            break
        budget.step()
        d0 = ((xc0 * b0[0][1] - zc0 * b0[0][0]) * (xc0 * b0[1][1] - zc0 * b0[1][0]) * (xc0 * b0[2][1] - zc0 * b0[2][0]) * (xc0 * b0[3][1] - zc0 * b0[3][0]) * (xc0 * b0[4][1] - zc0 * b0[4][0]) * (xc0 * b0[5][1] - zc0 * b0[5][0]) * (xc0 * b0[6][1] - zc0 * b0[6][0]) * (xc0 * b0[7][1] - zc0 * b0[7][0]) * (xc0 * b0[8][1] - zc0 * b0[8][0]) * (xc0 * b0[9][1] - zc0 * b0[9][0]) * (xc0 * b0[10][1] - zc0 * b0[10][0]) * (xc0 * b0[11][1] - zc0 * b0[11][0]) * (xc0 * b0[12][1] - zc0 * b0[12][0]) * (xc0 * b0[13][1] - zc0 * b0[13][0]) * (xc0 * b0[14][1] - zc0 * b0[14][0]) * (xc0 * b0[15][1] - zc0 * b0[15][0]) * (xc0 * b0[16][1] - zc0 * b0[16][0]) * (xc0 * b0[17][1] - zc0 * b0[17][0]) * (xc0 * b0[18][1] - zc0 * b0[18][0]) * (xc0 * b0[19][1] - zc0 * b0[19][0]) * (xc0 * b0[20][1] - zc0 * b0[20][0]) * (xc0 * b0[21][1] - zc0 * b0[21][0]) * (xc0 * b0[22][1] - zc0 * b0[22][0]) * (xc0 * b0[23][1] - zc0 * b0[23][0])) % n
        d1 = ((xc1 * b1[0][1] - zc1 * b1[0][0]) * (xc1 * b1[1][1] - zc1 * b1[1][0]) * (xc1 * b1[2][1] - zc1 * b1[2][0]) * (xc1 * b1[3][1] - zc1 * b1[3][0]) * (xc1 * b1[4][1] - zc1 * b1[4][0]) * (xc1 * b1[5][1] - zc1 * b1[5][0]) * (xc1 * b1[6][1] - zc1 * b1[6][0]) * (xc1 * b1[7][1] - zc1 * b1[7][0]) * (xc1 * b1[8][1] - zc1 * b1[8][0]) * (xc1 * b1[9][1] - zc1 * b1[9][0]) * (xc1 * b1[10][1] - zc1 * b1[10][0]) * (xc1 * b1[11][1] - zc1 * b1[11][0]) * (xc1 * b1[12][1] - zc1 * b1[12][0]) * (xc1 * b1[13][1] - zc1 * b1[13][0]) * (xc1 * b1[14][1] - zc1 * b1[14][0]) * (xc1 * b1[15][1] - zc1 * b1[15][0]) * (xc1 * b1[16][1] - zc1 * b1[16][0]) * (xc1 * b1[17][1] - zc1 * b1[17][0]) * (xc1 * b1[18][1] - zc1 * b1[18][0]) * (xc1 * b1[19][1] - zc1 * b1[19][0]) * (xc1 * b1[20][1] - zc1 * b1[20][0]) * (xc1 * b1[21][1] - zc1 * b1[21][0]) * (xc1 * b1[22][1] - zc1 * b1[22][0]) * (xc1 * b1[23][1] - zc1 * b1[23][0])) % n
        d2 = ((xc2 * b2[0][1] - zc2 * b2[0][0]) * (xc2 * b2[1][1] - zc2 * b2[1][0]) * (xc2 * b2[2][1] - zc2 * b2[2][0]) * (xc2 * b2[3][1] - zc2 * b2[3][0]) * (xc2 * b2[4][1] - zc2 * b2[4][0]) * (xc2 * b2[5][1] - zc2 * b2[5][0]) * (xc2 * b2[6][1] - zc2 * b2[6][0]) * (xc2 * b2[7][1] - zc2 * b2[7][0]) * (xc2 * b2[8][1] - zc2 * b2[8][0]) * (xc2 * b2[9][1] - zc2 * b2[9][0]) * (xc2 * b2[10][1] - zc2 * b2[10][0]) * (xc2 * b2[11][1] - zc2 * b2[11][0]) * (xc2 * b2[12][1] - zc2 * b2[12][0]) * (xc2 * b2[13][1] - zc2 * b2[13][0]) * (xc2 * b2[14][1] - zc2 * b2[14][0]) * (xc2 * b2[15][1] - zc2 * b2[15][0]) * (xc2 * b2[16][1] - zc2 * b2[16][0]) * (xc2 * b2[17][1] - zc2 * b2[17][0]) * (xc2 * b2[18][1] - zc2 * b2[18][0]) * (xc2 * b2[19][1] - zc2 * b2[19][0]) * (xc2 * b2[20][1] - zc2 * b2[20][0]) * (xc2 * b2[21][1] - zc2 * b2[21][0]) * (xc2 * b2[22][1] - zc2 * b2[22][0]) * (xc2 * b2[23][1] - zc2 * b2[23][0])) % n
        d3 = ((xc3 * b3[0][1] - zc3 * b3[0][0]) * (xc3 * b3[1][1] - zc3 * b3[1][0]) * (xc3 * b3[2][1] - zc3 * b3[2][0]) * (xc3 * b3[3][1] - zc3 * b3[3][0]) * (xc3 * b3[4][1] - zc3 * b3[4][0]) * (xc3 * b3[5][1] - zc3 * b3[5][0]) * (xc3 * b3[6][1] - zc3 * b3[6][0]) * (xc3 * b3[7][1] - zc3 * b3[7][0]) * (xc3 * b3[8][1] - zc3 * b3[8][0]) * (xc3 * b3[9][1] - zc3 * b3[9][0]) * (xc3 * b3[10][1] - zc3 * b3[10][0]) * (xc3 * b3[11][1] - zc3 * b3[11][0]) * (xc3 * b3[12][1] - zc3 * b3[12][0]) * (xc3 * b3[13][1] - zc3 * b3[13][0]) * (xc3 * b3[14][1] - zc3 * b3[14][0]) * (xc3 * b3[15][1] - zc3 * b3[15][0]) * (xc3 * b3[16][1] - zc3 * b3[16][0]) * (xc3 * b3[17][1] - zc3 * b3[17][0]) * (xc3 * b3[18][1] - zc3 * b3[18][0]) * (xc3 * b3[19][1] - zc3 * b3[19][0]) * (xc3 * b3[20][1] - zc3 * b3[20][0]) * (xc3 * b3[21][1] - zc3 * b3[21][0]) * (xc3 * b3[22][1] - zc3 * b3[22][0]) * (xc3 * b3[23][1] - zc3 * b3[23][0])) % n
        prod = (prod * d0 * d1 * d2 * d3 * zc0 * zc1 * zc2 * zc3) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in ((s0, b0, xpS0, xmS0), (s1, b1, xpS1, xmS1), (s2, b2, xpS2, xmS2), (s3, b3, xpS3, xmS3)):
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
        if steps == 0:
            s0, s1, s2, s3 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3)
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


def _lucas4_mod210_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(v_list) < 4 or budget.used + 45 >= budget.limit:
        return 0
    v0, v1, v2, v3 = v_list[0], v_list[1], v_list[2], v_list[3]
    b0, b1, b2, b3 = [v0], [v1], [v2], [v3]
    budget.step()
    v2_0, v2_1, v2_2, v2_3 = (v0 * v0 - 2) % n, (v1 * v1 - 2) % n, (v2 * v2 - 2) % n, (v3 * v3 - 2) % n
    v3_0, v3_1, v3_2, v3_3 = (v2_0 * v0 - v0) % n, (v2_1 * v1 - v1) % n, (v2_2 * v2 - v2) % n, (v2_3 * v3 - v3) % n
    budget.step()
    v5_0, v5_1, v5_2, v5_3 = (v3_0 * v2_0 - v0) % n, (v3_1 * v2_1 - v1) % n, (v3_2 * v2_2 - v2) % n, (v3_3 * v3_3 - v3) % n
    v6_0, v6_1, v6_2, v6_3 = (v3_0 * v3_0 - 2) % n, (v3_1 * v3_1 - 2) % n, (v3_2 * v3_2 - 2) % n, (v3_3 * v3_3 - 2) % n
    v7_0, v7_1, v7_2, v7_3 = (v6_0 * v0 - v5_0) % n, (v6_1 * v1 - v5_1) % n, (v6_2 * v2 - v5_2) % n, (v6_3 * v3 - v5_3) % n
    mp0, mc0, pp0, pc0 = v0, v5_0, v0, v7_0
    mp1, mc1, pp1, pc1 = v1, v5_1, v1, v7_1
    mp2, mc2, pp2, pc2 = v2, v5_2, v2, v7_2
    mp3, mc3, pp3, pc3 = v3, v5_3, v3, v7_3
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
        if (6 * m - 1) in _MOD210_RES:
            b0.append(mc0)
            b1.append(mc1)
            b2.append(mc2)
            b3.append(mc3)
        if (6 * m + 1) in _MOD210_RES:
            b0.append(pc0)
            b1.append(pc1)
            b2.append(pc2)
            b3.append(pc3)
    if len(b0) < 24 or budget.used + 10 >= budget.limit:
        return 0
    vS0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, 420, n)
    vS1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, 420, n)
    vS2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, 420, n)
    vS3, vc3 = budget.lucas_v(v3, 210, n), budget.lucas_v(v3, 420, n)
    vp0, vp1, vp2, vp3 = vS0, vS1, vS2, vS3
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d0 = ((vc0 - b0[0]) * (vc0 - b0[1]) * (vc0 - b0[2]) * (vc0 - b0[3]) * (vc0 - b0[4]) * (vc0 - b0[5]) * (vc0 - b0[6]) * (vc0 - b0[7]) * (vc0 - b0[8]) * (vc0 - b0[9]) * (vc0 - b0[10]) * (vc0 - b0[11]) * (vc0 - b0[12]) * (vc0 - b0[13]) * (vc0 - b0[14]) * (vc0 - b0[15]) * (vc0 - b0[16]) * (vc0 - b0[17]) * (vc0 - b0[18]) * (vc0 - b0[19]) * (vc0 - b0[20]) * (vc0 - b0[21]) * (vc0 - b0[22]) * (vc0 - b0[23])) % n
        d1 = ((vc1 - b1[0]) * (vc1 - b1[1]) * (vc1 - b1[2]) * (vc1 - b1[3]) * (vc1 - b1[4]) * (vc1 - b1[5]) * (vc1 - b1[6]) * (vc1 - b1[7]) * (vc1 - b1[8]) * (vc1 - b1[9]) * (vc1 - b1[10]) * (vc1 - b1[11]) * (vc1 - b1[12]) * (vc1 - b1[13]) * (vc1 - b1[14]) * (vc1 - b1[15]) * (vc1 - b1[16]) * (vc1 - b1[17]) * (vc1 - b1[18]) * (vc1 - b1[19]) * (vc1 - b1[20]) * (vc1 - b1[21]) * (vc1 - b1[22]) * (vc1 - b1[23])) % n
        d2 = ((vc2 - b2[0]) * (vc2 - b2[1]) * (vc2 - b2[2]) * (vc2 - b2[3]) * (vc2 - b2[4]) * (vc2 - b2[5]) * (vc2 - b2[6]) * (vc2 - b2[7]) * (vc2 - b2[8]) * (vc2 - b2[9]) * (vc2 - b2[10]) * (vc2 - b2[11]) * (vc2 - b2[12]) * (vc2 - b2[13]) * (vc2 - b2[14]) * (vc2 - b2[15]) * (vc2 - b2[16]) * (vc2 - b2[17]) * (vc2 - b2[18]) * (vc2 - b2[19]) * (vc2 - b2[20]) * (vc2 - b2[21]) * (vc2 - b2[22]) * (vc2 - b2[23])) % n
        d3 = ((vc3 - b3[0]) * (vc3 - b3[1]) * (vc3 - b3[2]) * (vc3 - b3[3]) * (vc3 - b3[4]) * (vc3 - b3[5]) * (vc3 - b3[6]) * (vc3 - b3[7]) * (vc3 - b3[8]) * (vc3 - b3[9]) * (vc3 - b3[10]) * (vc3 - b3[11]) * (vc3 - b3[12]) * (vc3 - b3[13]) * (vc3 - b3[14]) * (vc3 - b3[15]) * (vc3 - b3[16]) * (vc3 - b3[17]) * (vc3 - b3[18]) * (vc3 - b3[19]) * (vc3 - b3[20]) * (vc3 - b3[21]) * (vc3 - b3[22]) * (vc3 - b3[23])) % n
        prod = (prod * d0 * d1 * d2 * d3) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for spx, scx, bx, vSx in ((sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2), (sp3, sc3, b3, vS3)):
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        vp3, vc3 = vc3, (vc3 * vS3 - vp3) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3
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

    kw1 = _build_exp(_W1_CHUNKS, budget)
    hit, pool_a = _init_curve_pool(_SUYAMA_POOL_A, True, kw1, n, budget)
    if hit:
        return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
    kw2 = _build_exp(_W2_CHUNKS, budget)
    hit, pool_a = _advance_ecm_wave(pool_a, kw2, _P_W2, n, budget)
    if hit:
        return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
    kw3 = _build_exp(_W3_CHUNKS, budget)
    hit, pool_a = _advance_ecm_wave(pool_a, kw3, _P_W3, n, budget)
    if hit:
        return _solve(hit, "ecm_wave3") or (None, None, "budget_exhausted")
    kw3b = _build_exp(_W3B_CHUNKS, budget)
    hit, pool_a = _advance_ecm_wave(pool_a, kw3b, _P_W3B, n, budget)
    if hit:
        return _solve(hit, "ecm_wave3_b461") or (None, None, "budget_exhausted")

    k_461 = kw1 * kw2 * kw3 * kw3b * (19 * 23 * 29 * 31)
    k461_cost = (k_461.bit_length() + 15) // 16
    raw_seeds = hints.get("lucas_seeds") or (3, 4, 6)
    seeds = tuple(raw_seeds)[:3] if len(raw_seeds) >= 3 else (3, 4, 6)
    v_list: list[int] = []
    if budget.used + k461_cost * 4 + 12 <= budget.limit:
        for ps in seeds:
            v = budget.lucas_v(ps % n, k_461, n)
            res = _solve(budget.gcd((v - 2) % n, n), "lucas_p_plus_1")
            if res:
                return res
            v_list.append(v)
        b = budget.powmod(2, k_461, n)
        res = _solve(budget.gcd((b - 1) % n, n), "pollard_p_minus_1")
        if res:
            return res
        if b > 1 and budget.gcd(b, n) == 1:
            v_list.append((b + pow(b, -1, n)) % n)

    k_1223 = _build_exp(_W4_REST_CHUNKS, budget)
    k1223_cost = (k_1223.bit_length() + 15) // 16
    if len(v_list) == 4 and budget.used + k1223_cost * 4 + 12 <= budget.limit:
        v_ext: list[int] = []
        for vc in v_list:
            vn = budget.lucas_v(vc, k_1223, n)
            res = _solve(budget.gcd((vn - 2) % n, n), "lucas4_b1223")
            if res:
                return res
            v_ext.append(vn)
        if len(v_ext) == 4:
            res = _solve(_lucas4_mod210_stage2(v_ext, n, 160, budget), "parallel4_lucas_pm1_pp1")
            if res:
                return res

    for idx in range(0, len(pool_a) - 3, 4):
        rem = budget.limit - budget.used
        if rem < 80:
            break
        k_ecm4 = min(120, ((rem - 62) * 8) // 9)
        if k_ecm4 < 12:
            break
        res = _solve(_ecm4_mod210_stage2(pool_a[idx], pool_a[idx + 1], pool_a[idx + 2], pool_a[idx + 3], n, k_ecm4, budget), "ecm4_mod210_stage2")
        if res:
            return res

    if budget.limit - budget.used >= 292:
        hit, pool_b = _init_curve_pool(_SUYAMA_POOL_B, False, kw1, n, budget)
        if hit:
            return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
        hit, pool_b = _advance_ecm_wave(pool_b, kw2, _P_W2, n, budget)
        if hit:
            return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
        hit, pool_b = _advance_ecm_wave(pool_b, kw3, _P_W3, n, budget)
        if hit:
            return _solve(hit, "ecm_wave3") or (None, None, "budget_exhausted")
        hit, pool_b = _advance_ecm_wave(pool_b, kw3b, _P_W3B, n, budget)
        if hit:
            return _solve(hit, "ecm_wave3_b461") or (None, None, "budget_exhausted")
        if len(pool_b) >= 4 and budget.limit - budget.used >= 80:
            k_ecm4 = min(120, ((budget.limit - budget.used - 62) * 8) // 9)
            if k_ecm4 >= 12:
                res = _solve(_ecm4_mod210_stage2(pool_b[0], pool_b[1], pool_b[2], pool_b[3], n, k_ecm4, budget), "ecm4_mod210_stage2")
                if res:
                    return res

    return None, None, "budget_exhausted"