import math

STRATEGY_VERSION = "v4.0-base"

# Extended odd prime spectrum (fixes the 20-bit blind spot above prime 43)
FEATURE_PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
)
_PRIMORIAL_53 = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
_PRIMORIAL_97 = _PRIMORIAL_53 * 59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97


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
    Returns (feature_values, feature_names). Gemini Hydrogen may autonomously evolve this function.
    """
    root = math.isqrt(n)
    bit_len = max(1, n.bit_length())
    scale_2 = float(1 << bit_len)

    mantissa = n / scale_2
    frac_above_sq = (n - root * root) / float(max(1, root))
    c_norm = c / float(n)
    euler_res = pow(c, n + 1, n) / float(n)
    euler_half = pow(c, (n - 1) >> 1, n) / float(n) if (n & 1) == 1 else 0.0
    xor_norm = (n ^ c) / scale_2
    pop_n = n.bit_count() / float(bit_len)
    pop_c = c.bit_count() / float(bit_len)

    # Explicit regime flags so ML separates small-factor keys from medium/balanced semiprimes
    has_small_53 = 1.0 if math.gcd(n, _PRIMORIAL_53) > 1 else 0.0
    has_mid_97 = 1.0 if (has_small_53 == 0.0 and math.gcd(n, _PRIMORIAL_97) > 1) else 0.0

    vals: list[float] = [
        mantissa, frac_above_sq, c_norm, euler_res, euler_half,
        xor_norm, pop_n, pop_c, has_small_53, has_mid_97,
    ]
    names: list[str] = [
        "mantissa_2", "frac_above_isqrt", "c_over_n", "euler_resonance_c_n1", "euler_half_pow",
        "xor_nc_norm", "popcount_n", "popcount_c", "has_factor_le_53", "has_factor_59_97",
    ]

    # Public low-order binary bits of n
    for i in range(8):
        vals.append(float((n >> i) & 1))
        names.append(f"n_low_bit_{i}")

    # Extended prime remainders & quadratic-residue Legendre symbols (3..97)
    for sp in FEATURE_PRIMES:
        vals.append((n % sp) / float(sp))
        names.append(f"n_mod_{sp}")
    for sp in FEATURE_PRIMES:
        vals.append(float(_jacobi(n % sp, sp)))
        names.append(f"legendre_n_{sp}")

    # Wheel geometry & ciphertext Jacobi signature
    jac_c = float(_jacobi(c, n)) if (n & 1) == 1 else 0.0
    vals.extend([
        jac_c,
        (n & 7) / 8.0,
        (n % 24) / 24.0,
        (n % 30) / 30.0,
        (n % 60) / 60.0,
        (n % 210) / 210.0,
        math.log(e + 1.0),
    ])
    names.extend(["jacobi_c_n", "n_mod_8", "n_mod_24", "n_mod_30", "n_mod_60", "n_mod_210", "log_e"])

    # Low-lap fractional e-th root proximity signals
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
    Adjusts search priorities without touching any private key.
    """
    hints = dict(base_hints)
    root = math.isqrt(n)

    # If a prime in [59..97] divides n, surface it right at the front of p_beam_candidates
    g_mid = math.gcd(n, _PRIMORIAL_97)
    if 1 < g_mid < n and g_mid <= root:
        beam = list(hints.get("p_beam_candidates", []))
        if g_mid not in beam:
            beam.insert(0, g_mid)
        hints["p_beam_candidates"] = beam[:14]

    # Guard against under-estimating p when no small prime <= 53 divides n
    if math.gcd(n, _PRIMORIAL_53) == 1 and hints.get("pred_p_est", 0) < 59:
        hints["pred_p_est"] = min(root, max(59, int(hints.get("pred_p_est", 59))))

    return hints
