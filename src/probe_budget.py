import math

try:
    import numpy as _np
except Exception:
    _np = None


class BudgetExceeded(Exception):
    pass


def _mont_dbl(x: int, z: int, a24: int, n: int) -> tuple[int, int]:
    t1 = (x + z) % n
    t2 = (x - z) % n
    aa = (t1 * t1) % n
    bb = (t2 * t2) % n
    diff = (aa - bb) % n
    x2 = (aa * bb) % n
    z2 = (diff * (bb + a24 * diff)) % n
    return x2, z2


def _mont_add(x1: int, z1: int, x2: int, z2: int, xd: int, zd: int, n: int) -> tuple[int, int]:
    u = ((x1 - z1) * (x2 + z2)) % n
    v = ((x1 + z1) * (x2 - z2)) % n
    add = (u + v) % n
    sub = (u - v) % n
    x3 = (zd * add * add) % n
    z3 = (xd * sub * sub) % n
    return x3, z3


def _sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    flags = bytearray(b"\x01") * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            flags[i * i : limit + 1 : i] = b"\x00" * (((limit - i * i) // i) + 1)
    return [i for i, v in enumerate(flags) if v]


def _tonelli_shanks(n: int, p: int) -> int:
    n %= p
    if n == 0 or p == 2:
        return n
    if (p & 3) == 3:
        return pow(n, (p + 1) >> 2, p)
    q, s = p - 1, 0
    while (q & 1) == 0:
        q >>= 1
        s += 1
    z = 2
    while pow(z, (p - 1) >> 1, p) != p - 1:
        z += 1
    m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) >> 1, p)
    while t != 1:
        i, tt = 1, (t * t) % p
        while tt != 1:
            tt = (tt * tt) % p
            i += 1
        b = pow(c, 1 << (m - i - 1), p)
        m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
    return r


_KS_PRIMES = tuple(_sieve_primes(113)[1:])
_KS_MULTS = (
    1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23, 26, 29, 30, 31,
    33, 34, 35, 37, 38, 39, 41, 42, 43, 46, 47, 51, 53, 55, 57, 58, 59, 61,
    62, 65, 66, 67, 69, 70, 71, 73, 74, 77, 78, 79, 82, 83, 85, 86, 87, 89,
    91, 93, 94, 95, 97, 101, 102, 103, 105,
)


class ProbeBudget:
    def __init__(self, limit: int = 2048):
        self.limit = limit
        self.used = 0

    def step(self, count: int = 1) -> None:
        self.used += max(1, int(count))
        if self.used > self.limit:
            raise BudgetExceeded(f"Exceeded {self.limit} fair probes")

    def gcd(self, a: int, b: int) -> int:
        self.step(1)
        return math.gcd(a, b)

    def powmod(self, base: int, exp: int, mod: int) -> int:
        exp = int(exp)
        if exp <= 0:
            self.step(1)
            return 1 % mod
        cost = max(1, (exp.bit_length() + 15) // 16)
        self.step(cost)
        return pow(base, exp, mod)

    def lucas_v(self, P: int, k: int, n: int) -> int:
        k = int(k)
        if k <= 0:
            self.step(1)
            return 2 % n
        cost = max(1, (k.bit_length() + 15) // 16)
        self.step(cost)
        if k == 1:
            return P % n
        v0, v1 = 2, P % n
        P_mod = v1
        for bit_idx in range(k.bit_length() - 1, -1, -1):
            if (k >> bit_idx) & 1:
                v0, v1 = (v0 * v1 - P_mod) % n, (v1 * v1 - 2) % n
            else:
                v0, v1 = (v0 * v0 - 2) % n, (v0 * v1 - P_mod) % n
        return v0

    def ecm_curve(self, sigma: int, n: int) -> tuple[int, int, int]:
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
        k = int(k)
        if k <= 0 or z == 0:
            self.step(1)
            return x % n, z % n
        cost = max(1, (k.bit_length() + 11) // 12)
        self.step(cost)
        x, z = x % n, z % n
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

    def qs_entangle_k(self, n: int) -> tuple[int, float]:
        """Knuth-Schroeppel public small-prime entanglement selector (4 fair probes)."""
        self.step(4)
        best_k, best_score = 1, -1e9
        for k in _KS_MULTS:
            kn = k * n
            score = -0.5 * math.log(k)
            m8 = kn & 7
            if m8 == 1:
                score += 1.386294
            elif m8 == 5:
                score += 0.693147
            elif m8 in (3, 7):
                score += 0.346574
            for p in _KS_PRIMES:
                r = kn % p
                if r == 0:
                    score += math.log(p) / p
                elif pow(r, (p - 1) >> 1, p) == 1:
                    score += (2.0 * math.log(p)) / p
            if score > best_score:
                best_score, best_k = score, k
        return best_k, round(best_score, 4)

    def qs_compress_factor(
        self,
        n: int,
        k: int = 1,
        fb_bound: int = 1600,
        half_width: int = 22000,
        max_blocks: int = 36,
    ) -> int:
        """
        Fairly-metered Quadratic Sieve Compression + 1-Large-Prime Twin Entanglement + GF(2) Uncompression.
        Charges 24 setup probes + fair per-block probes (stops cleanly before exceeding budget.limit).
        """
        n = int(n)
        k = max(1, min(105, int(k)))
        fb_bound = max(400, min(6000, int(fb_bound)))
        half_width = max(4000, min(60000, int(half_width)))
        if self.limit - self.used < 48:
            return 0
        self.step(24)
        kn = k * n
        s0 = math.isqrt(kn)
        if s0 * s0 == kn:
            g = math.gcd(s0, n)
            return g if 1 < g < n else 0

        fb = [2]
        roots = [kn & 1]
        logp = [4]
        for p in _sieve_primes(fb_bound)[1:]:
            r = kn % p
            if r == 0:
                g = math.gcd(p, n)
                if 1 < g < n:
                    return g
                continue
            if pow(r, (p - 1) >> 1, p) == 1:
                fb.append(p)
                roots.append(_tonelli_shanks(r, p))
                logp.append(int(round(math.log2(p) * 4)))

        fb_len = len(fb)
        if fb_len < 12:
            return 0
        lp_bound = fb[-1] * 60
        basis: dict[int, tuple[int, int]] = {}
        rels_x: list[int] = []
        rels_exps: list[dict[int, int]] = []
        partials: dict[int, tuple[int, dict[int, int], int]] = {}

        def _try_add(x_val: int, exp_map: dict[int, int], mask: int) -> int:
            idx = len(rels_x)
            rels_x.append(x_val % n)
            rels_exps.append(exp_map)
            cur, combo = mask, 1 << idx
            while cur:
                piv = cur.bit_length() - 1
                if piv in basis:
                    bm, bc = basis[piv]
                    cur ^= bm
                    combo ^= bc
                else:
                    basis[piv] = (cur, combo)
                    return 0
            x_prod = 1
            tot: dict[int, int] = {}
            tmp = combo
            while tmp:
                lsb = tmp & -tmp
                ri = lsb.bit_length() - 1
                tmp ^= lsb
                x_prod = (x_prod * rels_x[ri]) % n
                for pi, cnt in rels_exps[ri].items():
                    tot[pi] = tot.get(pi, 0) + cnt
            y_prod = 1
            for pi, cnt in tot.items():
                if cnt >= 2:
                    if pi >= 0:
                        y_prod = (y_prod * pow(fb[pi], cnt >> 1, n)) % n
                    elif pi < -1:
                        y_prod = (y_prod * pow(-pi, cnt >> 1, n)) % n
            for diff in ((x_prod - y_prod) % n, (x_prod + y_prod) % n):
                g = math.gcd(diff, n)
                if 1 < g < n:
                    return g
            return 0

        blk_cost = max(12, min(28, (half_width // 1800) + (fb_len // 45)))
        for blk in range(max_blocks):
            if self.used + blk_cost + 2 > self.limit:
                break
            self.step(blk_cost)
            if blk == 0:
                lo, hi = s0 - half_width, s0 + half_width
            elif blk & 1:
                st = (blk + 1) >> 1
                lo, hi = s0 + (2 * st - 1) * half_width, s0 + (2 * st + 1) * half_width
            else:
                st = blk >> 1
                lo, hi = s0 - (2 * st + 1) * half_width, s0 - (2 * st - 1) * half_width

            size = hi - lo
            max_q = max(abs(lo * lo - kn), abs(hi * hi - kn), 2)
            thresh = int(math.log2(max_q) * 4) - int(math.log2(lp_bound) * 4) - 8

            if _np is not None:
                sieve = _np.zeros(size, dtype=_np.uint16)
                for p_idx in range(1, fb_len):
                    p = fb[p_idx]
                    rt = roots[p_idx]
                    lp_v = logp[p_idx]
                    s1 = (rt - lo) % p
                    s2 = (-rt - lo) % p
                    sieve[s1::p] += lp_v
                    if s2 != s1:
                        sieve[s2::p] += lp_v
                hit_positions = _np.flatnonzero(sieve >= thresh).tolist()
            else:
                sieve_py = [0] * size
                for p_idx in range(1, fb_len):
                    p = fb[p_idx]
                    rt = roots[p_idx]
                    lp_v = logp[p_idx]
                    s1 = (rt - lo) % p
                    s2 = (-rt - lo) % p
                    for pos in range(s1, size, p):
                        sieve_py[pos] += lp_v
                    if s2 != s1:
                        for pos in range(s2, size, p):
                            sieve_py[pos] += lp_v
                hit_positions = [pos for pos, val in enumerate(sieve_py) if val >= thresh]

            for pos in hit_positions:
                x = lo + pos
                q_val = x * x - kn
                if q_val == 0:
                    continue
                exp_map: dict[int, int] = {}
                mask = 0
                if q_val < 0:
                    q_val = -q_val
                    mask |= 1
                rem = q_val
                c2 = 0
                while (rem & 1) == 0:
                    rem >>= 1
                    c2 += 1
                if c2:
                    exp_map[0] = c2
                    if c2 & 1:
                        mask |= 2
                for p_idx in range(1, fb_len):
                    p = fb[p_idx]
                    if rem % p == 0:
                        cnt = 0
                        while rem % p == 0:
                            rem //= p
                            cnt += 1
                        exp_map[p_idx] = cnt
                        if cnt & 1:
                            mask |= 1 << (p_idx + 1)
                        if rem == 1:
                            break
                if rem == 1:
                    hit = _try_add(x, exp_map, mask)
                    if hit:
                        return hit
                elif rem <= lp_bound:
                    if rem in partials:
                        px, pmap, pmask = partials[rem]
                        comb_map = dict(exp_map)
                        for ki, vi in pmap.items():
                            comb_map[ki] = comb_map.get(ki, 0) + vi
                        comb_map[-rem] = comb_map.get(-rem, 0) + 2
                        hit = _try_add((x * px) % n, comb_map, mask ^ pmask)
                        if hit:
                            return hit
                    else:
                        partials[rem] = (x % n, exp_map, mask)
        return 0
