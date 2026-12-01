import math

STRATEGY_VERSION = "v6.0-farey-regime-lehman"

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
_PRIMORIAL_397 = (
    _PRIMORIAL_199 * 211 * 223 * 227 * 229 * 233 * 239 * 241 * 251
    * 257 * 263 * 269 * 271 * 277 * 281 * 283 * 293 * 307
    * 311 * 313 * 317 * 331 * 337 * 347 * 349 * 353 * 359 * 367 * 373 * 379 * 383 * 389 * 397
)
_PRIMORIAL_751 = (
    _PRIMORIAL_397 * 401 * 409 * 419 * 421 * 431 * 433 * 439 * 443 * 449 * 457 * 461 * 463
    * 467 * 479 * 487 * 491 * 499 * 503 * 509 * 521 * 523 * 541 * 547 * 557 * 563 * 569
    * 571 * 577 * 587 * 593 * 599 * 601 * 607 * 613 * 617 * 619 * 631 * 641 * 643 * 647
    * 653 * 659 * 661 * 673 * 677 * 683 * 691 * 701 * 709 * 719 * 727 * 733 * 739 * 743 * 751
)
_PRIMORIAL_1511 = (
    _PRIMORIAL_751 * 757 * 761 * 769 * 773 * 787 * 797 * 809 * 811 * 821 * 823 * 827 * 829
    * 839 * 853 * 857 * 859 * 863 * 877 * 881 * 883 * 887 * 907 * 911 * 919 * 929 * 937
    * 941 * 947 * 953 * 967 * 971 * 977 * 983 * 991 * 997 * 1009 * 1013 * 1019 * 1021
    * 1031 * 1033 * 1039 * 1049 * 1051 * 1061 * 1063 * 1069 * 1087 * 1091 * 1093 * 1097
    * 1103 * 1109 * 1117 * 1123 * 1129 * 1151 * 1153 * 1163 * 1171 * 1181 * 1187 * 1193
    * 1201 * 1213 * 1217 * 1223 * 1229 * 1231 * 1237 * 1249 * 1259 * 1277 * 1279 * 1283
    * 1289 * 1291 * 1297 * 1301 * 1303 * 1307 * 1319 * 1321 * 1327 * 1361 * 1367 * 1373
    * 1381 * 1399 * 1409 * 1423 * 1427 * 1429 * 1433 * 1439 * 1447 * 1451 * 1453 * 1459
    * 1471 * 1481 * 1483 * 1487 * 1489 * 1493 * 1499 * 1511
)
_DENSE_FAREY_K = (
    30, 20, 12, 35, 6, 40, 15, 28, 45, 2, 55, 36,
    21, 10, 24, 44, 3, 14, 4, 18, 5, 7, 8, 1,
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
    has_401_751 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and has_101_199 == 0.0 and has_211_397 == 0.0 and math.gcd(n, _PRIMORIAL_751) > 1) else 0.0
    has_757_1511 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and has_101_199 == 0.0 and has_211_397 == 0.0 and has_401_751 == 0.0 and math.gcd(n, _PRIMORIAL_1511) > 1) else 0.0

    vals: list[float] = [
        mantissa, frac_above_sq, frac_below_ceil_sq, c_norm, euler_res, euler_half,
        xor_norm, pop_n, pop_c, has_small_53, has_mid_97, has_101_199, has_211_397,
        has_401_751, has_757_1511,
    ]
    names: list[str] = [
        "mantissa_2", "frac_above_isqrt", "frac_below_ceil_sq", "c_over_n", "euler_resonance_c_n1", "euler_half_pow",
        "xor_nc_norm", "popcount_n", "popcount_c", "has_factor_le_53", "has_factor_59_97",
        "has_factor_101_199", "has_factor_211_397", "has_factor_401_751", "has_factor_757_1511",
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

    g_hi = math.gcd(n, _PRIMORIAL_1511)
    if 1 < g_hi < n and g_hi <= root:
        beam = list(hints.get("p_beam_candidates", []))
        if g_hi not in beam:
            beam.insert(0, g_hi)
        hints["p_beam_candidates"] = beam[:14]

    if g_hi == 1 and hints.get("pred_p_est", 0) < 1523:
        hints["pred_p_est"] = min(root, max(1523, int(hints.get("pred_p_est", 1523))))

    raw_k: list[int] = []
    p_est = int(hints.get("pred_p_est", 0))
    if p_est >= 3:
        ratio_est = n / float(p_est * p_est)
        if 1.15 <= ratio_est <= 64.0:
            for v_step in (1, 2, 3, 4):
                u_mid = max(1, int(round(v_step * ratio_est)))
                if math.gcd(u_mid, v_step) == 1:
                    raw_k.append(u_mid * v_step)

    for k_grid in _DENSE_FAREY_K:
        raw_k.append(k_grid)
    for k_ml in hints.get("lehman_multipliers", []):
        raw_k.append(k_ml)

    dedup_k: list[int] = []
    seen_k: set[int] = set()
    for k_val in raw_k:
        if k_val > 0 and k_val not in seen_k:
            seen_k.add(k_val)
            dedup_k.append(k_val)
    hints["lehman_multipliers"] = dedup_k[:28]

    return hints