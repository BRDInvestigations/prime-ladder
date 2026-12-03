import math

STRATEGY_VERSION = "v8.0-f2-indep-jacobi-euler-lap-sieve"

FEATURE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
_B_53_CH = (15015 * 323, 221 * 899, 1591 * 2021, 2491)
_B_97_CH = (3599 * 4757, 5329 * 6241, 7387 * 8633)
_B_199_CH = (
    101 * 103 * 107 * 109, 113 * 127 * 131 * 137, 139 * 149 * 151 * 157,
    163 * 167 * 173 * 179, 181 * 191 * 193 * 197, 199,
)
_B_397_CH = (
    211 * 223 * 227 * 229, 233 * 239 * 241 * 251, 257 * 263 * 269 * 271,
    277 * 281 * 283 * 293, 307 * 311 * 313 * 317, 331 * 337 * 347 * 349,
    353 * 359 * 367 * 373, 379 * 383 * 389 * 397,
)
_B_997_CH = (
    401 * 409 * 419 * 421, 431 * 433 * 439 * 443, 449 * 457 * 461 * 463,
    467 * 479 * 487 * 491, 499 * 503 * 509 * 521, 523 * 541 * 547 * 557,
    563 * 569 * 571 * 577, 587 * 593 * 599 * 601, 607 * 613 * 617 * 619,
    631 * 641 * 643 * 647, 653 * 659 * 661 * 673, 677 * 683 * 691 * 701,
    709 * 719 * 727 * 733, 739 * 743 * 751 * 757, 761 * 769 * 773 * 787,
    797 * 809 * 811 * 821, 823 * 827 * 829 * 839, 853 * 857 * 859 * 863,
    877 * 881 * 883 * 887, 907 * 911 * 919 * 929, 937 * 941 * 947 * 953,
    967 * 971 * 977 * 983, 991 * 997,
)
_F2_INDEP_LUCAS_SEEDS = (
    3, 4, 5, 6, 9, 11, 15, 17, 21, 27, 29, 35, 39, 41, 45, 51, 57, 59, 65, 69, 75, 81,
)
_OVERHANG_K = (
    1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23,
    26, 29, 30, 31, 33, 34, 35, 37, 38, 39, 41, 42, 43, 46, 47, 51, 55, 65, 70, 77, 85, 91, 105,
)
_DENSE_FAREY_K = (
    30, 20, 12, 35, 6, 40, 15, 28, 45, 2, 55, 36,
    21, 10, 24, 44, 3, 14, 4, 18, 5, 7, 8, 1,
)
_ETH_RES_PRIMES = {
    3: (7, 13, 19, 31, 37, 43, 61, 67, 73),
    5: (11, 31, 41, 61, 71, 101, 131, 151),
    7: (29, 43, 71, 113, 127, 197, 211, 239),
}


def _safe_mantissa(val: int, ref_bits: int) -> float:
    if val <= 0 or ref_bits <= 0:
        return 0.0
    if ref_bits <= 53:
        return val / float(1 << ref_bits)
    shift = ref_bits - 53
    return (val >> shift) / float(1 << 53)


def _safe_ratio(num: int, den: int) -> float:
    if num <= 0 or den <= 0:
        return 0.0
    return ((num << 52) // den) / float(1 << 52)


def _jacobi(a: int, n: int) -> int:
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    result = 1
    while a != 0:
        while (a & 1) == 0:
            a >>= 1
            if (n & 7) in (3, 5):
                result = -result
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _chunk_gcd_hit(n: int, chunks: tuple[int, ...]) -> int:
    for ch in chunks:
        g = math.gcd(n, ch)
        if g > 1:
            return g
    return 1


def _passes_eth_power_sieve(val: int, e: int) -> bool:
    if val <= 1 or e <= 1:
        return False
    primes = _ETH_RES_PRIMES.get(e)
    if not primes:
        return True
    for q in primes:
        r = val % q
        if r != 0 and pow(r, (q - 1) // e, q) != 1:
            return False
    return True


def extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]:
    root = math.isqrt(n)
    ceil_r = root + 1 if root * root < n else root
    bit_len = max(1, n.bit_length())

    mantissa = _safe_mantissa(n, bit_len)
    frac_above_sq = _safe_ratio(n - root * root, max(1, root))
    frac_below_ceil_sq = _safe_ratio(ceil_r * ceil_r - n, max(1, ceil_r))
    sqrt_gap_ratio = _safe_ratio(n - root * root, max(1, ceil_r * ceil_r - root * root))
    c_norm = _safe_ratio(c, n)
    euler_res = _safe_ratio(pow(c, n + 1, n), n)
    euler_half = _safe_ratio(pow(c, (n - 1) >> 1, n), n) if (n & 1) == 1 else 0.0
    xor_norm = _safe_mantissa(n ^ c, bit_len)
    pop_n = n.bit_count() / float(bit_len)
    pop_c = c.bit_count() / float(bit_len)

    f53 = 1.0 if _chunk_gcd_hit(n, _B_53_CH) > 1 else 0.0
    f97 = 1.0 if (f53 == 0.0 and _chunk_gcd_hit(n, _B_97_CH) > 1) else 0.0
    f199 = 1.0 if (f53 == 0.0 and f97 == 0.0 and _chunk_gcd_hit(n, _B_199_CH) > 1) else 0.0
    f397 = 1.0 if (f53 == 0.0 and f97 == 0.0 and f199 == 0.0 and _chunk_gcd_hit(n, _B_397_CH) > 1) else 0.0
    f997 = 1.0 if (f53 == 0.0 and f97 == 0.0 and f199 == 0.0 and f397 == 0.0 and _chunk_gcd_hit(n, _B_997_CH) > 1) else 0.0

    vals: list[float] = [
        mantissa, frac_above_sq, frac_below_ceil_sq, sqrt_gap_ratio, c_norm, euler_res, euler_half,
        xor_norm, pop_n, pop_c, f53, f97, f199, f397, f997,
    ]
    names: list[str] = [
        "mantissa_2", "frac_above_isqrt", "frac_below_ceil_sq", "sqrt_gap_ratio", "c_over_n",
        "euler_resonance_c_n1", "euler_half_pow", "xor_nc_norm", "popcount_n", "popcount_c",
        "has_factor_le_53", "has_factor_59_97", "has_factor_101_199", "has_factor_211_397", "has_factor_401_997",
    ]

    for i in range(8):
        vals.append(float((n >> i) & 1))
        names.append(f"n_low_bit_{i}")
    for i in range(6):
        shift = max(0, bit_len - 1 - i)
        vals.append(float((n >> shift) & 1))
        names.append(f"n_high_bit_{i}")

    for sp in FEATURE_PRIMES:
        vals.append((n % sp) / float(sp))
        names.append(f"n_mod_{sp}")
    for sp in FEATURE_PRIMES:
        vals.append(float(_jacobi(n % sp, sp)))
        names.append(f"legendre_n_{sp}")

    jac_c = float(_jacobi(c, n)) if (n & 1) == 1 else 0.0
    jac_c1 = float(_jacobi(c + 1, n)) if (n & 1) == 1 else 0.0
    vals.extend([
        jac_c, jac_c1,
        (ceil_r & 3) / 4.0,
        ((ceil_r * ceil_r - n) & 7) / 8.0,
        (n & 7) / 8.0,
        (n % 24) / 24.0,
        (n % 30) / 30.0,
        (n % 60) / 60.0,
        (n % 210) / 210.0,
        (n % 2310) / 2310.0,
        math.log(e + 1.0),
    ])
    names.extend([
        "jacobi_c_n", "jacobi_c1_n", "fermat_a_mod_4", "fermat_b2_mod_8",
        "n_mod_8", "n_mod_24", "n_mod_30", "n_mod_60", "n_mod_210", "n_mod_2310", "log_e",
    ])

    for k in range(4):
        sieve_hit = 1.0 if (e in (3, 5, 7) and _passes_eth_power_sieve(c + k * n, e)) else 0.0
        vals.append(sieve_hit)
        names.append(f"lap_euler_sieve_k{k}")

    best_oh = 1 << 60
    best_oh_k = 1
    for k_oh in (1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 21, 30):
        kn = k_oh * n
        rk = math.isqrt(kn)
        ck = rk + 1 if rk * rk < kn else rk
        oh = ((ck * ck - kn) << 20) // max(1, ck)
        if oh < best_oh:
            best_oh = oh
            best_oh_k = k_oh
    vals.extend([best_oh / float(1 << 20), best_oh_k / 30.0])
    names.extend(["min_sq_overhang", "best_overhang_k"])

    return vals, names


def refine_hints_from_public(e: int, n: int, c: int, base_hints: dict) -> dict:
    hints = dict(base_hints)
    root = math.isqrt(n)
    beam = list(hints.get("p_beam_candidates", []))

    for ch_grp in (_B_53_CH, _B_97_CH, _B_199_CH, _B_397_CH, _B_997_CH):
        g_sm = _chunk_gcd_hit(n, ch_grp)
        if 1 < g_sm < n and g_sm <= root:
            if g_sm not in beam:
                beam.insert(0, g_sm)
            break

    neg_seeds: list[int] = []
    pos_seeds: list[int] = []
    if (n & 1) == 1 and n > 29:
        for ps in _F2_INDEP_LUCAS_SEEDS:
            d_jac = ps * ps - 4
            j = _jacobi(d_jac, n)
            if j == 0:
                g_jac = math.gcd(d_jac, n)
                if 1 < g_jac < n and g_jac not in beam:
                    beam.insert(0, g_jac)
            elif j == -1 and len(neg_seeds) < 2:
                neg_seeds.append(ps)
            elif j == 1 and len(pos_seeds) < 2:
                pos_seeds.append(ps)
            if len(neg_seeds) >= 2 and len(pos_seeds) >= 2:
                break

    lucas_seeds: list[int] = list(neg_seeds[:2]) + list(pos_seeds[:1])
    for ps in pos_seeds[1:] + list(_F2_INDEP_LUCAS_SEEDS):
        if len(lucas_seeds) >= 4:
            break
        if ps not in lucas_seeds:
            lucas_seeds.append(ps)
    hints["lucas_seeds"] = lucas_seeds[:4]
    hints["p_beam_candidates"] = beam[:14]

    if e in (3, 5, 7):
        valid_laps = [k for k in range(18) if _passes_eth_power_sieve(c + k * n, e)]
        hints["cand_laps"] = valid_laps[:2]
    else:
        hints["cand_laps"] = []

    ranked_k: list[tuple[int, int]] = []
    for k in _OVERHANG_K:
        kn = k * n
        rk = math.isqrt(kn)
        ck = rk + 1 if rk * rk < kn else rk
        overhang = ((ck * ck - kn) << 24) // max(1, ck)
        qr_bonus = 2 if (kn & 7) == 1 else (1 if (kn & 3) == 1 else 0)
        for sp in (3, 5, 7, 11):
            if _jacobi(kn % sp, sp) == 1:
                qr_bonus += 1
        score = (overhang * 8) // (8 + qr_bonus)
        ranked_k.append((score, k))
    ranked_k.sort()
    hints["squfof_multipliers"] = [k for _, k in ranked_k[:16]]

    ml_mults = list(hints.get("lehman_multipliers", []))
    merged: list[int] = []
    seen = set()
    for k in ml_mults[:12]:
        if k not in seen and k > 0:
            seen.add(k)
            merged.append(k)
    for k in _DENSE_FAREY_K:
        if k not in seen:
            seen.add(k)
            merged.append(k)
    hints["lehman_multipliers"] = merged[:24]

    return hints