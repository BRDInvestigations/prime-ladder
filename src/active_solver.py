import math
from probe_budget import ProbeBudget

_SMALL_PRIMORIAL = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_MID_PRIMES = (
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
    131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251,
)
_MID_PRIMORIAL = (
    59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97 * 101 * 103 * 107 * 109 * 113 * 127
    * 131 * 137 * 139 * 149 * 151 * 157 * 163 * 167 * 173 * 179 * 181 * 191 * 193 * 197 * 199
    * 211 * 223 * 227 * 229 * 233 * 239 * 241 * 251
)
_HIGH_PRIMORIAL_751 = (
    257 * 263 * 269 * 271 * 277 * 281 * 283 * 293 * 307 * 311 * 313 * 317 * 331 * 337
    * 347 * 349 * 353 * 359 * 367 * 373 * 379 * 383 * 389 * 397 * 401 * 409 * 419 * 421
    * 431 * 433 * 439 * 443 * 449 * 457 * 461 * 463 * 467 * 479 * 487 * 491 * 499 * 503
    * 509 * 521 * 523 * 541 * 547 * 557 * 563 * 569 * 571 * 577 * 587 * 593 * 599 * 601
    * 607 * 613 * 617 * 619 * 631 * 641 * 643 * 647 * 653 * 659 * 661 * 673 * 677 * 683
    * 691 * 701 * 709 * 719 * 727 * 733 * 739 * 743 * 751
)
_HIGH_PRIMORIAL_1511 = (
    757 * 761 * 769 * 773 * 787 * 797 * 809 * 811 * 821 * 823 * 827 * 829 * 839 * 853
    * 857 * 859 * 863 * 877 * 881 * 883 * 887 * 907 * 911 * 919 * 929 * 937 * 941 * 947
    * 953 * 967 * 971 * 977 * 983 * 991 * 997 * 1009 * 1013 * 1019 * 1021 * 1031 * 1033
    * 1039 * 1049 * 1051 * 1061 * 1063 * 1069 * 1087 * 1091 * 1093 * 1097 * 1103 * 1109
    * 1117 * 1123 * 1129 * 1151 * 1153 * 1163 * 1171 * 1181 * 1187 * 1193 * 1201 * 1213
    * 1217 * 1223 * 1229 * 1231 * 1237 * 1249 * 1259 * 1277 * 1279 * 1283 * 1289 * 1291
    * 1297 * 1301 * 1303 * 1307 * 1319 * 1321 * 1327 * 1361 * 1367 * 1373 * 1381 * 1399
    * 1409 * 1423 * 1427 * 1429 * 1433 * 1439 * 1447 * 1451 * 1453 * 1459 * 1471 * 1481
    * 1483 * 1487 * 1489 * 1493 * 1499 * 1511
)
_DEFAULT_LEHMAN_GRID = (
    30, 20, 12, 35, 6, 40, 15, 28, 45, 2, 55, 36,
    21, 10, 24, 44, 3, 14, 4, 18, 5, 7, 8, 1,
)
_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)


def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
    if val < 0 or e <= 0:
        return None
    if val in (0, 1):
        return val
    lo = 1 << ((val.bit_length() - 1) // e)
    hi = lo << 1
    while lo <= hi:
        budget.step()
        mid = (lo + hi) // 2
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _derive_private_and_decrypt(p: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None, None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    m = pow(c, d, n)
    return m, d


def _check_prime_candidate(cand: int, root: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    if cand < 3 or cand > root:
        return None, None
    if math.gcd(e, cand - 1) != 1:
        return None, None
    if n % cand == 0:
        return _derive_private_and_decrypt(cand, n, e, c)
    return None, None


def _test_fermat_a(cand_a: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    b2 = cand_a * cand_a - n
    if (b2 & 63) not in _QR64:
        return None, None
    b = math.isqrt(b2)
    if b * b == b2 and 1 < (cand_a - b) < n:
        return _derive_private_and_decrypt(cand_a - b, n, e, c)
    return None, None


def _test_lehman_a(cand_a: int, kn4: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    b2 = cand_a * cand_a - kn4
    if (b2 & 63) not in _QR64:
        return None, None
    b = math.isqrt(b2)
    if b * b == b2:
        f = math.gcd(cand_a - b, n)
        if 1 < f < n:
            return _derive_private_and_decrypt(f, n, e, c)
    return None, None


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
    """
    Strictly blind, 2048-bit-safe public-key cracker. Receives ONLY (e, n, c) and public AI/Atlas hints.
    Every single for/while loop calls budget.step().
    Returns (recovered_m, derived_private_d_or_None, method_tag).
    """
    hints = ml_hints or {}
    root = math.isqrt(n)

    g = math.gcd(c, n)
    if 1 < g < n:
        m, d = _derive_private_and_decrypt(g, n, e, c)
        if m is not None:
            return m, d, "gcd_shared"

    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "primorial_gcd"

    g_small = math.gcd(n, _SMALL_PRIMORIAL)
    if g_small > 1:
        if g_small < n:
            m, d = _derive_private_and_decrypt(g_small, n, e, c)
            if m is not None:
                return m, d, "primorial_gcd"
        for sp in _SMALL_PRIMES:
            budget.step()
            if n % sp == 0:
                m, d = _derive_private_and_decrypt(sp, n, e, c)
                if m is not None:
                    return m, d, "primorial_gcd"

    g_mid = math.gcd(n, _MID_PRIMORIAL)
    if g_mid > 1:
        if g_mid < n:
            m, d = _derive_private_and_decrypt(g_mid, n, e, c)
            if m is not None:
                return m, d, "primorial_gcd"
        for sp in _MID_PRIMES:
            budget.step()
            if n % sp == 0:
                m, d = _derive_private_and_decrypt(sp, n, e, c)
                if m is not None:
                    return m, d, "primorial_gcd"

    g_hi1 = math.gcd(n, _HIGH_PRIMORIAL_751)
    if 1 < g_hi1 < n:
        m, d = _derive_private_and_decrypt(g_hi1, n, e, c)
        if m is not None:
            return m, d, "primorial_gcd"

    g_hi2 = math.gcd(n, _HIGH_PRIMORIAL_1511)
    if 1 < g_hi2 < n:
        m, d = _derive_private_and_decrypt(g_hi2, n, e, c)
        if m is not None:
            return m, d, "primorial_gcd"

    # Stage 1: AI Ciphertext Low-Lap Root (for small e)
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:2]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: ML Prime Atlas Window (strictly REAL primes filtered by Mod-210 & Times-Table Wheel)
    seen_p: set[int] = set()
    for p_cand in hints.get("atlas_prime_candidates", [])[:16]:
        budget.step()
        seen_p.add(p_cand)
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_prime_atlas_window"

    # Stage 3: Pure AI Bit-by-Bit Beam Candidates
    for p_cand in hints.get("p_beam_candidates", [])[:6]:
        budget.step()
        if p_cand in seen_p:
            continue
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 4: Tight Prime-Pair Sieve around pred_p_est (+-30, 8 probes max)
    ranked_res = hints.get("ranked_p_mod30", [])
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        top4 = ranked_res[:4]
        base30 = (p_est // 30) * 30
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

    # Stage 5: Parity-Aligned Lehman-Fermat with Dense Farey Rational Grid
    lehman_k = hints.get("lehman_multipliers", _DEFAULT_LEHMAN_GRID)
    for k in lehman_k[:20]:
        budget.step()
        if k <= 0:
            continue
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        if (k & 1) == 1 and (a_start & 1) == 1:
            a_start += 1
        step_a = 2 if (k & 1) == 1 else 1
        m, d = _test_lehman_a(a_start, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"
        m, d = _test_lehman_a(a_start + step_a, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"
        m, d = _test_lehman_a(a_start + 2 * step_a, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"

    # Stage 6a: O(1)-Stride Mod-6 Residue-Sieved Fermat (16 probes)
    min_a = math.isqrt(n - 1) + 1
    n_mod4 = n & 3
    n_mod3 = n % 3
    fermat_cap = min(budget.limit, budget.used + 16)
    if n_mod3 == 2:
        target_mod6 = 3 if n_mod4 == 1 else 0
        a = min_a + ((target_mod6 - min_a) % 6)
        while budget.used < fermat_cap:
            budget.step()
            m, d = _test_fermat_a(a, n, e, c)
            if m is not None:
                return m, d, "ml_residue_fermat"
            a += 6
    elif n_mod3 == 1:
        r6 = min_a % 6
        if n_mod4 == 1:
            if r6 == 0:
                a = min_a + 1
            elif r6 == 1:
                a = min_a
            else:
                a = min_a + (5 - r6)
            while budget.used < fermat_cap:
                budget.step()
                m, d = _test_fermat_a(a, n, e, c)
                if m is not None:
                    return m, d, "ml_residue_fermat"
                a += 4 if (a % 6) == 1 else 2
        else:
            if r6 <= 2:
                a = min_a + (2 - r6)
            elif r6 <= 4:
                a = min_a + (4 - r6)
            else:
                a = min_a + 3
            while budget.used < fermat_cap:
                budget.step()
                m, d = _test_fermat_a(a, n, e, c)
                if m is not None:
                    return m, d, "ml_residue_fermat"
                a += 2 if (a % 6) == 2 else 4
    else:
        a = min_a
        while budget.used < fermat_cap:
            budget.step()
            m, d = _test_fermat_a(a, n, e, c)
            if m is not None:
                return m, d, "ml_residue_fermat"
            a += 1

    # Stage 6b: 4x-Unrolled Batched-GCD Floyd Pollard's Rho
    x_rho = 2
    y_rho = 2
    c_rho = 1
    while budget.used < budget.limit:
        budget.step()
        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        d1 = x_rho - y_rho
        if d1 < 0:
            d1 = -d1

        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        d2 = x_rho - y_rho
        if d2 < 0:
            d2 = -d2

        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        d3 = x_rho - y_rho
        if d3 < 0:
            d3 = -d3

        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        d4 = x_rho - y_rho
        if d4 < 0:
            d4 = -d4

        prod = (d1 * d2) % n
        prod = (prod * d3) % n
        prod = (prod * d4) % n
        g_rho = math.gcd(prod, n)
        if 1 < g_rho < n:
            m, d = _derive_private_and_decrypt(g_rho, n, e, c)
            if m is not None:
                return m, d, "pollard_rho"
        elif g_rho == n or prod == 0:
            g1 = math.gcd(d1, n)
            if 1 < g1 < n:
                m, d = _derive_private_and_decrypt(g1, n, e, c)
                if m is not None:
                    return m, d, "pollard_rho"
            g2 = math.gcd(d2, n)
            if 1 < g2 < n:
                m, d = _derive_private_and_decrypt(g2, n, e, c)
                if m is not None:
                    return m, d, "pollard_rho"
            g3 = math.gcd(d3, n)
            if 1 < g3 < n:
                m, d = _derive_private_and_decrypt(g3, n, e, c)
                if m is not None:
                    return m, d, "pollard_rho"
            g4 = math.gcd(d4, n)
            if 1 < g4 < n:
                m, d = _derive_private_and_decrypt(g4, n, e, c)
                if m is not None:
                    return m, d, "pollard_rho"
            c_rho += 1
            x_rho = 2
            y_rho = 2

    return None, None, "budget_exhausted"
