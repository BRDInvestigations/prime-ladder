import math
from probe_budget import ProbeBudget

_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (
    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
)
_ECM_SIGMAS = (6, 23, 11, 17, 29, 37, 7, 13, 19, 31)
_CAND_SQUFOF_K = (1, 3, 5, 7, 11, 15, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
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
        if p_val < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _jacobi(a: int, n: int, budget: ProbeBudget) -> int:
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    result = 1
    while a != 0 and budget.used < budget.limit:
        budget.step()
        tz = (a & -a).bit_length() - 1
        if tz:
            a >>= tz
            if (tz & 1) == 1 and (n & 7) in (3, 5):
                result = -result
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for q in powers:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= q
    return k


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, max_rev: int, budget: ProbeBudget) -> int:
    if r <= 1 or budget.used >= budget.limit:
        return 0
    g = budget.gcd(r, n)
    if 1 < g < n:
        return g
    b0 = (S - P_sq) // r
    P_prev = b0 * r + P_sq
    Q_prev = r
    Q_cur = (D - P_prev * P_prev) // Q_prev
    limit_rev = min(max_rev, budget.limit - budget.used)
    for _ in range(limit_rev):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        if P_cur == P_prev:
            if budget.used < budget.limit:
                f = budget.gcd(Q_cur, n)
                return f if 1 < f < n else 0
            return 0
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def _init_squfof_state(k: int, n: int, max_steps: int, budget: ProbeBudget) -> tuple[list | None, int]:
    if k <= 0 or budget.used >= budget.limit:
        return None, 0
    g = budget.gcd(k, n)
    if 1 < g < n:
        return None, g
    if g != 1:
        return None, 0
    D = k * n
    S = math.isqrt(D)
    if S * S == D:
        f = budget.gcd(S, n) if budget.used < budget.limit else 0
        return None, (f if 1 < f < n else 0)
    L = 2 * math.isqrt(2 * S)
    return [D, S, 1, S, D - S * S, 0, k, set(), L, max_steps], 0


def _adaptive_squfof(n: int, hints: dict, end_limit: int, max_steps: int, budget: ProbeBudget) -> int:
    scored: list[tuple[int, int]] = []
    seen: set[int] = set()
    ml_ks = hints.get("squfof_multipliers", [])[:6]
    for k in ml_ks:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(k, int) and k > 0 and k not in seen:
            seen.add(k)
            kn = k * n
            sc = 6 if (kn & 7) == 1 else (4 if (kn & 3) == 1 else 2)
            scored.append((sc, k))
    for k in _CAND_SQUFOF_K:
        if budget.used >= budget.limit:
            break
        budget.step()
        if k not in seen:
            seen.add(k)
            kn = k * n
            sc = 4 if (kn & 7) == 1 else (2 if (kn & 3) == 1 else 0)
            if (kn % 3) == 1:
                sc += 2
            if (kn % 5) in (1, 4):
                sc += 1
            scored.append((sc, k))
    scored.sort(reverse=True)
    states: list[list] = []
    k_idx = 0
    idx = 0
    n_ks = len(scored)
    while (states or k_idx < n_ks) and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        if len(states) < 3 and k_idx < n_ks:
            st_new, hit = _init_squfof_state(scored[k_idx][1], n, max_steps, budget)
            k_idx += 1
            if hit:
                return hit
            if st_new is not None:
                states.append(st_new)
            if not states:
                continue
        if idx >= len(states):
            idx = 0
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i, k, bad, L, max_st = st
        if Q_cur <= 0:
            states.pop(idx)
            continue
        step_i += 1
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        if Q_cur <= L and len(bad) < 24:
            bad.add(Q_cur >> 1 if (Q_cur & 1) == 0 else Q_cur)
        if P_cur == P_prev:
            if budget.used < budget.limit:
                f = budget.gcd(Q_cur, n)
                if 1 < f < n:
                    return f
            states.pop(idx)
            continue
        if Q_next == 1 or step_i >= max_st:
            states.pop(idx)
            continue
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next and r > 1 and r not in bad and (2 * k) % r != 0:
                f = _squfof_reverse_restore(D, S, P_cur, r, n, step_i + 12, budget)
                if 1 < f < n:
                    return f
                if len(bad) < 24:
                    bad.add(r)
        st[2], st[3], st[4], st[5] = Q_cur, P_cur, Q_next, step_i
        idx += 1
    return 0


def _mod30_bsgs_stage2(v1: int, n: int, max_k: int, budget: ProbeBudget) -> int:
    if budget.used + 10 >= budget.limit:
        return 0
    v7 = budget.lucas_v(v1, 7, n)
    v11 = budget.lucas_v(v1, 11, n)
    v13 = budget.lucas_v(v1, 13, n)
    v30 = budget.lucas_v(v1, 30, n)
    v_prev = budget.lucas_v(v1, 90, n)
    v_cur = budget.lucas_v(v1, 120, n)
    prod = 1
    steps = 0
    for k_step in range(4, max_k + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d_prod = (v_cur - v1) * (v_cur - v7) * (v_cur - v11) * (v_cur - v13)
        prod = (prod * d_prod) % n
        steps += 1
        if (steps & 7) == 0 or k_step == max_k:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return 0
            prod = 1
        v_next = (v_cur * v30 - v_prev) % n
        v_prev, v_cur = v_cur, v_next
    return 0


def _twisted_brent(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shifts = ((c % 29) + 1, (c % 89) + 3, (n % 53) + 5, 1, 7, 11, 17, 23)
    s_idx = 0
    shift = shifts[0]
    if shift % n in (0, n - 2):
        shift += 1
    y = x = ys = 2
    r_pow = 1
    q_prod = 1
    step_in_r = 0
    total_steps = 0
    while budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        diff = x - y if x >= y else y - x
        q_prod = (q_prod * diff) % n
        step_in_r += 1
        total_steps += 1
        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                return g_orb
            if g_orb == n or total_steps >= 400:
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
                s_idx = (s_idx + 1) % len(shifts)
                shift = shifts[s_idx]
                if shift % n in (0, n - 2):
                    shift += 1
                y = x = ys = 2
                r_pow = 1
                q_prod = 1
                step_in_r = 0
                total_steps = 0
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
    if root * root == n:
        m, d = _derive_private_and_decrypt(root, n, e, c)
        if m is not None:
            return m, d, "square_root"
    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"
    if budget.used < budget.limit:
        g = budget.gcd(c, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "gcd_shared"
    for sp in _TINY_PRIMES:
        if budget.used >= budget.limit:
            break
        budget.step()
        if sp <= root and n % sp == 0:
            m, d = _derive_private_and_decrypt(sp, n, e, c)
            if m is not None:
                return m, d, "small_prime_trial"
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(p_cand, int) and 3 <= p_cand <= root and n % p_cand == 0:
            m, d = _derive_private_and_decrypt(p_cand, n, e, c)
            if m is not None:
                return m, d, "ml_bit_beam"
    kw1 = _build_exp(_ECM_W1, budget)
    c_w1 = (kw1.bit_length() + 11) // 12
    curves: list[tuple[int, int, int]] = []
    for sigma in _ECM_SIGMAS:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sigma, n)
        if x == 0:
            if 1 < z < n:
                m, d = _derive_private_and_decrypt(z, n, e, c)
                if m is not None:
                    return m, d, "ecm_wave1"
            continue
        if z == 0:
            continue
        x, z = budget.ecm_mul(x, z, kw1, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "ecm_wave1"
        if g == 1:
            curves.append((x, z, a24))
    kw2 = _build_exp(_ECM_W2, budget)
    c_w2 = (kw2.bit_length() + 11) // 12
    surv2: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + c_w2 + 2 > budget.limit:
            break
        x, z = budget.ecm_mul(x, z, kw2, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "ecm_wave2"
        if g == 1:
            surv2.append((x, z, a24))
    if surv2 and budget.used + 45 < budget.limit:
        kw3 = _build_exp(_ECM_W3, budget)
        c_w3 = (kw3.bit_length() + 11) // 12
        for x, z, a24 in surv2[:6]:
            if budget.used + c_w3 + 2 > budget.limit:
                break
            x, z = budget.ecm_mul(x, z, kw3, a24, n)
            if budget.used >= budget.limit:
                break
            g = budget.gcd(z, n)
            if 1 < g < n:
                m, d = _derive_private_and_decrypt(g, n, e, c)
                if m is not None:
                    return m, d, "ecm_wave3"
    found_p = _adaptive_squfof(n, hints, min(budget.limit, budget.used + 360), 160, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "adaptive_mod8_squfof"
    k_s1 = kw1 * kw2
    k_s1_cost = (k_s1.bit_length() + 15) // 16
    p_seed = 5
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19):
        if budget.used + 20 >= budget.limit:
            break
        budget.step()
        if _jacobi(cand_s * cand_s - 4, n, budget) == -1:
            p_seed = cand_s
            break
    if budget.used + k_s1_cost + 2 <= budget.limit:
        v = budget.lucas_v(p_seed % n, k_s1, n)
        g = budget.gcd((v - 2) % n, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "lucas_p_plus_1"
        if g == 1:
            f_bsgs = _mod30_bsgs_stage2(v, n, 46, budget)
            if 1 < f_bsgs < n:
                m, d = _derive_private_and_decrypt(f_bsgs, n, e, c)
                if m is not None:
                    return m, d, "lucas_p_plus_1"
    if budget.used + k_s1_cost + 4 <= budget.limit:
        base = (c + 2) % n
        if base < 2 or base >= n - 1:
            base = 3
        b = budget.powmod(base, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "pollard_p_minus_1"
        if g == 1 and b > 1:
            gb = budget.gcd(b, n)
            if 1 < gb < n:
                m, d = _derive_private_and_decrypt(gb, n, e, c)
                if m is not None:
                    return m, d, "pollard_p_minus_1"
            if gb == 1:
                s1 = (b + pow(b, -1, n)) % n
                f_bsgs = _mod30_bsgs_stage2(s1, n, 46, budget)
                if 1 < f_bsgs < n:
                    m, d = _derive_private_and_decrypt(f_bsgs, n, e, c)
                    if m is not None:
                        return m, d, "pollard_p_minus_1"
    found_p = _twisted_brent(n, c, budget.limit, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "fair_brent_orbit"
    return None, None, "budget_exhausted"