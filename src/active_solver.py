import math
from probe_budget import ProbeBudget

_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_SMOOTH_POWERS = (
    64, 81, 125, 49, 121, 169, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
)
_DEFAULT_FAREY_K = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15)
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
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, budget: ProbeBudget) -> int:
    if r <= 1:
        return 0
    b0 = (S - P_sq) // r
    P_prev = b0 * r + P_sq
    Q_prev = r
    Q_cur = (D - P_prev * P_prev) // Q_prev
    max_rev = min(budget.limit - budget.used, 384)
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


def _squfof_race(n: int, squfof_ks: list[int] | tuple[int, ...], end_limit: int, budget: ProbeBudget) -> int:
    states = []
    for k in squfof_ks:
        if len(states) >= 2 or budget.used >= end_limit or budget.used >= budget.limit:
            break
        if k <= 0:
            budget.step()
            continue
        g = budget.gcd(k, n)
        if 1 < g < n:
            return g
        if g == 1:
            D = k * n
            S = math.isqrt(D)
            if S * S == D:
                return budget.gcd(S, n) if budget.used < budget.limit else 0
            states.append([D, S, 1, S, D - S * S, 0])
    idx = 0
    while states and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i = st
        if Q_cur <= 0:
            states.pop(idx)
            if states:
                idx %= len(states)
            continue
        step_i += 1
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next:
                if r <= 1:
                    states.pop(idx)
                    if states:
                        idx %= len(states)
                    continue
                f = _squfof_reverse_restore(D, S, P_cur, r, n, budget)
                if 1 < f < n:
                    return f
        st[2], st[3], st[4], st[5] = Q_cur, P_cur, Q_next, step_i
        idx = (idx + 1) % len(states)
    return 0


def _brent_orbit(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shift = (c % 29) + 1
    if shift % n in (0, n - 2):
        shift += 1
    y = x = ys = 2
    r_pow = 1
    q_prod = 1
    step_in_r = 0
    while budget.used < end_limit and budget.used < budget.limit:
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
                return g_orb
            if g_orb == n:
                for _ in range(16):
                    if budget.used + 2 > budget.limit:
                        break
                    budget.step()
                    ys = (ys * ys + shift) % n
                    d_back = x - ys if x >= ys else ys - x
                    g_back = budget.gcd(d_back, n)
                    if 1 < g_back < n:
                        return g_back
                    if g_back == n:
                        break
                shift += 2
                y = x = ys = 2
                r_pow = 1
                q_prod = 1
                step_in_r = 0
                continue
            ys = y
        if step_in_r == r_pow:
            x = y
            ys = y
            r_pow <<= 1
            step_in_r = 0
    return 0


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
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

    if e <= 7:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if 3 <= p_cand <= root and n % p_cand == 0:
            m, d = _derive_private_and_decrypt(p_cand, n, e, c)
            if m is not None:
                return m, d, "ml_bit_beam"

    for k in hints.get("lehman_multipliers", _DEFAULT_FAREY_K)[:10]:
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
        for off in range(3):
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

    acc = (c % (n - 3)) + 2 if n > 5 else 2
    for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
        if budget.used + 2 > budget.limit:
            break
        acc = budget.powmod(acc, q_pow, n)
        if (idx % 10 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
            f = budget.gcd((acc - 1) % n, n)
            if 1 < f < n:
                found_p = f
                break
            if f == n:
                break
    if not found_p and budget.used + 10 < budget.limit:
        d2 = budget.powmod(acc, 2, n)
        cur = budget.powmod(acc, 127, n)
        prod = 1
        for s_idx in range(1, 120):
            if budget.used + 2 > budget.limit:
                break
            budget.step()
            cur = (cur * d2) % n
            prod = (prod * (cur - 1)) % n
            if (s_idx & 15) == 0 or s_idx == 119:
                f = budget.gcd(prod, n)
                if 1 < f < n:
                    found_p = f
                    break
                if f == n:
                    break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "pollard_p_minus_1"

    for P_seed in hints.get("lucas_seeds", [5, 7])[:1]:
        if budget.used + 2 > budget.limit:
            break
        budget.step()
        v = P_seed % n
        for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
            if budget.used + 2 > budget.limit:
                break
            v = budget.lucas_v(v, q_pow, n)
            if (idx % 10 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
                f = budget.gcd((v - 2) % n, n)
                if 1 < f < n:
                    found_p = f
                    break
                if f == n:
                    break
        if not found_p and budget.used + 10 < budget.limit:
            v2 = budget.lucas_v(v, 2, n)
            v_prev = budget.lucas_v(v, 125, n)
            v_cur = budget.lucas_v(v, 127, n)
            prod = 1
            for s_idx in range(1, 100):
                if budget.used + 2 > budget.limit:
                    break
                budget.step()
                v_next = (v_cur * v2 - v_prev) % n
                v_prev, v_cur = v_cur, v_next
                prod = (prod * (v_cur - 2)) % n
                if (s_idx & 15) == 0 or s_idx == 99:
                    f = budget.gcd(prod, n)
                    if 1 < f < n:
                        found_p = f
                        break
                    if f == n:
                        break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "lucas_p_plus_1"

    brent_end = min(budget.limit, budget.used + 900)
    found_p = _brent_orbit(n, c, brent_end, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "fair_brent_orbit"

    found_p = _squfof_race(n, hints.get("squfof_multipliers", _DEFAULT_SQUFOF_K), budget.limit, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_squfof_shrink_restore"

    return None, None, "budget_exhausted"