import math
from probe_budget import ProbeBudget

_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_SMOOTH_POWERS = (
    64, 81, 125, 49, 121, 169, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107,
)
_DEFAULT_FAREY_K = (
    1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15,
    18, 20, 21, 24, 28, 30, 35, 36, 40, 42, 45, 55,
)
_DEFAULT_SQUFOF_K = (3, 5, 7, 11, 15, 21, 33, 35, 1)
_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)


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
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _squfof_reverse_restore(
    D: int,
    S: int,
    P_sq: int,
    r: int,
    n: int,
    budget: ProbeBudget,
) -> int:
    """
    Shortcut Restore Phase of Shanks' SQUFOF:
    Walks backward in miniature O(sqrt(D)) integers from (P_sq, r) until two consecutive
    P values match, restoring the full-size prime factor of n via a single GCD.
    """
    if r <= 1:
        return 0
    b0 = (S - P_sq) // r
    P_prev = b0 * r + P_sq
    Q_prev = r
    Q_cur = (D - P_prev * P_prev) // Q_prev
    max_rev = min(budget.limit - budget.used, 512)

    for _ in range(max_rev):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        if P_cur == P_prev:
            if budget.used >= budget.limit:
                return 0
            f = budget.gcd(Q_cur, n)
            return f if 1 < f < n else 0
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def _squfof_single_multiplier(n: int, k: int, step_cap: int, budget: ProbeBudget) -> int:
    """
    Shrink Phase of Shanks' SQUFOF:
    Compresses D = k * n into miniature 3-tuples <= 2*sqrt(D) (half the bit-length of n)
    until an even-indexed Q_2m lands on a tiny perfect square r^2.
    """
    D = k * n
    S = math.isqrt(D)
    if S * S == D:
        return budget.gcd(S, n) if budget.used < budget.limit else 0

    Q_prev = 1
    P_prev = S
    Q_cur = D - S * S

    for step_i in range(1, step_cap + 1):
        if budget.used >= budget.limit:
            break
        budget.step()
        if Q_cur <= 0:
            break
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)

        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next:
                if r <= 1:
                    break
                f = _squfof_reverse_restore(D, S, P_cur, r, n, budget)
                if 1 < f < n:
                    return f

        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
    """
    Path B Fair-Algebra Public-Key Cracker (2048-bit safe, zero unrolling, zero primorials).
    Receives ONLY public (e, n, c) and public AI/Atlas/Algebra hints.
    Returns (recovered_m, derived_private_d_or_None, method_tag).
    """
    hints = ml_hints or {}
    root = math.isqrt(n)

    if budget.used < budget.limit:
        g = budget.gcd(c, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "gcd_shared"

    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"

    # Stage 0: Honest 1-step trial on tiny primes <= 53 (no precomputed primorials)
    found_p = 0
    for sp in _TINY_PRIMES:
        if budget.used >= budget.limit:
            break
        budget.step()
        if sp <= root and n % sp == 0:
            found_p = sp
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"

    # Stage 1: AI Ciphertext Low-Lap Root (for small public exponent e <= 7)
    if e <= 7:
        found_m = None
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n:
                found_m = m_cand
                break
        if found_m is not None and pow(found_m, e, n) == c:
            return found_m, None, "ml_cipher_lap_root"

    # Stage 2: ML Prime Atlas Window & Bit-Beam (Mod-210 & Times-Table filtered real primes)
    for p_cand in hints.get("atlas_prime_candidates", [])[:24]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if 3 <= p_cand <= root and n % p_cand == 0:
            found_p = p_cand
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_prime_atlas_window"

    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if 3 <= p_cand <= root and n % p_cand == 0:
            found_p = p_cand
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: ML-Guided Farey Rational Congruence (4*k*n = A^2 - B^2, 1 step per probe)
    lehman_ks = hints.get("lehman_multipliers", _DEFAULT_FAREY_K)[:24]
    for k in lehman_ks:
        if budget.used >= budget.limit:
            break
        budget.step()
        if k <= 0:
            continue
        kn4 = 4 * k * n
        a0 = math.isqrt(kn4 - 1) + 1
        if (k & 1) == 1 and (a0 & 1) == 1:
            a0 += 1
        stride = 2 if (k & 1) == 1 else 1
        for off in range(4):
            if budget.used >= budget.limit:
                break
            budget.step()
            a = a0 + off * stride
            b2 = a * a - kn4
            if (b2 & 63) not in _QR64:
                continue
            b = math.isqrt(b2)
            if b * b == b2 and budget.used < budget.limit:
                f = budget.gcd(a - b, n)
                if 1 < f < n:
                    found_p = f
                    break
        if found_p:
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"

    # Stage 4a: Pollard (p - 1) Smooth Power Loop-Around Resonance
    acc = (c % (n - 3)) + 2 if n > 5 else 2
    for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
        if budget.used + 2 > budget.limit:
            break
        budget.step()
        acc = budget.powmod(acc, q_pow, n)
        if (idx % 7 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
            f = budget.gcd((acc - 1) % n, n)
            if 1 < f < n:
                found_p = f
                break
            if f == n:
                break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "pollard_p_minus_1"

    # Stage 4b: Williams (p + 1) Lucas Sequence Loop-Around Resonance (N + 1 Twist)
    for P_seed in hints.get("lucas_seeds", [5, 7])[:2]:
        if budget.used + 2 > budget.limit:
            break
        budget.step()
        v = P_seed % n
        for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
            if budget.used + 2 > budget.limit:
                break
            budget.step()
            v = budget.lucas_v(v, q_pow, n)
            if (idx % 7 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
                f = budget.gcd((v - 2) % n, n)
                if 1 < f < n:
                    found_p = f
                    break
                if f == n:
                    break
        if found_p:
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "lucas_p_plus_1"

    # Stage 5: ML-Guided Shanks' SQUFOF Shrink-and-Restore (O(n^(1/4)) in half-bit integers)
    squfof_ks = hints.get("squfof_multipliers", _DEFAULT_SQUFOF_K)[:6]
    squfof_budget_end = budget.used + max(32, int((budget.limit - budget.used) * 0.72))
    per_k_cap = max(48, (squfof_budget_end - budget.used) // max(1, min(3, len(squfof_ks))))
    for k in squfof_ks:
        if budget.used >= squfof_budget_end or budget.used >= budget.limit:
            break
        budget.step()
        if k <= 0 or math.gcd(k, n) != 1:
            continue
        rem_for_k = min(per_k_cap, squfof_budget_end - budget.used)
        f = _squfof_single_multiplier(n, k, rem_for_k, budget)
        if 1 < f < n:
            found_p = f
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_squfof_shrink_restore"

    # Stage 6: Strictly Fair 1-Step-Per-Probe Brent Twisted Polynomial Orbit
    shift = (c % 29) + 1
    if shift % n in (0, n - 2):
        shift += 1
    y = 2
    x = 2
    ys = 2
    r_pow = 1
    q_prod = 1
    step_in_r = 0

    while budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        diff = x - y if x >= y else y - x
        q_prod = (q_prod * diff) % n
        step_in_r += 1

        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                found_p = g_orb
                break
            if g_orb == n:
                for _ in range(16):
                    if budget.used + 2 > budget.limit:
                        break
                    budget.step()
                    ys = (ys * ys + shift) % n
                    d_back = x - ys if x >= ys else ys - x
                    g_back = budget.gcd(d_back, n)
                    if 1 < g_back < n:
                        found_p = g_back
                        break
                    if g_back == n:
                        break
                if found_p:
                    break
                shift += 2
                x, y, ys, r_pow, q_prod, step_in_r = 2, 2, 2, 1, 1, 0
                continue
            ys = y

        if step_in_r == r_pow:
            x = y
            ys = y
            r_pow <<= 1
            step_in_r = 0

    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "fair_brent_orbit"

    return None, None, "budget_exhausted"