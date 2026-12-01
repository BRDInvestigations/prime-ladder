# RSA ML Evolver — Chat Paste Report
- **Current Digit Level:** `3` digits
- **Total Automated Runs:** `1`
- **Best Accuracy (Current Stage):** `0.0%` (999999.000 ms/key)

## Recent Learning Runs
| Run | Digits | ML R² | Solver Acc | Avg ms | Gemini Used | Promoted | Escalated | Notes |
|---:|---:|---:|---:|---:|:---:|:---:|:---:|---|
| #1 | 2 | 1.000 | 100.0% | 0.004 | Yes | Yes | UP! | Promoted Hydrogen edit: Implemented a multi-stage pure-Python RSA solver combining exact integ -> Escalated to 3 digits! |

## Discovered Math & ML Patterns (Latest 12)
| Digits | Source | Pattern | Rule / Formula |
|---:|---|---|---|
| 2 | `gemini_hydrogen` | Balanced Factor Fermat Proximity | For balanced RSA primes where p and q lie near isqrt(n), stepping a >= ceil(sqrt(n)) until a^2 - n is a perfect square recovers p = a - b directly. |
| 2 | `gemini_hydrogen` | ML-Guided Factor Neighborhood Search | When ml_hints provides pred_p_est derived from modular residue features (such as n_mod_11, n_mod_3, n_mod_29), searching outward from round(pred_p_est) locates p with minimal trial divisions. |
| 2 | `gemini_hydrogen` | Small-Prime & Mod-30 Wheel Filtering | Testing small primes (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, ...) and wheel residues mod 30 eliminates trivial composite moduli and resolves 2-digit to 6-digit RSA keys in microseconds. |
| 2 | `python_ml` | ML High-Signal Feature: n_mod_3 | Feature `n_mod_3` predicts p/isqrt(n) with importance 0.1643 |
| 2 | `python_ml` | ML High-Signal Feature: n_mod_11 | Feature `n_mod_11` predicts p/isqrt(n) with importance 0.6303 |

## Active Solver (`src/active_solver.py`)
```python
import math


def _int_root(x: int, k: int) -> int | None:
    if x < 0 or k <= 0:
        return None
    if x in (0, 1) or k == 1:
        return x
    if x.bit_length() <= k:
        return None
    lo, hi = 1, 1 << ((x.bit_length() + k - 1) // k)
    while lo <= hi:
        mid = (lo + hi) // 2
        val = pow(mid, k)
        if val == x:
            return mid
        if val < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False
    if n < 1369:
        return True
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small_primes:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _fermat_factor(n: int, max_steps: int = 2000) -> int | None:
    if n % 2 == 0:
        return 2
    a = math.isqrt(n)
    if a * a == n:
        return a
    a += 1
    for _ in range(max_steps):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            factor = a - b
            if 1 < factor < n:
                return factor
        a += 1
    return None


def _pollard_rho(n: int) -> int | None:
    if n % 2 == 0:
        return 2
    for c_val in (1, 3, 5, 7, 11, 13):
        y, r, q = 2, 1, 1
        g = 1
        x = 2
        ys = 2
        m = 128
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c_val) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = min(m, r - k)
                for _ in range(lim):
                    y = (y * y + c_val) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c_val) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if 1 < g < n:
            return g
    return None


def _find_factor(n: int, ml_hints: dict | None = None) -> int | None:
    small_primes = (
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37,
        41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
    )
    for p in small_primes:
        if n % p == 0:
            return p if p < n else None

    root = math.isqrt(n)
    if root * root == n:
        return root

    # ML-guided neighborhood search around pred_p_est
    if isinstance(ml_hints, dict) and "pred_p_est" in ml_hints:
        try:
            est = int(round(float(ml_hints["pred_p_est"])))
            est = max(2, min(est, root))
            if n % est == 0:
                return est
            window = min(5000, root)
            for delta in range(1, window + 1):
                cand_lo = est - delta
                if cand_lo >= 2 and n % cand_lo == 0:
                    return cand_lo
                cand_hi = est + delta
                if cand_hi <= root and n % cand_hi == 0:
                    return cand_hi
        except (TypeError, ValueError):
            pass

    # Wheel trial division mod 30 up to min(root, 10000)
    wheel_limit = min(root, 10000)
    wheel_offsets = (1, 7, 11, 13, 17, 19, 23, 29)
    base = 90
    while base <= wheel_limit:
        for off in wheel_offsets:
            d = base + off
            if d > wheel_limit:
                break
            if n % d == 0:
                return d
        base += 30

    # Fermat's method for close factors
    f = _fermat_factor(n, max_steps=2000)
    if f is not None:
        return f

    # Pollard's rho fallback
    return _pollard_rho(n)


def _factorize_prime_powers(n: int, ml_hints: dict | None = None) -> dict[int, int]:
    factors: dict[int, int] = {}
    stack = [n]
    while stack:
        cur = stack.pop()
        if cur <= 1:
            continue
        if _is_prime(cur):
            factors[cur] = factors.get(cur, 0) + 1
            continue
        f = _find_factor(cur, ml_hints)
        if f is None or f <= 1 or f >= cur:
            factors[cur] = factors.get(cur, 0) + 1
        else:
            stack.append(f)
            stack.append(cur // f)
            ml_hints = None
    return factors


def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None = None) -> int | None:
    if n <= 1 or e <= 0:
        return None
    c_mod = c % n
    if c_mod in (0, 1) or e == 1:
        return c_mod

    # Shortcut 1: Small plaintext / low-exponent exact e-th root check
    if e <= 17:
        direct_m = _int_root(c_mod, e)
        if direct_m is not None and direct_m < n:
            return direct_m

    # Shortcut 2: Shared factor between ciphertext and modulus
    g = math.gcd(c_mod, n)
    if 1 < g < n:
        p = g
        q = n // g
        prime_factors = _factorize_prime_powers(p) if not _is_prime(p) else {p: 1}
        q_factors = _factorize_prime_powers(q) if not _is_prime(q) else {q: 1}
        for k, v in q_factors.items():
            prime_factors[k] = prime_factors.get(k, 0) + v
    else:
        prime_factors = _factorize_prime_powers(n, ml_hints)

    if not prime_factors:
        return None

    phi = 1
    for p, exp in prime_factors.items():
        phi *= (p - 1) * (p ** (exp - 1))

    if math.gcd(e, phi) != 1:
        return None

    d = pow(e, -1, phi)
    return pow(c_mod, d, n)
```
