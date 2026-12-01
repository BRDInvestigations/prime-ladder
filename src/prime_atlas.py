import math
import numpy as np
from sympy import isprime

# Times-table wheel for 2 * 3 * 5 * 7 = 210 (48 legal residues; every prime > 7 lands here)
COPRIME_210 = tuple(r for r in range(1, 210) if math.gcd(r, 210) == 1)
COPRIME_210_SET = frozenset(COPRIME_210)
_INV_210 = {r: pow(r, -1, 210) for r in COPRIME_210}
_EXTRA_TIMES_TABLES = (11, 13, 17, 19)

# Fast in-memory prime sequence up to 2,000,000 (148,933 primes; seamless Miller-Rabin walker above that)
DEFAULT_ATLAS_LIMIT = 2_000_000
_CACHED_PRIMES: np.ndarray | None = None
_CACHED_LIMIT: int = 0


# ---------------------------------------------------------------------------
# 2048-Bit Arbitrary-Precision Math Helpers (Zero float(n) Overflow Risk)
# ---------------------------------------------------------------------------

def safe_mantissa(n: int) -> float:
    """Returns n / 2^bit_length(n) in [0.5, 1.0) safely for ANY bit size (6-bit to 4096-bit+)."""
    n = int(n)
    if n <= 0:
        return 0.0
    bl = n.bit_length()
    if bl <= 53:
        return n / float(1 << bl)
    return (n >> (bl - 53)) / float(1 << 53)


def safe_ratio(num: int, den: int) -> float:
    """Computes num / den as a finite float without ever overflowing float(num) or float(den)."""
    num, den = int(num), int(den)
    if num <= 0 or den <= 0:
        return 0.0
    if num <= den:
        return ((num << 53) // den) / float(1 << 53)
    log_diff = math.log(num) - math.log(den)
    return math.exp(min(log_diff, 700.0))


def safe_log_ratio(q: int, p: int) -> float:
    """Computes ln(q / p) natively using big-int math.log (works at 2048-bit+)."""
    q, p = max(1, int(q)), max(1, int(p))
    return math.log(q) - math.log(p)


def scale_big_int(val: int, factor: float) -> int:
    """Computes round(val * factor) for arbitrarily large integers using exact 53-bit frexp scaling."""
    val = int(val)
    if val <= 0 or not math.isfinite(factor) or factor <= 0.0:
        return 0
    mant, exp = math.frexp(factor)
    int_m = int(round(mant * (1 << 53)))
    shift = exp - 53
    if shift >= 0:
        return (val * int_m) << shift
    return (val * int_m) >> (-shift)


# ---------------------------------------------------------------------------
# Prime Sequence Atlas & Times-Table Exclusion Engine
# ---------------------------------------------------------------------------

def get_prime_sequence(limit: int = DEFAULT_ATLAS_LIMIT) -> np.ndarray:
    """Fast NumPy Sieve of Eratosthenes building the ordered prime sequence up to `limit`."""
    global _CACHED_PRIMES, _CACHED_LIMIT
    if _CACHED_PRIMES is not None and _CACHED_LIMIT >= limit:
        return _CACHED_PRIMES

    sieve = np.ones((limit // 2) + 1, dtype=bool)
    sieve[0] = False
    max_i = (math.isqrt(limit) - 1) // 2
    for i in range(1, max_i + 1):
        if sieve[i]:
            p = 2 * i + 1
            sieve[(p * p) // 2 :: p] = False

    odd_primes = (2 * np.nonzero(sieve)[0] + 1).astype(np.int64)
    _CACHED_PRIMES = np.concatenate((np.array([2], dtype=np.int64), odd_primes))
    _CACHED_LIMIT = limit
    return _CACHED_PRIMES


def prime_to_sequence_index(p: int) -> int:
    """Maps any prime `p` (up to 2048-bit+) to its sequence position pi(p)."""
    p = int(p)
    if p <= 2:
        return 0
    primes = get_prime_sequence()
    if p <= _CACHED_LIMIT:
        return int(np.searchsorted(primes, p))
    return max(1, scale_big_int(p, 1.0 / max(1.0, math.log(p) - 1.0)))


def sequence_index_to_prime_est(idx: int) -> int:
    """Maps a predicted prime-sequence index back to a prime estimate (2048-bit safe)."""
    idx = max(1, int(idx))
    primes = get_prime_sequence()
    if idx < len(primes):
        return int(primes[idx])
    lnk = math.log(idx)
    est = scale_big_int(idx, lnk + math.log(max(1.01, lnk)) - 1.0) | 1
    return max(3, est)


def legal_prime_pairs_mod210(n: int, e: int) -> tuple[list[tuple[int, int]], float]:
    """
    Times-Table Reverse Eliminator (Mod 210 wheel + dual e-coprime rule).
    Returns every algebraically legal unordered (p%210, q%210) bucket and the % crossed off.
    """
    n, e = int(n), int(e)
    for sp in (3, 5, 7):
        if n % sp == 0:
            return [(sp, (n // sp) % 210)], 99.8

    n210 = n % 210
    pairs: list[tuple[int, int]] = []
    seen = set()
    for r1 in COPRIME_210:
        r2 = (n210 * _INV_210[r1]) % 210
        if r2 in COPRIME_210_SET:
            pair = (min(r1, r2), max(r1, r2))
            if pair not in seen:
                seen.add(pair)
                pairs.append(pair)

    # 24 surviving buckets out of 5,565 odd residue pairs mod 210 (~99.57%),
    # plus dual e-coprime exclusion: neither p%e == 1 nor q%e == 1 (i.e. p%e == n%e).
    mod210_survival = len(pairs) / 5565.0
    e_survival = ((e - 2) / (e - 1)) ** 2 if (e >= 3 and isprime(e)) else 1.0
    crossed_off_pct = max(0.0, min(99.98, (1.0 - mod210_survival * e_survival) * 100.0))
    return pairs, crossed_off_pct


def _passes_times_tables(cand: int, e: int, e_is_prime: bool, n_mod_e: int) -> bool:
    """Fast O(1) times-table & dual RSA totient exclusion check for any bit size."""
    if cand > 19:
        if (cand % 11 == 0) or (cand % 13 == 0) or (cand % 17 == 0) or (cand % 19 == 0):
            return False
    if e_is_prime and n_mod_e != 0:
        r_e = cand % e
        # Both p == 1 (mod e) and p == n (mod e) [which forces q == 1 (mod e)] are illegal in RSA
        if r_e == 1 or r_e == n_mod_e:
            return False
    elif math.gcd(e, cand - 1) != 1:
        return False
    return True


def get_prime_candidates_near(
    p_est: int,
    n: int,
    e: int,
    ranked_mod210: list[int] | None = None,
    max_candidates: int = 24,
) -> list[int]:
    """
    Extracts strictly REAL primes around ML's predicted prime position `p_est` that survive:
      1) 3 <= p <= isqrt(n)
      2) Mod-210 + (11, 13, 17, 19) times-table exclusion
      3) Dual RSA totient exclusion (gcd(e, p - 1) == 1 AND gcd(e, q - 1) == 1)
    Works seamlessly from 6-bit up to 2048-bit+ using big-int wheel stepping + Miller-Rabin.
    """
    n, e = int(n), int(e)
    root = math.isqrt(n)
    if root < 3:
        return []

    # Instant tiny times-table check (3, 5, 7, 11, 13, 17, 19)
    for sp in (3, 5, 7, 11, 13, 17, 19):
        if sp <= root and n % sp == 0:
            return [sp]
    if 3 <= e <= root and n % e == 0:
        return [e]

    p_est = max(3, min(root, int(p_est)))
    legal_pairs, _ = legal_prime_pairs_mod210(n, e)
    legal_res_set = {r for pair in legal_pairs for r in pair}

    e_is_prime = (e >= 3 and isprime(e))
    n_mod_e = (n % e) if e_is_prime else -1

    top_priority = [int(r) for r in (ranked_mod210 or []) if int(r) in legal_res_set]
    top_set = set(top_priority[:12]) if top_priority else legal_res_set

    primes = get_prime_sequence()
    preferred: list[int] = []
    backup: list[int] = []
    seen: set[int] = set()

    if p_est <= _CACHED_LIMIT:
        center = int(np.searchsorted(primes, p_est))
        total_p = len(primes)
        max_scan = min(1400, total_p)

        for step in range(max_scan):
            for idx in (center + step, center - step) if step > 0 else (center,):
                if idx < 1 or idx >= total_p:
                    continue
                cand = int(primes[idx])
                if cand > root or cand in seen:
                    continue
                r210 = cand % 210
                if r210 not in legal_res_set:
                    continue
                if not _passes_times_tables(cand, e, e_is_prime, n_mod_e):
                    continue
                seen.add(cand)
                if r210 in top_set:
                    preferred.append(cand)
                elif len(backup) < max_candidates:
                    backup.append(cand)
                if len(preferred) >= max_candidates:
                    return preferred[:max_candidates]
    else:
        # Unbounded 43-bit to 2048-bit+ wheel walker: jumps strictly over legal Mod-210 residues
        base210 = (p_est // 210) * 210
        ordered_res = top_priority + [r for r in sorted(legal_res_set) if r not in set(top_priority)]
        for ring in range(20):
            offset = ring * 210
            for base in (base210 + offset, base210 - offset) if ring > 0 else (base210,):
                if base < 0:
                    continue
                for r210 in ordered_res:
                    cand = base + r210
                    if cand < 23 or cand > root or cand in seen:
                        continue
                    if not _passes_times_tables(cand, e, e_is_prime, n_mod_e):
                        continue
                    if isprime(cand):
                        seen.add(cand)
                        preferred.append(int(cand))
                        if len(preferred) >= max_candidates:
                            return preferred[:max_candidates]

    combined = preferred + [c for c in backup if c not in set(preferred)]
    return combined[:max_candidates]
