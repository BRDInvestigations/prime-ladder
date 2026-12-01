import math


class BudgetExceeded(Exception):
    """Raised when a solver exceeds its allowed fair algebraic probe budget."""


class ProbeBudget:
    def __init__(self, limit: int = 256):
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
        Charges 1 probe per 16 bits of exponent so giant exponents cannot hide for free.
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
        When Jacobi(P^2 - 4, p) == -1 and (p + 1) divides k, V_k(P, 1) loops back to 2 (mod p),
        so gcd(V_k - 2, n) reveals prime factor p!
        Charges 1 probe per 16 bits of k (O(log k) binary ladder).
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
