import math
from probe_budget import ProbeBudget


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
    # Crossing-off rule: RSA guarantees gcd(e, p - 1) == 1, so skip impossible primes immediately
    if math.gcd(e, cand - 1) != 1:
        return None, None
    if n % cand == 0:
        return _derive_private_and_decrypt(cand, n, e, c)
    return None, None


def _try_fermat_candidate(
    cand_a: int,
    min_a: int,
    valid_mod12: set[int],
    n: int,
    e: int,
    c: int,
) -> tuple[int | None, int | None]:
    if cand_a < min_a or (cand_a % 12) not in valid_mod12:
        return None, None
    b2 = cand_a * cand_a - n
    if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
        return None, None
    b = math.isqrt(b2)
    if b * b == b2 and 1 < (cand_a - b) < n:
        return _derive_private_and_decrypt(cand_a - b, n, e, c)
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
        return m, d, "gcd_shared"

    # Stage 1: AI Ciphertext Low-Lap Root (reverses remainder without needing private key d)
    if e <= 17:
        for k in hints.get("cand_laps", [0])[:4]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: Pure AI Bit-by-Bit Beam Candidates (direct prime predictions from bit probabilities)
    for p_cand in hints.get("p_beam_candidates", [])[:10]:
        budget.step()
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: Reverse Remainder Prime-Pair Sieve (mod-30 legal buckets + e-coprime crossing-off)
    ranked_res = hints.get("ranked_p_mod30", [])[:4]
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        if 3 in ranked_res and n % 3 == 0:
            m, d = _derive_private_and_decrypt(3, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        if 5 in ranked_res and n % 5 == 0:
            m, d = _derive_private_and_decrypt(5, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

        base30 = (p_est // 30) * 30
        for step_idx in range(5):
            budget.step()
            offset = step_idx * 30
            for r30 in ranked_res:
                budget.step()
                m, d = _check_prime_candidate(base30 + offset + r30, root, n, e, c)
                if m is not None:
                    return m, d, "ml_prime_pair_sieve"
                if offset > 0:
                    m, d = _check_prime_candidate(base30 - offset + r30, root, n, e, c)
                    if m is not None:
                        return m, d, "ml_prime_pair_sieve"

    # Stage 4: ML Direct Totient / Prime-Sum Jump around predicted a = (p + q) / 2
    a_est = hints.get("pred_a_center", 0)
    valid_mod12 = set(hints.get("valid_a_mod12", range(12)))
    min_a = math.isqrt(n - 1) + 1
    if a_est >= min_a:
        for delta in range(12):
            budget.step()
            m, d = _try_fermat_candidate(a_est + delta, min_a, valid_mod12, n, e, c)
            if m is not None:
                return m, d, "ml_totient_jump"
            if delta > 0:
                m, d = _try_fermat_candidate(a_est - delta, min_a, valid_mod12, n, e, c)
                if m is not None:
                    return m, d, "ml_totient_jump"

    # Stage 5: ML Warped Lehman-Fermat (4*u*v*n = A^2 - B^2 from continued-fraction quantiles)
    for k in hints.get("lehman_multipliers", [1])[:12]:
        budget.step()
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        for offset in range(2):
            budget.step()
            a = a_start + offset
            b2 = a * a - kn4
            if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
                continue
            b = math.isqrt(b2)
            if b * b == b2:
                f = math.gcd(a - b, n)
                if 1 < f < n:
                    m, d = _derive_private_and_decrypt(f, n, e, c)
                    return m, d, "ml_lehman_warp"

    # Stage 6: ML Residue-Sieved Fermat on (p + q) mod 24
    a = min_a
    while budget.used < budget.limit:
        budget.step()
        m, d = _try_fermat_candidate(a, min_a, valid_mod12, n, e, c)
        if m is not None:
            return m, d, "ml_residue_fermat"
        a += 1

    return None, None, "budget_exhausted"
