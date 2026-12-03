import math
import random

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


def _build_sqfree_mults(limit: int) -> tuple[int, ...]:
    out = []
    for k in range(1, limit + 1):
        ok = True
        for d in (4, 9, 25, 49, 121, 169, 225):
            if k % d == 0:
                ok = False
                break
        if ok:
            out.append(k)
    return tuple(out)


_KS_PRIMES = tuple(_sieve_primes(151)[1:])
_KS_MULTS = _build_sqfree_mults(255)


class ProbeBudget:
    def __init__(self, limit: int = 2048):
        self.limit = limit
        self.used = 0
        self.last_siqs_stats: dict = {}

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

    def qs_entangle_k(self, n: int, max_k: int = 255) -> tuple[int, float]:
        """Knuth-Schroeppel small-prime entanglement selector up to k<=255 (4 fair probes)."""
        self.step(4)
        lim = max(30, min(255, int(max_k)))
        best_k, best_score = 1, -1e9
        for k in _KS_MULTS:
            if k > lim:
                break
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
        max_blocks: int = 44,
    ) -> int:
        """Single-polynomial Quadratic Sieve + 1-LP + GF(2) (fast for 72b..98b keys)."""
        n = int(n)
        k = max(1, min(255, int(k)))
        fb_bound = max(400, min(16000, int(fb_bound)))
        half_width = max(4000, min(80000, int(half_width)))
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
        logp = [2]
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
                logp.append(int(round(math.log2(p) * 2)))

        fb_len = len(fb)
        if fb_len < 12:
            return 0
        lp_bound = fb[-1] * 64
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

        blk_cost = max(12, min(28, (half_width // 2000) + (fb_len // 50)))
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
            thresh = int(math.log2(max_q) * 2) - int(math.log2(lp_bound) * 2) - 5

            if _np is not None:
                sieve = _np.zeros(size, dtype=_np.uint8)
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
                    if p * p > rem:
                        break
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

    def siqs_compress_factor(
        self,
        n: int,
        k: int = 1,
        fb_bound: int = 5500,
        half_width: int = 32768,
        max_polys: int = 140,
        lp_mult: int = 80,
    ) -> int:
        """
        Self-Initializing Multiple Polynomial Quadratic Sieve (SIQS) with Gray-code switching,
        1-Large-Prime Twin Entanglement, and incremental GF(2) Uncompression.
        Keeps residues ~500x smaller than single-poly QS so 104b..130b+ balanced keys collapse cleanly.
        """
        n = int(n)
        k = max(1, min(255, int(k)))
        fb_bound = max(1200, min(28000, int(fb_bound)))
        half_width = max(12000, min(90000, int(half_width)))
        lp_mult = max(32, min(160, int(lp_mult)))
        if self.limit - self.used < 56:
            return 0
        self.step(28)
        kn = k * n
        s0 = math.isqrt(kn)
        if s0 * s0 == kn:
            g = math.gcd(s0, n)
            return g if 1 < g < n else 0

        fb = [2]
        roots = [kn & 1]
        logp = [2]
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
                logp.append(int(round(math.log2(p) * 2)))

        fb_len = len(fb)
        if fb_len < 24:
            return 0
        lp_bound = fb[-1] * lp_mult
        target_a = max(1200, math.isqrt(2 * kn) // half_width)
        s_cnt = max(3, min(7, int(round(math.log(max(2, target_a)) / math.log(1500.0)))))
        q_target = max(100, int(round(target_a ** (1.0 / s_cnt))))
        q_cands = [i for i in range(1, fb_len) if max(100, q_target // 3) <= fb[i] <= min(fb[-1], q_target * 3)]
        if len(q_cands) < s_cnt + 4:
            q_cands = list(range(max(1, fb_len // 3), fb_len))
        if len(q_cands) < s_cnt:
            return 0

        basis: dict[int, tuple[int, int]] = {}
        rels_x: list[int] = []
        rels_exps: list[dict[int, int]] = []
        partials: dict[int, tuple[int, dict[int, int], int]] = {}
        rng = random.Random(n & 0xFFFFFFFF)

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

        size = 2 * half_width
        sieve_start = 1
        small_comp = 0
        while sieve_start < fb_len and fb[sieve_start] < 23:
            small_comp += logp[sieve_start]
            sieve_start += 1
        est_max_q = max(2, (half_width * s0 * 7) // 10)
        thresh = int(math.log2(est_max_q) * 2) - int(math.log2(lp_bound) * 2) - max(4, small_comp // 2) - 4

        poly_cost = max(10, min(22, (half_width // 4500) + (fb_len // 110)))
        polys_done = 0
        full_cnt = 0
        lp_cnt = 0
        used_a: set[tuple[int, ...]] = set()
        fb_last = fb[-1]

        while polys_done < max_polys and (self.used + poly_cost + 2) <= self.limit:
            best_pick = None
            best_err = 1e99
            for _ in range(16):
                pick = tuple(sorted(rng.sample(q_cands, s_cnt)))
                if pick in used_a:
                    continue
                a_val = 1
                for pi in pick:
                    a_val *= fb[pi]
                err = abs(math.log(a_val / target_a))
                if err < best_err:
                    best_err = err
                    best_pick = (pick, a_val)
            if best_pick is None:
                break
            pick, a_val = best_pick
            used_a.add(pick)
            pick_set = set(pick)

            b_list: list[int] = []
            for pi in pick:
                q = fb[pi]
                a_over_q = a_val // q
                gamma = (roots[pi] * pow(a_over_q % q, -1, q)) % q
                if gamma > (q >> 1):
                    gamma = q - gamma
                b_list.append(a_over_q * gamma)

            b0 = sum(b_list)
            sol1 = [0] * fb_len
            sol2 = [0] * fb_len
            b_ainv2 = [[0] * fb_len for _ in range(s_cnt)]
            for pi in range(sieve_start, fb_len):
                if pi in pick_set:
                    continue
                p = fb[pi]
                ai = pow(a_val % p, -1, p)
                rp = roots[pi]
                sol1[pi] = ((rp - b0) * ai + half_width) % p
                sol2[pi] = ((-rp - b0) * ai + half_width) % p
                for j in range(s_cnt):
                    b_ainv2[j][pi] = (2 * b_list[j] * ai) % p

            b_cur = b0
            n_sub = 1 << (s_cnt - 1)
            base_mask = 0
            for pi in pick:
                base_mask ^= 1 << (pi + 1)

            for g_idx in range(n_sub):
                if polys_done >= max_polys or (self.used + poly_cost + 2) > self.limit:
                    break
                self.step(poly_cost)
                polys_done += 1

                if _np is not None:
                    sieve = _np.zeros(size, dtype=_np.uint8)
                    for pi in range(sieve_start, fb_len):
                        if pi in pick_set:
                            continue
                        p = fb[pi]
                        lp_v = logp[pi]
                        s1 = sol1[pi]
                        s2 = sol2[pi]
                        sieve[s1::p] += lp_v
                        if s2 != s1:
                            sieve[s2::p] += lp_v
                    hits = _np.flatnonzero(sieve >= thresh).tolist()
                else:
                    sieve_py = [0] * size
                    for pi in range(sieve_start, fb_len):
                        if pi in pick_set:
                            continue
                        p = fb[pi]
                        lp_v = logp[pi]
                        s1 = sol1[pi]
                        s2 = sol2[pi]
                        for pos in range(s1, size, p):
                            sieve_py[pos] += lp_v
                        if s2 != s1:
                            for pos in range(s2, size, p):
                                sieve_py[pos] += lp_v
                    hits = [pos for pos, val in enumerate(sieve_py) if val >= thresh]

                c_cur = (b_cur * b_cur - kn) // a_val
                for pos in hits:
                    x = pos - half_width
                    q_val = a_val * x * x + 2 * b_cur * x + c_cur
                    if q_val == 0:
                        continue
                    exp_map = {pi: 1 for pi in pick}
                    mask = base_mask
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
                            mask ^= 2
                    for pi in range(1, fb_len):
                        p = fb[pi]
                        if p * p > rem:
                            break
                        if rem % p == 0:
                            cnt = 0
                            while rem % p == 0:
                                rem //= p
                                cnt += 1
                            exp_map[pi] = exp_map.get(pi, 0) + cnt
                            if cnt & 1:
                                mask ^= 1 << (pi + 1)
                            if rem == 1:
                                break
                    if rem == 1:
                        full_cnt += 1
                        hit = _try_add((a_val * x + b_cur) % n, exp_map, mask)
                        if hit:
                            self.last_siqs_stats = {
                                "polys": polys_done, "full": full_cnt, "lp": lp_cnt,
                                "fb": fb_len, "yield": round((full_cnt + lp_cnt) / max(1, polys_done), 2),
                            }
                            return hit
                    elif rem <= lp_bound:
                        axb = (a_val * x + b_cur) % n
                        if rem <= fb_last:
                            rem_idx = None
                            lo_i, hi_i = 0, fb_len - 1
                            while lo_i <= hi_i:
                                mid_i = (lo_i + hi_i) >> 1
                                mv = fb[mid_i]
                                if mv == rem:
                                    rem_idx = mid_i
                                    break
                                if mv < rem:
                                    lo_i = mid_i + 1
                                else:
                                    hi_i = mid_i - 1
                            if rem_idx is not None:
                                exp_map[rem_idx] = exp_map.get(rem_idx, 0) + 1
                                mask ^= 1 << (rem_idx + 1)
                                full_cnt += 1
                                hit = _try_add(axb, exp_map, mask)
                                if hit:
                                    self.last_siqs_stats = {
                                        "polys": polys_done, "full": full_cnt, "lp": lp_cnt,
                                        "fb": fb_len, "yield": round((full_cnt + lp_cnt) / max(1, polys_done), 2),
                                    }
                                    return hit
                                continue
                        if rem in partials:
                            lp_cnt += 1
                            px, pmap, pmask = partials[rem]
                            comb_map = dict(exp_map)
                            for ki, vi in pmap.items():
                                comb_map[ki] = comb_map.get(ki, 0) + vi
                            comb_map[-rem] = comb_map.get(-rem, 0) + 2
                            hit = _try_add((axb * px) % n, comb_map, mask ^ pmask)
                            if hit:
                                self.last_siqs_stats = {
                                    "polys": polys_done, "full": full_cnt, "lp": lp_cnt,
                                    "fb": fb_len, "yield": round((full_cnt + lp_cnt) / max(1, polys_done), 2),
                                }
                                return hit
                        else:
                            partials[rem] = (axb, exp_map, mask)

                if g_idx + 1 < n_sub:
                    v = 1
                    t_g = g_idx + 1
                    while (t_g & 1) == 0:
                        t_g >>= 1
                        v += 1
                    bv = b_ainv2[v]
                    if ((g_idx + 1) >> v) & 1:
                        b_cur += 2 * b_list[v]
                        for pi in range(sieve_start, fb_len):
                            if pi in pick_set:
                                continue
                            p = fb[pi]
                            sol1[pi] = (sol1[pi] - bv[pi]) % p
                            sol2[pi] = (sol2[pi] - bv[pi]) % p
                    else:
                        b_cur -= 2 * b_list[v]
                        for pi in range(sieve_start, fb_len):
                            if pi in pick_set:
                                continue
                            p = fb[pi]
                            sol1[pi] = (sol1[pi] + bv[pi]) % p
                            sol2[pi] = (sol2[pi] + bv[pi]) % p

        self.last_siqs_stats = {
            "polys": polys_done, "full": full_cnt, "lp": lp_cnt,
            "fb": fb_len, "yield": round((full_cnt + lp_cnt) / max(1, polys_done), 2),
        }
        return 0
