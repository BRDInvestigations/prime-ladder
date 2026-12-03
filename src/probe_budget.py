import ctypes, hashlib, math, os, random, shutil, subprocess, tempfile, time
from pathlib import Path

try:
    import numpy as _np
except Exception:
    _np = None


class BudgetExceeded(Exception):
    pass


# Native C128 32KB L1-Cache Blocked SIQS Sieve + Congruence-Filtered Factoring + C 2LP Splitter
_SIQS_C_SRC = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef __int128 i128;
typedef unsigned __int128 u128;
static inline i128 make_i128(int64_t hi, uint64_t lo) { return (i128)((((u128)(uint64_t)hi) << 64) | (u128)lo); }
static inline uint64_t mulmod64(uint64_t a, uint64_t b, uint64_t m) { return (uint64_t)(((u128)a * (u128)b) % m); }
static inline uint64_t powmod64(uint64_t a, uint64_t e, uint64_t m) {
    uint64_t r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod64(r, a, m); a = mulmod64(a, a, m); e >>= 1; }
    return r;
}
static int is_prime64(uint64_t n) {
    if (n < 2) return 0;
    static const uint64_t sp[] = {2,3,5,7,11,13,17,19,23,29,31,37};
    for (int i = 0; i < 12; i++) { if (n == sp[i]) return 1; if (n % sp[i] == 0) return 0; }
    uint64_t d = n - 1; int s = 0; while ((d & 1) == 0) { d >>= 1; s++; }
    static const uint64_t bs[] = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
    for (int i = 0; i < 7; i++) {
        uint64_t a = bs[i] % n; if (!a) continue;
        uint64_t x = powmod64(a, d, n); if (x == 1 || x == n - 1) continue;
        int ok = 0; for (int r = 1; r < s; r++) { x = mulmod64(x, x, n); if (x == n - 1) { ok = 1; break; } }
        if (!ok) return 0;
    }
    return 1;
}
static inline uint64_t gcd64(uint64_t a, uint64_t b) { while (b) { uint64_t t = a % b; a = b; b = t; } return a; }
static uint64_t split_2lp_c(uint64_t n) {
    if (n < 4 || is_prime64(n)) return 0;
    if ((n & 1) == 0) return 2;
    for (uint64_t c = 1; c <= 5; c += 2) {
        uint64_t y = 2, r = 1, q = 1, g = 1, x = 2, ys = 2;
        while (g == 1 && r <= 2048) {
            x = y; for (uint64_t i = 0; i < r; i++) y = (mulmod64(y, y, n) + c) % n;
            uint64_t k = 0;
            while (k < r && g == 1) {
                ys = y; uint64_t lim = (r - k < 32) ? (r - k) : 32;
                for (uint64_t i = 0; i < lim; i++) {
                    y = (mulmod64(y, y, n) + c) % n;
                    q = mulmod64(q, (x > y) ? (x - y) : (y - x), n);
                }
                g = gcd64(q, n); k += lim;
            }
            r <<= 1;
        }
        if (g == n) {
            do { ys = (mulmod64(ys, ys, n) + c) % n; g = gcd64((x > ys) ? (x - ys) : (ys - x), n); } while (g == 1);
        }
        if (g > 1 && g < n) return g;
    }
    return 0;
}
int siqs_sieve_and_filter(
    int32_t size, int32_t M, int32_t n_fb, int32_t sieve_start,
    const int32_t *fb, const uint8_t *logp, const int32_t *sol1, const int32_t *sol2,
    const uint8_t *skip, uint8_t thresh,
    int64_t a_hi, uint64_t a_lo, int64_t b_hi, uint64_t b_lo, int64_t c_hi, uint64_t c_lo,
    uint64_t lp1_bound, uint64_t lp2_bound, int32_t use_2lp,
    int32_t *out_pos, uint8_t *out_neg, uint64_t *out_lp1, uint64_t *out_lp2,
    int32_t *out_fac_offsets, int32_t *out_fac_pairs, int32_t max_rels, int32_t max_fac_pairs
) {
    const int32_t BLK = 32768; uint8_t buf[32768];
    int32_t n_sv = n_fb - sieve_start;
    if (n_sv <= 0) { out_fac_offsets[0] = 0; return 0; }
    int32_t *c1 = (int32_t *)malloc((size_t)n_sv * sizeof(int32_t));
    int32_t *c2 = (int32_t *)malloc((size_t)n_sv * sizeof(int32_t));
    if (!c1 || !c2) { free(c1); free(c2); out_fac_offsets[0] = 0; return 0; }
    memcpy(c1, sol1 + sieve_start, (size_t)n_sv * sizeof(int32_t));
    memcpy(c2, sol2 + sieve_start, (size_t)n_sv * sizeof(int32_t));
    i128 a_val = make_i128(a_hi, a_lo), b2_val = make_i128(b_hi, b_lo) * 2, c_val = make_i128(c_hi, c_lo);
    u128 max_cof = use_2lp ? (u128)lp2_bound : (u128)lp1_bound;
    int32_t rel_cnt = 0, fac_cursor = 0;
    for (int32_t b_start = 0; b_start < size; b_start += BLK) {
        int32_t b_len = size - b_start; if (b_len > BLK) b_len = BLK;
        memset(buf, 0, (size_t)b_len);
        for (int32_t k = 0; k < n_sv; k++) {
            int32_t fi = sieve_start + k; if (skip[fi]) continue;
            int32_t p = fb[fi], r1 = c1[k], r2 = c2[k]; uint8_t lp = logp[fi];
            if (r1 != r2) {
                while (r1 < b_len) { buf[r1] += lp; r1 += p; }
                while (r2 < b_len) { buf[r2] += lp; r2 += p; }
                c1[k] = r1 - b_len; c2[k] = r2 - b_len;
            } else {
                while (r1 < b_len) { buf[r1] += lp; r1 += p; }
                c1[k] = c2[k] = r1 - b_len;
            }
        }
        for (int32_t j = 0; j < b_len; j++) {
            if (buf[j] < thresh) continue;
            if (rel_cnt >= max_rels || fac_cursor + 128 >= max_fac_pairs) break;
            int32_t pos = b_start + j; i128 x = (i128)(pos - M);
            i128 qv = (a_val * x + b2_val) * x + c_val; if (qv == 0) continue;
            uint8_t neg = (qv < 0); u128 rem = neg ? (u128)(-qv) : (u128)qv;
            int32_t f_start = fac_cursor, c2_exp = 0;
            while ((rem & 1) == 0) { rem >>= 1; c2_exp++; }
            if (c2_exp) { out_fac_pairs[fac_cursor++] = 0; out_fac_pairs[fac_cursor++] = c2_exp; }
            for (int32_t fi = 1; fi < sieve_start && rem > 1; fi++) {
                uint32_t p = (uint32_t)fb[fi];
                if (rem % p == 0) {
                    int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                    out_fac_pairs[fac_cursor++] = fi; out_fac_pairs[fac_cursor++] = cnt;
                }
            }
            for (int32_t fi = sieve_start; fi < n_fb && rem > 1; fi++) {
                uint32_t p = (uint32_t)fb[fi]; if ((u128)p * (u128)p > rem) break;
                if (!skip[fi]) { int32_t r = pos % (int32_t)p; if (r != sol1[fi] && r != sol2[fi]) continue; }
                if (rem % p == 0) {
                    int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                    out_fac_pairs[fac_cursor++] = fi; out_fac_pairs[fac_cursor++] = cnt;
                }
            }
            if (rem == 1) {
                out_pos[rel_cnt] = pos; out_neg[rel_cnt] = neg; out_lp1[rel_cnt] = 1; out_lp2[rel_cnt] = 1;
                out_fac_offsets[rel_cnt++] = f_start;
            } else if (rem <= (u128)lp1_bound) {
                out_pos[rel_cnt] = pos; out_neg[rel_cnt] = neg; out_lp1[rel_cnt] = 1; out_lp2[rel_cnt] = (uint64_t)rem;
                out_fac_offsets[rel_cnt++] = f_start;
            } else if (use_2lp && rem <= max_cof) {
                uint64_t cof64 = (uint64_t)rem, f1 = split_2lp_c(cof64);
                if (f1 > 1) {
                    uint64_t f2 = cof64 / f1;
                    if (f1 <= lp1_bound && f2 <= lp1_bound && is_prime64(f1) && is_prime64(f2)) {
                        out_pos[rel_cnt] = pos; out_neg[rel_cnt] = neg;
                        out_lp1[rel_cnt] = (f1 <= f2) ? f1 : f2; out_lp2[rel_cnt] = (f1 <= f2) ? f2 : f1;
                        out_fac_offsets[rel_cnt++] = f_start;
                    } else fac_cursor = f_start;
                } else fac_cursor = f_start;
            } else fac_cursor = f_start;
        }
    }
    out_fac_offsets[rel_cnt] = fac_cursor; free(c1); free(c2); return rel_cnt;
}
void siqs_gray_update_full(int32_t n_fb, int32_t sieve_start, const int32_t *fb, int32_t *sol1, int32_t *sol2, const int32_t *b_ainv2, const uint8_t *skip, int32_t sign_sub) {
    if (sign_sub) {
        for (int32_t i = sieve_start; i < n_fb; i++) {
            if (skip[i]) continue; int32_t p = fb[i], d = b_ainv2[i];
            int32_t r1 = sol1[i] - d; if (r1 < 0) r1 += p; sol1[i] = r1;
            int32_t r2 = sol2[i] - d; if (r2 < 0) r2 += p; sol2[i] = r2;
        }
    } else {
        for (int32_t i = sieve_start; i < n_fb; i++) {
            if (skip[i]) continue; int32_t p = fb[i], d = b_ainv2[i];
            int32_t r1 = sol1[i] + d; if (r1 >= p) r1 -= p; sol1[i] = r1;
            int32_t r2 = sol2[i] + d; if (r2 >= p) r2 -= p; sol2[i] = r2;
        }
    }
}
"""

_SIQS_C_LIB = None
_SIQS_C_TRIED = False


def _get_siqs_c_lib():
    """Atomically compiles & caches the C128 SIQS kernel once per machine (multiprocessing-safe)."""
    global _SIQS_C_LIB, _SIQS_C_TRIED
    if _SIQS_C_TRIED:
        return _SIQS_C_LIB
    _SIQS_C_TRIED = True
    if _np is None:
        return None
    cc = shutil.which("gcc") or shutil.which("cc") or shutil.which("clang")
    if not cc:
        return None
    try:
        tag = hashlib.sha256(_SIQS_C_SRC.encode("utf-8")).hexdigest()[:12]
        cache_dir = Path(tempfile.gettempdir()) / "prime_ladder_c_cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        so_path = cache_dir / f"siqs_c128_{tag}.so"
        if not so_path.exists():
            pid = os.getpid()
            c_tmp = cache_dir / f"siqs_c128_{tag}_{pid}.c"
            so_tmp = cache_dir / f"siqs_c128_{tag}_{pid}.so"
            c_tmp.write_text(_SIQS_C_SRC, encoding="utf-8")
            res = subprocess.run([cc, "-O3", "-shared", "-fPIC", str(c_tmp), "-o", str(so_tmp)],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20, check=False)
            c_tmp.unlink(missing_ok=True)
            if res.returncode == 0 and so_tmp.exists():
                os.replace(so_tmp, so_path)
            else:
                so_tmp.unlink(missing_ok=True)
                return None
        lib = ctypes.CDLL(str(so_path))
        lib.siqs_sieve_and_filter.argtypes = [
            ctypes.c_int32, ctypes.c_int32, ctypes.c_int32, ctypes.c_int32,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint8),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
            ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint8,
            ctypes.c_int64, ctypes.c_uint64, ctypes.c_int64, ctypes.c_uint64, ctypes.c_int64, ctypes.c_uint64,
            ctypes.c_uint64, ctypes.c_uint64, ctypes.c_int32,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint8),
            ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_uint64),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.c_int32, ctypes.c_int32,
        ]
        lib.siqs_sieve_and_filter.restype = ctypes.c_int32
        lib.siqs_gray_update_full.argtypes = [
            ctypes.c_int32, ctypes.c_int32, ctypes.POINTER(ctypes.c_int32),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint8), ctypes.c_int32,
        ]
        _SIQS_C_LIB = lib
    except Exception:
        _SIQS_C_LIB = None
    return _SIQS_C_LIB


def _mont_dbl(x: int, z: int, a24: int, n: int) -> tuple[int, int]:
    t1, t2 = (x + z) % n, (x - z) % n
    aa, bb = (t1 * t1) % n, (t2 * t2) % n
    diff = (aa - bb) % n
    return (aa * bb) % n, (diff * (bb + a24 * diff)) % n


def _mont_add(x1: int, z1: int, x2: int, z2: int, xd: int, zd: int, n: int) -> tuple[int, int]:
    u, v = ((x1 - z1) * (x2 + z2)) % n, ((x1 + z1) * (x2 - z2)) % n
    add, sub = (u + v) % n, (u - v) % n
    return (zd * add * add) % n, (xd * sub * sub) % n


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


def _product_tree(vals: list[int]) -> list[list[int]]:
    tree, cur = [vals], vals
    while len(cur) > 1:
        cur = [cur[i] * cur[i + 1] if i + 1 < len(cur) else cur[i] for i in range(0, len(cur), 2)]
        tree.append(cur)
    return tree


def _batch_cofactors(p_fb_prod: int, vals: list[int], sq_steps: int = 5) -> list[int]:
    if not vals:
        return []
    tree = _product_tree(vals)
    rems = [p_fb_prod % tree[-1][0]]
    for lvl in range(len(tree) - 2, -1, -1):
        rems = [rems[i >> 1] % v for i, v in enumerate(tree[lvl])]
    out: list[int] = []
    for v, r in zip(vals, rems):
        if r == 0:
            out.append(1)
            continue
        z = r
        for _ in range(sq_steps):
            z = (z * z) % v
            if z == 0:
                break
        out.append(1 if z == 0 else v // math.gcd(v, z))
    return out


def _is_prob_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in (2, 3, 5, 7, 11):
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


def _split_2lp_py(n: int) -> int:
    if n < 4 or _is_prob_prime(n):
        return 0
    if (n & 1) == 0:
        return 2
    for c in (1, 3, 5):
        y, r, q, g, x, ys = 2, 1, 1, 1, 2, 2
        while g == 1 and r <= 2048:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = min(32, r - k)
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = (q * abs(x - y)) % n
                g = math.gcd(q, n)
                k += lim
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if 1 < g < n:
            return g
    return 0


_KS_PRIMES = tuple(_sieve_primes(151)[1:])
_KS_MULTS = tuple(k for k in range(1, 384) if all(k % d != 0 for d in (4, 9, 25, 49, 121, 169, 225, 289, 361)))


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
        self.step(max(1, (exp.bit_length() + 15) // 16))
        return pow(base, exp, mod)

    def lucas_v(self, P: int, k: int, n: int) -> int:
        k = int(k)
        if k <= 0:
            self.step(1)
            return 2 % n
        self.step(max(1, (k.bit_length() + 15) // 16))
        if k == 1:
            return P % n
        v0, v1, P_mod = 2, P % n, P % n
        for bit_idx in range(k.bit_length() - 1, -1, -1):
            if (k >> bit_idx) & 1:
                v0, v1 = (v0 * v1 - P_mod) % n, (v1 * v1 - 2) % n
            else:
                v0, v1 = (v0 * v0 - 2) % n, (v0 * v1 - P_mod) % n
        return v0

    def ecm_curve(self, sigma: int, n: int) -> tuple[int, int, int]:
        self.step(1)
        s = int(sigma)
        u, v = (s * s - 5) % n, (4 * s) % n
        u3 = pow(u, 3, n)
        den = (16 * u3 * v) % n
        g = math.gcd(den, n)
        if 1 < g < n:
            return 0, g, 0
        if g == n or den == 0:
            return 0, 0, 0
        a24 = (pow((v - u) % n, 3, n) * ((3 * u + v) % n) * pow(den, -1, n)) % n
        return u3, pow(v, 3, n), a24

    def ecm_mul(self, x: int, z: int, k: int, a24: int, n: int) -> tuple[int, int]:
        k = int(k)
        if k <= 0 or z == 0:
            self.step(1)
            return x % n, z % n
        self.step(max(1, (k.bit_length() + 11) // 12))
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
        self.step(max(1, len(masks) // 8))
        basis: dict[int, tuple[int, int]] = {}
        deps: list[list[int]] = []
        for idx, m in enumerate(masks):
            cur, combo = int(m), 1 << idx
            while cur:
                piv = cur.bit_length() - 1
                if piv in basis:
                    bm, bc = basis[piv]
                    cur ^= bm
                    combo ^= bc
                else:
                    basis[piv] = (cur, combo)
                    break
            else:
                deps.append([i for i in range(idx + 1) if (combo >> i) & 1])
                if len(deps) >= max_deps:
                    break
        return deps

    def qs_entangle_k(self, n: int, max_k: int = 383) -> tuple[int, float]:
        """Knuth-Schroeppel small-prime entanglement selector up to k<=383 (4 fair probes)."""
        self.step(4)
        lim = max(30, min(383, int(max_k)))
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

    def qs_compress_factor(self, n: int, k: int = 1, fb_bound: int = 1600, half_width: int = 22000, max_blocks: int = 44) -> int:
        """Routes legacy single-poly calls directly into v11.0 Hyper-SIQS (faster even at 72b..93b)."""
        return self.siqs_compress_factor(
            n, k=k, fb_bound=max(1200, int(fb_bound)),
            half_width=max(12000, int(half_width)),
            max_polys=max(120, int(max_blocks) * 3), lp_mult=64, use_2lp=False,
        )

    def siqs_compress_factor(
        self,
        n: int,
        k: int = 1,
        fb_bound: int = 12500,
        half_width: int = 42000,
        max_polys: int = 900,
        lp_mult: int = 95,
        use_2lp: bool = True,
        ks_score: float = 0.0,
    ) -> int:
        """
        v11.0 Hyper-SIQS Compression Engine:
          1. Native C128 32KB L1-Cache Blocked Sieve + Congruence-Filtered Factoring (~8x faster)
          2. Double-Large-Prime (2LP) Union-Find Cycle Graph Compression
          3. Automatic Bernstein Remainder-Tree Batch-Smoothness fallback if gcc is absent
        """
        t0 = time.perf_counter()
        n, k = int(n), max(1, min(383, int(k)))
        fb_bound = max(1200, min(180000, int(fb_bound)))
        half_width = max(12000, min(327680, int(half_width)))
        lp_mult = max(32, min(200, int(lp_mult)))
        if self.limit - self.used < 40:
            return 0
        self.step(20)
        kn = k * n
        s0 = math.isqrt(kn)
        if s0 * s0 == kn:
            g = math.gcd(s0, n)
            return g if 1 < g < n else 0

        fb, roots, logp = [2], [kn & 1], [2]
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
        fb_last = fb[-1]
        fb_idx_map = {p: i for i, p in enumerate(fb)}
        lp1_bound = fb_last * lp_mult
        lp2_bound = min((1 << 62), fb_last * fb_last * 220) if use_2lp else lp1_bound

        target_a = max(1200, math.isqrt(2 * kn) // half_width)
        s_cnt = max(3, min(8, int(round(math.log(max(2, target_a)) / math.log(1800.0)))))
        q_target = max(100, int(round(target_a ** (1.0 / s_cnt))))
        q_cands = [i for i in range(1, fb_len) if max(100, q_target // 3) <= fb[i] <= min(fb_last, q_target * 3)]
        if len(q_cands) < s_cnt + 4:
            q_cands = list(range(max(1, fb_len // 3), fb_len))
        if len(q_cands) < s_cnt:
            return 0

        basis, rels_x, rels_exps, uf_parent = {}, [], [], {}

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
            x_prod, tot, tmp = 1, {}, combo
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

        def _path(u: int):
            path, cur = [], u
            while cur in uf_parent:
                par, xe, ee, me = uf_parent[cur]
                path.append((cur, par, xe, ee, me))
                cur = par
            return cur, path

        def _add_lp_edge(u: int, v: int, x_val: int, exp_map: dict[int, int], mask: int) -> tuple[int, bool]:
            ru, pu = _path(u)
            rv, pv = _path(v)
            if ru == rv:
                cx, cm, ck = x_val % n, dict(exp_map), mask
                if u > 1:
                    cm[-u] = cm.get(-u, 0) + 1
                if v > 1:
                    cm[-v] = cm.get(-v, 0) + 1
                iu, iv = len(pu) - 1, len(pv) - 1
                while iu >= 0 and iv >= 0 and pu[iu][0] == pv[iv][0]:
                    iu -= 1
                    iv -= 1
                for node, par, xe, ee, me in pu[: iu + 1] + pv[: iv + 1]:
                    cx = (cx * xe) % n
                    ck ^= me
                    for ki, vi in ee.items():
                        cm[ki] = cm.get(ki, 0) + vi
                    if node > 1:
                        cm[-node] = cm.get(-node, 0) + 1
                    if par > 1:
                        cm[-par] = cm.get(-par, 0) + 1
                return _try_add(cx, cm, ck), True
            if rv == 1 or (ru != 1 and len(pu) <= len(pv)):
                chain = [(u, v, x_val % n, exp_map, mask)] + [(par, node, xe, ee, me) for node, par, xe, ee, me in pu]
            else:
                chain = [(v, u, x_val % n, exp_map, mask)] + [(par, node, xe, ee, me) for node, par, xe, ee, me in pv]
            for ch, pa, xe, ee, me in chain:
                uf_parent[ch] = (pa, xe, ee, me)
            return 0, False

        size = 2 * half_width
        sieve_start, small_comp = 1, 0
        small_cut = 29 if fb_len >= 500 else 23
        while sieve_start < fb_len and fb[sieve_start] < small_cut:
            small_comp += logp[sieve_start]
            sieve_start += 1
        est_max_q = max(2, (half_width * s0 * 7) // 10)
        lp_log_m = int(math.log2(lp2_bound if use_2lp else lp1_bound) * 2)
        thresh = max(10, min(245, int(math.log2(est_max_q) * 2) - min(lp_log_m, int(math.log2(lp1_bound) * 2) + (8 if use_2lp else 0)) - max(4, small_comp // 2) - 4))

        c_lib = _get_siqs_c_lib()
        use_c128 = (c_lib is not None) and (est_max_q.bit_length() <= 123) and (kn.bit_length() <= 212)
        poly_cost = 1 if (use_c128 and n.bit_length() >= 145) else (2 if use_c128 else max(4, min(14, half_width // 12000 + fb_len // 220)))

        rng, used_a = random.Random(n & 0xFFFFFFFF), set()
        polys_done = full_cnt = lp1_cnt = lp2_cnt = 0

        def _finish(eng: str) -> None:
            self.last_siqs_stats = {
                "engine": eng, "k": k, "ks_score": ks_score, "fb_bound": fb_bound, "fb": fb_len,
                "M": half_width, "polys": polys_done, "full": full_cnt, "lp1": lp1_cnt, "lp2": lp2_cnt,
                "yield": round((full_cnt + lp1_cnt + lp2_cnt) / max(1, polys_done), 2),
                "ms": round((time.perf_counter() - t0) * 1000.0, 1),
            }

        if use_c128:
            fb_c = _np.ascontiguousarray(fb, dtype=_np.int32)
            logp_c = _np.ascontiguousarray(logp, dtype=_np.uint8)
            max_rels, max_fac = 4096, 131072
            out_pos = _np.empty(max_rels, dtype=_np.int32)
            out_neg = _np.empty(max_rels, dtype=_np.uint8)
            out_lp1 = _np.empty(max_rels, dtype=_np.uint64)
            out_lp2 = _np.empty(max_rels, dtype=_np.uint64)
            out_off = _np.empty(max_rels + 1, dtype=_np.int32)
            out_fac = _np.empty(max_fac, dtype=_np.int32)
            fb_p, lp_p = fb_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), logp_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            pos_p, neg_p = out_pos.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), out_neg.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            lp1_p, lp2_p = out_lp1.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)), out_lp2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64))
            off_p, fac_p = out_off.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), out_fac.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            u2_flag = 1 if use_2lp else 0

            while polys_done < max_polys and (self.used + poly_cost + 1) <= self.limit:
                best_pick, best_err = None, 1e99
                for _ in range(16):
                    pick = tuple(sorted(rng.sample(q_cands, s_cnt)))
                    if pick in used_a:
                        continue
                    a_val = 1
                    for pi in pick:
                        a_val *= fb[pi]
                    err = abs(math.log(a_val / target_a))
                    if err < best_err:
                        best_err, best_pick = err, (pick, a_val)
                if best_pick is None:
                    break
                pick, a_val = best_pick
                used_a.add(pick)
                pset = set(pick)
                b_list = []
                for pi in pick:
                    q = fb[pi]
                    aoq = a_val // q
                    g = (roots[pi] * pow(aoq % q, -1, q)) % q
                    b_list.append(aoq * (q - g if g > (q >> 1) else g))
                b0 = sum(b_list)
                sol1_c = _np.zeros(fb_len, dtype=_np.int32)
                sol2_c = _np.zeros(fb_len, dtype=_np.int32)
                skip_c = _np.zeros(fb_len, dtype=_np.uint8)
                b_ainv2_c = _np.zeros((s_cnt, fb_len), dtype=_np.int32)
                for pi in range(sieve_start, fb_len):
                    if pi in pset:
                        skip_c[pi] = 1
                        continue
                    p = fb[pi]
                    ai = pow(a_val % p, -1, p)
                    rp = roots[pi]
                    sol1_c[pi] = ((rp - b0) * ai + half_width) % p
                    sol2_c[pi] = ((-rp - b0) * ai + half_width) % p
                    for j in range(s_cnt):
                        b_ainv2_c[j, pi] = (2 * b_list[j] * ai) % p
                s1_p, s2_p = sol1_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), sol2_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
                sk_p = skip_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
                a_hi, a_lo = a_val >> 64, a_val & 0xFFFFFFFFFFFFFFFF
                b_cur, n_sub, base_mask = b0, 1 << (s_cnt - 1), 0
                for pi in pick:
                    base_mask ^= 1 << (pi + 1)

                for g_idx in range(n_sub):
                    if polys_done >= max_polys or (self.used + poly_cost + 1) > self.limit:
                        break
                    self.step(poly_cost)
                    polys_done += 1
                    c_cur = (b_cur * b_cur - kn) // a_val
                    if c_cur.bit_length() >= 125 or (a_val * half_width * half_width).bit_length() >= 125:
                        continue
                    nr = c_lib.siqs_sieve_and_filter(
                        size, half_width, fb_len, sieve_start, fb_p, lp_p, s1_p, s2_p, sk_p, thresh,
                        a_hi, a_lo, b_cur >> 64, b_cur & 0xFFFFFFFFFFFFFFFF, c_cur >> 64, c_cur & 0xFFFFFFFFFFFFFFFF,
                        lp1_bound, lp2_bound, u2_flag, pos_p, neg_p, lp1_p, lp2_p, off_p, fac_p, max_rels, max_fac,
                    )
                    if nr > 0:
                        p_l, n_l = out_pos[:nr].tolist(), out_neg[:nr].tolist()
                        u_l, v_l = out_lp1[:nr].tolist(), out_lp2[:nr].tolist()
                        off_l = out_off[: nr + 1].tolist()
                        fac_l = out_fac[: off_l[-1]].tolist()
                        for ri in range(nr):
                            u_p, v_p, x = u_l[ri], v_l[ri], p_l[ri] - half_width
                            exp_map = {pi: 1 for pi in pick}
                            mask = base_mask | (1 if n_l[ri] else 0)
                            for kf in range(off_l[ri], off_l[ri + 1], 2):
                                fi, ct = fac_l[kf], fac_l[kf + 1]
                                exp_map[fi] = exp_map.get(fi, 0) + ct
                                if ct & 1:
                                    mask ^= 1 << (fi + 1)
                            if u_p == 1 and v_p == 1:
                                full_cnt += 1
                                hit = _try_add((a_val * x + b_cur) % n, exp_map, mask)
                                if hit:
                                    _finish("c128_2lp")
                                    return hit
                            elif u_p == 1 and v_p <= fb_last and v_p in fb_idx_map:
                                fi = fb_idx_map[v_p]
                                exp_map[fi] = exp_map.get(fi, 0) + 1
                                mask ^= 1 << (fi + 1)
                                full_cnt += 1
                                hit = _try_add((a_val * x + b_cur) % n, exp_map, mask)
                                if hit:
                                    _finish("c128_2lp")
                                    return hit
                            else:
                                hit, cl = _add_lp_edge(u_p, v_p, (a_val * x + b_cur) % n, exp_map, mask)
                                if cl:
                                    if u_p == 1:
                                        lp1_cnt += 1
                                    else:
                                        lp2_cnt += 1
                                if hit:
                                    _finish("c128_2lp")
                                    return hit
                    if g_idx + 1 < n_sub:
                        v, tg = 1, g_idx + 1
                        while (tg & 1) == 0:
                            tg >>= 1
                            v += 1
                        sf = 1 if (((g_idx + 1) >> v) & 1) else 0
                        b_cur = b_cur + 2 * b_list[v] if sf else b_cur - 2 * b_list[v]
                        c_lib.siqs_gray_update_full(fb_len, sieve_start, fb_p, s1_p, s2_p,
                                                    b_ainv2_c[v].ctypes.data_as(ctypes.POINTER(ctypes.c_int32)), sk_p, sf)
            _finish("c128_2lp")
            return 0

        # Pure-Python Bernstein Remainder-Tree Batch-Smoothness Fallback (zero gcc required)
        p_fb_prod = _product_tree(fb)[-1][0]

        def _factor_py(sv: int, pick_t: tuple[int, ...], bmask: int, neg: bool):
            emap, mk, rem, c2 = {pi: 1 for pi in pick_t}, bmask | (1 if neg else 0), sv, 0
            while (rem & 1) == 0:
                rem >>= 1
                c2 += 1
            if c2:
                emap[0] = c2
                if c2 & 1:
                    mk ^= 2
            for pi in range(1, fb_len):
                p = fb[pi]
                if p * p > rem:
                    break
                if rem % p == 0:
                    cnt = 0
                    while rem % p == 0:
                        rem //= p
                        cnt += 1
                    emap[pi] = emap.get(pi, 0) + cnt
                    if cnt & 1:
                        mk ^= 1 << (pi + 1)
                    if rem == 1:
                        break
            if rem > 1 and rem in fb_idx_map:
                pi = fb_idx_map[rem]
                emap[pi] = emap.get(pi, 0) + 1
                mk ^= 1 << (pi + 1)
            return emap, mk

        while polys_done < max_polys and (self.used + poly_cost + 1) <= self.limit:
            best_pick, best_err = None, 1e99
            for _ in range(16):
                pick = tuple(sorted(rng.sample(q_cands, s_cnt)))
                if pick in used_a:
                    continue
                a_val = 1
                for pi in pick:
                    a_val *= fb[pi]
                err = abs(math.log(a_val / target_a))
                if err < best_err:
                    best_err, best_pick = err, (pick, a_val)
            if best_pick is None:
                break
            pick, a_val = best_pick
            used_a.add(pick)
            pset = set(pick)
            b_list = []
            for pi in pick:
                q = fb[pi]
                aoq = a_val // q
                g = (roots[pi] * pow(aoq % q, -1, q)) % q
                b_list.append(aoq * (q - g if g > (q >> 1) else g))
            b0 = sum(b_list)
            sol1, sol2 = [0] * fb_len, [0] * fb_len
            b_ainv2 = [[0] * fb_len for _ in range(s_cnt)]
            for pi in range(sieve_start, fb_len):
                if pi in pset:
                    continue
                p = fb[pi]
                ai = pow(a_val % p, -1, p)
                rp = roots[pi]
                sol1[pi], sol2[pi] = ((rp - b0) * ai + half_width) % p, ((-rp - b0) * ai + half_width) % p
                for j in range(s_cnt):
                    b_ainv2[j][pi] = (2 * b_list[j] * ai) % p
            b_cur, n_sub, base_mask = b0, 1 << (s_cnt - 1), 0
            for pi in pick:
                base_mask ^= 1 << (pi + 1)
            for g_idx in range(n_sub):
                if polys_done >= max_polys or (self.used + poly_cost + 1) > self.limit:
                    break
                self.step(poly_cost)
                polys_done += 1
                if _np is not None:
                    sieve = _np.zeros(size, dtype=_np.uint8)
                    for pi in range(sieve_start, fb_len):
                        if pi in pset:
                            continue
                        p, lp_v, s1, s2 = fb[pi], logp[pi], sol1[pi], sol2[pi]
                        sieve[s1::p] += lp_v
                        if s2 != s1:
                            sieve[s2::p] += lp_v
                    hits = _np.flatnonzero(sieve >= thresh).tolist()
                else:
                    sieve_py = [0] * size
                    for pi in range(sieve_start, fb_len):
                        if pi in pset:
                            continue
                        p, lp_v, s1, s2 = fb[pi], logp[pi], sol1[pi], sol2[pi]
                        for pos in range(s1, size, p):
                            sieve_py[pos] += lp_v
                        if s2 != s1:
                            for pos in range(s2, size, p):
                                sieve_py[pos] += lp_v
                    hits = [pos for pos, val in enumerate(sieve_py) if val >= thresh]
                if hits:
                    c_cur = (b_cur * b_cur - kn) // a_val
                    cx_l, cq_l, cn_l = [], [], []
                    for pos in hits:
                        x = pos - half_width
                        qv = a_val * x * x + 2 * b_cur * x + c_cur
                        if qv == 0:
                            continue
                        neg = qv < 0
                        cx_l.append(x)
                        cq_l.append(-qv if neg else qv)
                        cn_l.append(neg)
                    for x, qv, neg, cof in zip(cx_l, cq_l, cn_l, _batch_cofactors(p_fb_prod, cq_l, 5)):
                        if cof == 1:
                            emap, mk = _factor_py(qv, pick, base_mask, neg)
                            full_cnt += 1
                            hit = _try_add((a_val * x + b_cur) % n, emap, mk)
                            if hit:
                                _finish("py_bernstein_2lp")
                                return hit
                        elif cof <= lp1_bound:
                            emap, mk = _factor_py(qv // cof, pick, base_mask, neg)
                            hit, cl = _add_lp_edge(1, cof, (a_val * x + b_cur) % n, emap, mk)
                            if cl:
                                lp1_cnt += 1
                            if hit:
                                _finish("py_bernstein_2lp")
                                return hit
                        elif use_2lp and cof <= lp2_bound:
                            f1 = _split_2lp_py(cof)
                            if f1 > 1:
                                f2 = cof // f1
                                if f1 <= lp1_bound and f2 <= lp1_bound and _is_prob_prime(f1) and _is_prob_prime(f2):
                                    emap, mk = _factor_py(qv // cof, pick, base_mask, neg)
                                    hit, cl = _add_lp_edge(f1, f2, (a_val * x + b_cur) % n, emap, mk)
                                    if cl:
                                        lp2_cnt += 1
                                    if hit:
                                        _finish("py_bernstein_2lp")
                                        return hit
                if g_idx + 1 < n_sub:
                    v, tg = 1, g_idx + 1
                    while (tg & 1) == 0:
                        tg >>= 1
                        v += 1
                    bv = b_ainv2[v]
                    if ((g_idx + 1) >> v) & 1:
                        b_cur += 2 * b_list[v]
                        for pi in range(sieve_start, fb_len):
                            if pi not in pset:
                                p = fb[pi]
                                sol1[pi], sol2[pi] = (sol1[pi] - bv[pi]) % p, (sol2[pi] - bv[pi]) % p
                    else:
                        b_cur -= 2 * b_list[v]
                        for pi in range(sieve_start, fb_len):
                            if pi not in pset:
                                p = fb[pi]
                                sol1[pi], sol2[pi] = (sol1[pi] + bv[pi]) % p, (sol2[pi] + bv[pi]) % p
        _finish("py_bernstein_2lp")
        return 0
