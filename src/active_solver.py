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


def _decrypt_from_factor(p: int, n: int, e: int, c: int) -> int | None:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None
    d = pow(e, -1, phi)
    return pow(c, d, n)


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, str]:
    """
    Probe-capped RSA cracker. Every loop MUST call budget.step().
    Returns (recovered_m_or_None, method_tag).
    """
    hints = ml_hints or {}
    g = math.gcd(c, n)
    if 1 < g < n:
        return _decrypt_from_factor(g, n, e, c), "gcd_shared"

    # Stage 1: ML Low-Lap Direct Ciphertext Root (cracks without factoring n)
    if e <= 17:
        cand_laps = hints.get("cand_laps", [0, 1])
        for k in cand_laps[:4]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, "ml_cipher_lap_root"

    # Stage 2: Tiny prime sanity filter (strictly 6 steps)
    for sp in (3, 5, 7, 11, 13, 17):
        budget.step()
        if sp < n and n % sp == 0:
            return _decrypt_from_factor(sp, n, e, c), "tiny_prime"

    # Stage 3: Out-of-the-Box ML Warped Lehman-Fermat (4*u*v*n = A^2 - B^2)
    # Multipliers k = u*v come from continued-fraction approximations of ML's predicted q/p ratio
    multipliers = hints.get("lehman_multipliers", [1])
    for k in multipliers[:20]:
        budget.step()
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        for offset in range(3):
            budget.step()
            a = a_start + offset
            b2 = a * a - kn4
            # Fast base-64 quadratic residue filter before integer sqrt
            if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
                continue
            b = math.isqrt(b2)
            if b * b == b2:
                f = math.gcd(a - b, n)
                if 1 < f < n:
                    return _decrypt_from_factor(f, n, e, c), "ml_lehman_warp"

    # Stage 4: ML Residue-Sieved Fermat on (p + q) mod 24
    # Since p + q = 2*a, valid (p + q) mod 24 fixes `a mod 12`
    a_mod12_Allow = hints.get("valid_a_mod12", list(range(12)))
    root = math.isqrt(n - 1) + 1
    a = root
    while budget.used < budget.limit:
        budget.step()
        if (a % 12) in a_mod12_Allow:
            b2 = a * a - n
            b = math.isqrt(b2)
            if b * b == b2:
                f = a - b
                if 1 < f < n:
                    return _decrypt_from_factor(f, n, e, c), "ml_residue_fermat"
        a += 1

    return None, "budget_exhausted"
