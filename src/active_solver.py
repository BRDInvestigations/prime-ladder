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


def _other_mod30(top4_set: set[int]) -> list[int]:
    res: list[int] = []
    if 1 not in top4_set:
        res.append(1)
    if 7 not in top4_set:
        res.append(7)
    if 11 not in top4_set:
        res.append(11)
    if 13 not in top4_set:
        res.append(13)
    if 17 not in top4_set:
        res.append(17)
    if 19 not in top4_set:
        res.append(19)
    if 23 not in top4_set:
        res.append(23)
    if 29 not in top4_set:
        res.append(29)
    return res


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
    Strictly blind public-key cracker. Receives ONLY (e, n, c) and public AI/elimination hints.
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

    # Stage 1: AI Ciphertext Low-Lap Root (only for very small e)
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:2]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: Pure AI Bit-by-Bit Beam Candidates
    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        budget.step()
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: Bidirectional Prime-Pair Sieve around pred_p_est (full mod-30 within +-90)
    ranked_res = hints.get("ranked_p_mod30", [])
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        top4 = ranked_res[:4]
        other4 = _other_mod30(set(top4))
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
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

    # Stage 4: Parity-Aligned Lehman-Fermat (with 3-step unroll)
    for k in hints.get("lehman_multipliers", [1, 2, 3, 4, 5, 6, 7, 8])[:20]:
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

    # Stage 5a: O(1)-Stride Mod-6 Residue-Sieved Fermat (capped at 12 probes)
    min_a = math.isqrt(n - 1) + 1
    n_mod4 = n & 3
    n_mod3 = n % 3
    fermat_cap = min(budget.limit, budget.used + 12)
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

    # Stage 5b: Floyd Pollard's Rho with remaining budget
    x_rho = 2
    y_rho = 2
    c_rho = 1
    while budget.used < budget.limit:
        budget.step()
        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        diff = x_rho - y_rho
        if diff < 0:
            diff = -diff
        g_rho = math.gcd(diff, n)
        if 1 < g_rho < n:
            m, d = _derive_private_and_decrypt(g_rho, n, e, c)
            if m is not None:
                return m, d, "pollard_rho"
        elif g_rho == n:
            c_rho += 1
            x_rho = 2
            y_rho = 2

    return None, None, "budget_exhausted"