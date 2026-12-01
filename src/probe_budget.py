import math


class BudgetExceeded(Exception):
    """Raised when a solver exceeds its allowed fair algebraic probe budget."""


def _mont_dbl(x: int, z: int, a24: int, n: int) -> tuple[int, int]:
    """Projective Montgomery curve point doubling (exact for a24 = (A + 2) / 4 mod n)."""
    t1 = (x + z) % n
    t2 = (x - z) % n
    aa = (t1 * t1) % n
    bb = (t2 * t2) % n
    diff = (aa - bb) % n
    x2 = (aa * bb) % n
    z2 = (diff * (bb + a24 * diff)) % n
    return x2, z2


def _mont_add(x1: int, z1: int, x2: int, z2: int, xd: int, zd: int, n: int) -> tuple[int, int]:
    """Projective Montgomery differential point addition."""
    u = ((x1 - z1) * (x2 + z2)) % n
    v = ((x1 + z1) * (x2 - z2)) % n
    add = (u + v) % n
    sub = (u - v) % n
    x3 = (zd * add * add) % n
    z3 = (xd * sub * sub) % n
    return x3, z3


class ProbeBudget:
    def __init__(self, limit: int = 2048):
        self.limit = limit
        self.used = 0

    def step(self, count: int = 1) -> None:
        self.used += max(1, int(count))
        if self.used > self.limit:
            raise BudgetExceeded(f"Exceeded {self.limit} fair probes")

    def gcd(self, a: int, b: int) -> int:
        """Fair-metered GCD check (1 probe)."""
        self.step(1)
        return math.gcd(a, b)

    def powmod(self, base: int, exp: int, mod: int) -> int:
        """
        Metered modular exponentiation for (p - 1) loop-around resonance.
        Charges 1 probe per 16 bits of exponent.
        """
        exp = int(exp)
        if exp <= 0:
            self.step(1)
            return 1 % mod
        cost = max(1, (exp.bit_length() + 15) // 16)
        self.step(cost)
        return pow(base, exp, mod)

    def lucas_v(self, P: int, k: int, n: int) -> int:
        """
        Metered Lucas sequence V_k(P, 1) mod n for Williams' (p + 1) loop-around resonance.
        Charges 1 probe per 16 bits of k.
        """
        k = int(k)
        if k <= 0:
            self.step(1)
            return 2 % n
        cost = max(1, (k.bit_length() + 15) // 16)
        self.step(cost)
        if k == 1:
            return P % n

        v0 = 2
        v1 = P % n
        P_mod = v1
        for bit_idx in range(k.bit_length() - 1, -1, -1):
            if (k >> bit_idx) & 1:
                v0, v1 = (v0 * v1 - P_mod) % n, (v1 * v1 - 2) % n
            else:
                v0, v1 = (v0 * v0 - 2) % n, (v0 * v1 - P_mod) % n
        return v0

    def ecm_curve(self, sigma: int, n: int) -> tuple[int, int, int]:
        """
        Metered Suyama-Montgomery Elliptic Curve generator (1 probe).
        Creates a twisted clock of order (p + 1 - t) divisible by 12 from integer seed sigma >= 6.
        Returns (X, Z, a24). If curve setup hits a direct factor g, returns (0, g, 0) so gcd(Z, n) catches it!
        """
        self.step(1)
        s = int(sigma)
        u = (s * s - 5) % n
        v = (4 * s) % n
        u3 = pow(u, 3, n)
        den = (16 * u3 * v) % n
        g = math.gcd(den, n)
        if 1 < g < n:
            return 0, g, 0
        if g == n or den == 0:
            return 0, 0, 0
        inv_den = pow(den, -1, n)
        a24 = (pow((v - u) % n, 3, n) * ((3 * u + v) % n) * inv_den) % n
        return u3, pow(v, 3, n), a24

    def ecm_mul(self, x: int, z: int, k: int, a24: int, n: int) -> tuple[int, int]:
        """
        Metered Montgomery-ladder scalar multiplication [k](X : Z) on an elliptic curve mod n.
        When the hidden curve order (p + 1 - t) divides k, Z collapses to 0 (mod p) so gcd(Z, n) spills p!
        Charges 1 probe per 12 bits of scalar k.
        """
        k = int(k)
        if k <= 0 or z == 0:
            self.step(1)
            return x % n, z % n
        cost = max(1, (k.bit_length() + 11) // 12)
        self.step(cost)
        x = x % n
        z = z % n
        if k == 1:
            return x, z
        if k == 2:
            return _mont_dbl(x, z, a24, n)

        r0x, r0z = x, z
        r1x, r1z = _mont_dbl(x, z, a24, n)
        for bit_idx in range(k.bit_length() - 2, -1, -1):
            if (k >> bit_idx) & 1:
                r0x, r0z = _mont_add(r0x, r0z, r1x, r1z, x, z, n)
                r1x, r1z = _mont_dbl(r1x, r1z, a24, n)
            else:
                r1x, r1z = _mont_add(r0x, r0z, r1x, r1z, x, z, n)
                r0x, r0z = _mont_dbl(r0x, r0z, a24, n)
        return r0x, r0z

    def gf2_combine(self, masks: list[int], max_deps: int = 4) -> list[list[int]]:
        """
        Metered GF(2) Bit-Vector Compression Solver (for Quadratic Sieve / Congruence-of-Squares).
        Given compressed parity bitmasks of smooth squares x_i^2 mod n, finds subsets of indices
        whose XOR is 0 (meaning product of squares is a perfect square -> gcd(X - Y, n) decompresses p!).
        Charges 1 probe per 8 bit-vectors.
        """
        cost = max(1, len(masks) // 8)
        self.step(cost)
        basis: dict[int, tuple[int, int]] = {}
        deps: list[list[int]] = []
        for idx, m in enumerate(masks):
            cur = int(m)
            combo = 1 << idx
            while cur:
                piv = cur.bit_length() - 1
                if piv in basis:
                    b_mask, b_combo = basis[piv]
                    cur ^= b_mask
                    combo ^= b_combo
                else:
                    basis[piv] = (cur, combo)
                    break
            else:
                deps.append([i for i in range(idx + 1) if (combo >> i) & 1])
                if len(deps) >= max_deps:
                    break
        return deps
