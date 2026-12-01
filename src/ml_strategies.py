import math

STRATEGY_VERSION = "v5.0-regime-lehman"

FEATURE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
_PRIMORIAL_53 = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
_PRIMORIAL_97 = _PRIMORIAL_53 * 59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97
_PRIMORIAL_199 = (
    _PRIMORIAL_97 * 101 * 103 * 107 * 109 * 113 * 127 * 131 * 137 * 139
    * 149 * 151 * 157 * 163 * 167 * 173 * 179 * 181 * 191 * 193 * 197 * 199
)
_PRIMORIAL_251 = _PRIMORIAL_199 * 211 * 223 * 227 * 229 * 233 * 239 * 241 * 251
_PRIMORIAL_397 = (
    _PRIMORIAL_251 * 257 * 263 * 269 * 271 * 277 * 281 * 283 * 293 * 307
    * 311 * 313 * 317 * 331 * 337 * 347 * 349 * 353 * 359 * 367 * 373 * 379 * 383 * 389 * 397
)


def _jacobi(a: int, n: int) -> int:
    """Fast pure-Python Jacobi symbol (a/n) for odd n > 0."""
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


def extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]:
    """
    EVOLVABLE ML FEATURE PIPELINE (strictly public inputs e, n, c ONLY).
    Returns (feature_values, feature_names).
    """
    root = math.isqrt(n)
    bit_len = max(1, n.bit_length())
    scale_2 = float(1 << bit_len)

    mantissa = n / scale_2
    frac_above_sq = (n - root * root) / float(max(1, root))
    ceil_root = root + 1 if root * root < n else root
    frac_below_ceil_sq = (ceil_root * ceil_root - n) / float(max(1, 2 * root + 1))
    c_norm = c / float(n)
    euler_res = pow(c, n + 1, n) / float(n)
    euler_half = pow(c, (n - 1) >> 1, n) / float(n) if (n & 1) == 1 else 0.0
    xor_norm = (n ^ c) / scale_2
    pop_n = n.bit_count() / float(bit_len)
    pop_c = c.bit_count() / float(bit_len)

    has_small_53 = 1.0 if math.gcd(n, _PRIMORIAL_53) > 1 else 0.0
    has_mid_97 = 1.0 if (has_small_53 == 0.0 and math.gcd(n, _PRIMORIAL_97) > 1) else 0.0
    has_101_199 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and math.gcd(n, _PRIMORIAL_199) > 1) else 0.0
    has_211_397 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and has_101_199 == 0.0 and math.gcd(n, _PRIMORIAL_397) > 1) else 0.0

    vals: list[float] = [
        mantissa, frac_above_sq, frac_below_ceil_sq, c_norm, euler_res, euler_half,
        xor_norm, pop_n, pop_c, has_small_53, has_mid_97, has_101_199, has_211_397,
    ]
    names: list[str] = [
        "mantissa_2", "frac_above_isqrt", "frac_below_ceil_sq", "c_over_n", "euler_resonance_c_n1", "euler_half_pow",
        "xor_nc_norm", "popcount_n", "popcount_c", "has_factor_le_53", "has_factor_59_97",
        "has_factor_101_199", "has_factor_211_397",
    ]

    for i in range(8):
        vals.append(float((n >> i) & 1))
        names.append(f"n_low_bit_{i}")

    for sp in FEATURE_PRIMES:
        vals.append((n % sp) / float(sp))
        names.append(f"n_mod_{sp}")
    for sp in FEATURE_PRIMES:
        vals.append(float(_jacobi(n % sp, sp)))
        names.append(f"legendre_n_{sp}")

    jac_c = float(_jacobi(c, n)) if (n & 1) == 1 else 0.0
    vals.extend([
        jac_c,
        (n & 7) / 8.0,
        (n & 15) / 16.0,
        (n % 9) / 9.0,
        (n % 24) / 24.0,
        (n % 25) / 25.0,
        (n % 30) / 30.0,
        (n % 49) / 49.0,
        (n % 60) / 60.0,
        (n % 210) / 210.0,
        (n % e) / float(max(1, e)),
        math.log(e + 1.0),
    ])
    names.extend([
        "jacobi_c_n", "n_mod_8", "n_mod_16", "n_mod_9", "n_mod_24", "n_mod_25",
        "n_mod_30", "n_mod_49", "n_mod_60", "n_mod_210", "n_mod_e", "log_e",
    ])

    for k in range(4):
        if e <= 17:
            approx = (c + k * n) ** (1.0 / e)
            vals.append(abs(approx - round(approx)))
        else:
            vals.append(0.5)
        names.append(f"lap_root_err_k{k}")

    return vals, names


def refine_hints_from_public(e: int, n: int, c: int, base_hints: dict) -> dict:
    """
    EVOLVABLE HINT-REFINEMENT HOOK (strictly public inputs e, n, c + ML base_hints).
    """
    hints = dict(base_hints)
    root = math.isqrt(n)

    g_mid = math.gcd(n, _PRIMORIAL_251)
    if 1 < g_mid < n and g_mid <= root:
        beam = list(hints.get("p_beam_candidates", []))
        if g_mid not in beam:
            beam.insert(0, g_mid)
        hints["p_beam_candidates"] = beam[:14]

    if math.gcd(n, _PRIMORIAL_251) == 1 and hints.get("pred_p_est", 0) < 257:
        hints["pred_p_est"] = min(root, max(257, int(hints.get("pred_p_est", 257))))

    # Enrich lehman_multipliers with v=2 half-step multipliers and small-k fallbacks
    raw_k = list(hints.get("lehman_multipliers", []))
    p_est = int(hints.get("pred_p_est", 0))
    if p_est >= 3:
        ratio_est = n / float(p_est * p_est)
        if ratio_est >= 1.5:
            u_mid = int(round(2.0 * ratio_est))
            if (u_mid & 1) == 0:
                u_mid += 1
            for u_cand in (u_mid, u_mid - 2, u_mid + 2):
                if u_cand >= 3:
                    raw_k.append(2 * u_cand)
    for k_small in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        raw_k.append(k_small)

    dedup_k: list[int] = []
    seen_k: set[int] = set()
    for k_val in raw_k:
        if k_val > 0 and k_val not in seen_k:
            seen_k.add(k_val)
            dedup_k.append(k_val)
    hints["lehman_multipliers"] = dedup_k[:24]

    return hints