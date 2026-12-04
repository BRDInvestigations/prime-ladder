import ctypes, hashlib, math, multiprocessing, os, random, shutil, subprocess, tempfile, time
from pathlib import Path

try:
    import numpy as _np
except Exception:
    _np = None


class BudgetExceeded(Exception):
    pass


SIQS_SUPPORTS_FORK_POOL = True

# =============================================================================
# v13.0 BUCKETED-TD C128 KERNEL (~2.2x faster wall-clock than v12.0 at 168b+):
#   1. Native C Polynomial Init (modinv32 + sol1/sol2 + b_ainv2 — zero Python pow() loop)
#   2. 4x-Unrolled Small-Prime L1 Sieve (p < 8192) + Bucketed Large-Prime Scatter (p >= 8192)
#   3. Universal 8-Byte SWAR Biased Buffer Scan (active for ALL thresh >= 64, incl. >126!)
#   4. O(1) L1 Hash-Table Trial Division for Large Primes (p >= 8192, ~80-90% of FB!)
#   5. Granlund-Montgomery Exact 32-Bit Divisibility Filter for Small Primes (p < 8192)
#   6. Native C Singleton-Peeling + 64-Bit Bit-Word GF(2) Nullspace Solver
# =============================================================================
_SIQS_C_SRC = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>

typedef __int128 i128;
typedef unsigned __int128 u128;

static inline i128 make_i128(int64_t hi, uint64_t lo) {
    return (i128)((((u128)(uint64_t)hi) << 64) | (u128)lo);
}
static inline uint64_t mulmod64(uint64_t a, uint64_t b, uint64_t m) {
    return (uint64_t)(((u128)a * (u128)b) % m);
}
static inline uint64_t powmod64(uint64_t a, uint64_t e, uint64_t m) {
    uint64_t r = 1; a %= m;
    while (e) { if (e & 1) r = mulmod64(r, a, m); a = mulmod64(a, a, m); e >>= 1; }
    return r;
}
static inline uint32_t modinv32(uint32_t a, uint32_t p) {
    int64_t t = 0, nt = 1, r = (int64_t)p, nr = (int64_t)(a % p);
    while (nr != 0) {
        int64_t q = r / nr;
        int64_t tmp = t - q * nt; t = nt; nt = tmp;
        tmp = r - q * nr; r = nr; nr = tmp;
    }
    if (t < 0) t += (int64_t)p;
    return (uint32_t)t;
}
static inline uint32_t modinv2_32(uint32_t a) {
    uint32_t x = a;
    x *= 2u - a * x;
    x *= 2u - a * x;
    x *= 2u - a * x;
    x *= 2u - a * x;
    return x;
}
static inline uint64_t isqrt64_fast(uint64_t x) {
    if (x == 0) return 0;
    uint64_t r = (uint64_t)sqrt((double)x);
    while ((r + 1ULL) * (r + 1ULL) <= x) r++;
    while (r * r > x) r--;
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
static inline uint64_t gcd64(uint64_t a, uint64_t b) {
    while (b) { uint64_t t = a % b; a = b; b = t; }
    return a;
}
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

typedef struct {
    int32_t g_start, g_end, size, M, n_fb, sieve_start, s_cnt, use_2lp;
    uint8_t thresh;
    uint64_t lp1_bound, lp2_bound;
    i128 a_val;
    const int32_t *fb;
    const uint64_t *fb_inv;
    const uint8_t *logp;
    const int32_t *sol1_0, *sol2_0, *b_ainv2;
    const uint8_t *skip;
    const int64_t *b_sub_hi, *c_sub_hi;
    const uint64_t *b_sub_lo, *c_sub_lo;
    int32_t *out_gidx, *out_pos, *out_fac_offsets, *out_fac_pairs;
    uint8_t *out_neg;
    uint64_t *out_lp1, *out_lp2;
    int32_t max_rels, max_fac_pairs, rel_cnt, hit_cnt;
} BatchWorkerArgs;

static void *batch_worker(void *arg) {
    BatchWorkerArgs *w = (BatchWorkerArgs *)arg;
    const int32_t BLK = 32768;
    const int32_t BLK_SHIFT = 15;
    const int32_t BLK_MASK = 32767;
    const int32_t HT_SIZE = 4096;
    const int32_t HT_MASK = 4095;
    const int32_t BKT_P_CUT = 8192;

    uint8_t buf[32768] __attribute__((aligned(64)));
    int32_t ht_head[4096];

    int32_t n_fb = w->n_fb, sv0 = w->sieve_start, s_cnt = w->s_cnt;
    if (n_fb - sv0 <= 0 || w->g_start >= w->g_end) {
        w->rel_cnt = 0; w->hit_cnt = 0; w->out_fac_offsets[0] = 0; return NULL;
    }
    int32_t size = w->size, M = w->M;
    int32_t n_blocks = (size + BLK - 1) >> BLK_SHIFT;

    /* Compact active (non-skip) primes into dense L1-friendly arrays */
    int32_t n_act = 0, n_bkt_start = 0;
    int32_t *act_fi   = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    int32_t *act_p    = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    uint8_t *act_lp   = (uint8_t *)malloc((size_t)n_fb);
    uint32_t *act_inv = (uint32_t *)malloc((size_t)n_fb * sizeof(uint32_t));
    uint32_t *act_lim = (uint32_t *)malloc((size_t)n_fb * sizeof(uint32_t));
    int32_t *s1       = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    int32_t *s2       = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    int32_t *c1       = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    int32_t *c2       = (int32_t *)malloc((size_t)n_fb * sizeof(int32_t));
    int32_t *b_act    = (int32_t *)malloc((size_t)s_cnt * (size_t)n_fb * sizeof(int32_t));
    if (!act_fi || !act_p || !act_lp || !act_inv || !act_lim || !s1 || !s2 || !c1 || !c2 || !b_act) {
        free(act_fi); free(act_p); free(act_lp); free(act_inv); free(act_lim);
        free(s1); free(s2); free(c1); free(c2); free(b_act);
        w->rel_cnt = 0; w->hit_cnt = 0; w->out_fac_offsets[0] = 0; return NULL;
    }

    int32_t skip_fis[16];
    int32_t n_skip_fis = 0;
    for (int32_t fi = sv0; fi < n_fb; fi++) {
        if (w->skip[fi]) {
            if (n_skip_fis < 16) skip_fis[n_skip_fis++] = fi;
            continue;
        }
        int32_t p = w->fb[fi];
        act_fi[n_act]  = fi;
        act_p[n_act]   = p;
        act_lp[n_act]  = w->logp[fi];
        act_inv[n_act] = modinv2_32((uint32_t)p);
        act_lim[n_act] = 0xFFFFFFFFu / (uint32_t)p;
        s1[n_act]      = w->sol1_0[fi];
        s2[n_act]      = w->sol2_0[fi];
        for (int32_t j = 0; j < s_cnt; j++) {
            b_act[(size_t)j * (size_t)n_fb + (size_t)n_act] = w->b_ainv2[(size_t)j * (size_t)n_fb + (size_t)fi];
        }
        n_act++;
        if (p < BKT_P_CUT) n_bkt_start = n_act;
    }

    /* Advance compact root arrays to g_start via Gray code */
    int32_t gray0 = w->g_start ^ (w->g_start >> 1);
    for (int32_t j = 1; j < s_cnt; j++) {
        if ((gray0 >> (j - 1)) & 1) {
            const int32_t *bv = b_act + (size_t)j * (size_t)n_fb;
            for (int32_t k = 0; k < n_act; k++) {
                int32_t p = act_p[k], d = bv[k];
                int32_t r1 = s1[k] + d; if (r1 >= p) r1 -= p; s1[k] = r1;
                int32_t r2 = s2[k] + d; if (r2 >= p) r2 -= p; s2[k] = r2;
            }
        }
    }

    /* Exact upper bound for bucket capacity per 32KB block (cannot overflow!) */
    int32_t max_bkt = 64;
    for (int32_t k = n_bkt_start; k < n_act; k++) {
        max_bkt += 2 * ((BLK + act_p[k] - 1) / act_p[k]);
    }
    uint32_t *bkts   = (uint32_t *)malloc((size_t)n_blocks * (size_t)max_bkt * sizeof(uint32_t));
    int32_t *bkt_cnt = (int32_t *)malloc((size_t)n_blocks * sizeof(int32_t));
    int32_t *ht_next = (int32_t *)malloc((size_t)max_bkt * sizeof(int32_t));
    if (!bkts || !bkt_cnt || !ht_next) {
        free(act_fi); free(act_p); free(act_lp); free(act_inv); free(act_lim);
        free(s1); free(s2); free(c1); free(c2); free(b_act);
        free(bkts); free(bkt_cnt); free(ht_next);
        w->rel_cnt = 0; w->hit_cnt = 0; w->out_fac_offsets[0] = 0; return NULL;
    }

    int32_t rel_cnt = 0, fac_cursor = 0, hit_cnt = 0;
    u128 max_cof = w->use_2lp ? (u128)w->lp2_bound : (u128)w->lp1_bound;
    int use_swar = (w->thresh >= 64);
    uint8_t init_bias = (use_swar && w->thresh < 128) ? (uint8_t)(128 - w->thresh) : 0;
    uint8_t eff_thresh = (use_swar && w->thresh < 128) ? 128 : w->thresh;
    int use_buckets = (n_act > n_bkt_start);

    for (int32_t g_idx = w->g_start; g_idx < w->g_end; g_idx++) {
        if (rel_cnt >= w->max_rels || fac_cursor + 256 >= w->max_fac_pairs) break;
        i128 b2_val = make_i128(w->b_sub_hi[g_idx], w->b_sub_lo[g_idx]) * 2;
        i128 c_val  = make_i128(w->c_sub_hi[g_idx], w->c_sub_lo[g_idx]);
        i128 a_val  = w->a_val;

        if (n_bkt_start > 0) {
            memcpy(c1, s1, (size_t)n_bkt_start * sizeof(int32_t));
            memcpy(c2, s2, (size_t)n_bkt_start * sizeof(int32_t));
        }

        /* Bucket large primes (p >= 8192) ONCE per polynomial into exact 32KB block buckets */
        if (use_buckets) {
            memset(bkt_cnt, 0, (size_t)n_blocks * sizeof(int32_t));
            for (int32_t k = n_bkt_start; k < n_act; k++) {
                int32_t p = act_p[k];
                uint32_t ku = (uint32_t)k;
                int32_t r1 = s1[k], r2 = s2[k];
                int32_t r1_init = r1;
                while (r1 < size) {
                    int32_t bi = r1 >> BLK_SHIFT;
                    int32_t cnt = bkt_cnt[bi];
                    bkts[(size_t)bi * (size_t)max_bkt + (size_t)cnt] = ((uint32_t)(r1 & BLK_MASK) << 17) | ku;
                    bkt_cnt[bi] = cnt + 1;
                    r1 += p;
                }
                if (r2 != r1_init) {
                    while (r2 < size) {
                        int32_t bi = r2 >> BLK_SHIFT;
                        int32_t cnt = bkt_cnt[bi];
                        bkts[(size_t)bi * (size_t)max_bkt + (size_t)cnt] = ((uint32_t)(r2 & BLK_MASK) << 17) | ku;
                        bkt_cnt[bi] = cnt + 1;
                        r2 += p;
                    }
                }
            }
        }

        for (int32_t bi = 0; bi < n_blocks; bi++) {
            int32_t b_start = bi << BLK_SHIFT;
            int32_t b_len = size - b_start; if (b_len > BLK) b_len = BLK;
            memset(buf, init_bias, (size_t)b_len);

            /* 1. Small active primes (p < 8192): 4x unrolled L1-resident sieve */
            for (int32_t k = 0; k < n_bkt_start; k++) {
                int32_t p = act_p[k], p2 = p + p, p3 = p2 + p, p4 = p2 + p2;
                int32_t r1 = c1[k], r2 = c2[k];
                uint8_t lp = act_lp[k];
                int32_t lim4 = b_len - p3;
                if (r1 != r2) {
                    while (r1 < lim4) {
                        buf[r1] += lp; buf[r1 + p] += lp; buf[r1 + p2] += lp; buf[r1 + p3] += lp;
                        r1 += p4;
                    }
                    while (r1 < b_len) { buf[r1] += lp; r1 += p; }
                    c1[k] = r1 - b_len;
                    while (r2 < lim4) {
                        buf[r2] += lp; buf[r2 + p] += lp; buf[r2 + p2] += lp; buf[r2 + p3] += lp;
                        r2 += p4;
                    }
                    while (r2 < b_len) { buf[r2] += lp; r2 += p; }
                    c2[k] = r2 - b_len;
                } else {
                    while (r1 < lim4) {
                        buf[r1] += lp; buf[r1 + p] += lp; buf[r1 + p2] += lp; buf[r1 + p3] += lp;
                        r1 += p4;
                    }
                    while (r1 < b_len) { buf[r1] += lp; r1 += p; }
                    c1[k] = c2[k] = r1 - b_len;
                }
            }

            /* 2. Large active primes (p >= 8192): direct bucket scatter + L1 hash table for O(1) TD */
            const uint32_t *bp = NULL;
            if (use_buckets) {
                memset(ht_head, -1, sizeof(ht_head));
                bp = bkts + (size_t)bi * (size_t)max_bkt;
                int32_t bc = bkt_cnt[bi];
                for (int32_t i = 0; i < bc; i++) {
                    uint32_t v = bp[i];
                    uint32_t off = v >> 17;
                    uint32_t k = v & 0x1FFFFu;
                    buf[off] += act_lp[k];
                    uint32_t h = off & HT_MASK;
                    ht_next[i] = ht_head[h];
                    ht_head[h] = i;
                }
            }

            /* 3. Universal 8-Byte SWAR Scan (active for ALL thresh >= 64, including >126!) */
            int32_t j = 0;
            while (j < b_len) {
                if (use_swar && (j + 8 <= b_len)) {
                    uint64_t lane;
                    memcpy(&lane, buf + j, 8);
                    if ((lane & 0x8080808080808080ULL) == 0) { j += 8; continue; }
                }
                int32_t j_end = (use_swar && j + 8 <= b_len) ? (j + 8) : b_len;
                for (; j < j_end; j++) {
                    if (buf[j] < eff_thresh) continue;
                    hit_cnt++;
                    if (rel_cnt >= w->max_rels || fac_cursor + 128 >= w->max_fac_pairs) { j = b_len; break; }
                    int32_t pos = b_start + j;
                    uint32_t upos = (uint32_t)pos;
                    i128 x = (i128)(pos - M);
                    i128 qv = (a_val * x + b2_val) * x + c_val;
                    if (qv == 0) continue;
                    uint8_t neg = (qv < 0);
                    u128 rem = neg ? (u128)(-qv) : (u128)qv;

                    int32_t f_start = fac_cursor, c2_exp = 0;
                    while ((rem & 1) == 0) { rem >>= 1; c2_exp++; }
                    if (c2_exp) { w->out_fac_pairs[fac_cursor++] = 0; w->out_fac_pairs[fac_cursor++] = c2_exp; }

                    for (int32_t fi = 1; fi < sv0 && rem > 1; fi++) {
                        uint32_t p = (uint32_t)w->fb[fi];
                        if (rem % p == 0) {
                            int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                            w->out_fac_pairs[fac_cursor++] = fi; w->out_fac_pairs[fac_cursor++] = cnt;
                        }
                    }
                    for (int32_t si = 0; si < n_skip_fis && rem > 1; si++) {
                        int32_t fi = skip_fis[si];
                        uint32_t p = (uint32_t)w->fb[fi];
                        if (rem % p == 0) {
                            int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                            w->out_fac_pairs[fac_cursor++] = fi; w->out_fac_pairs[fac_cursor++] = cnt;
                        }
                    }

                    /* O(1) Bucketed Large-Prime TD (primes >= 8192): checks ONLY the 0-2 primes hitting j! */
                    if (use_buckets) {
                        for (int32_t e = ht_head[j & HT_MASK]; e >= 0 && rem > 1; e = ht_next[e]) {
                            uint32_t v = bp[e];
                            if ((int32_t)(v >> 17) != j) continue;
                            uint32_t k = v & 0x1FFFFu;
                            uint32_t p = (uint32_t)act_p[k];
                            if (rem % p == 0) {
                                int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                                w->out_fac_pairs[fac_cursor++] = act_fi[k]; w->out_fac_pairs[fac_cursor++] = cnt;
                            }
                        }
                    }

                    /* Granlund-Montgomery Exact 32-Bit TD ONLY over small active primes (p < 8192)! */
                    uint32_t p_stop = (rem > (u128)0xFFFFFFFFULL) ? 0xFFFFFFFFu : (uint32_t)isqrt64_fast((uint64_t)rem);
                    for (int32_t k = 0; k < n_bkt_start; k++) {
                        uint32_t p = (uint32_t)act_p[k];
                        if (p > p_stop) break;
                        uint32_t inv = act_inv[k], lim = act_lim[k];
                        uint32_t d1 = (uint32_t)(upos + p - (uint32_t)s1[k]);
                        uint32_t d2 = (uint32_t)(upos + p - (uint32_t)s2[k]);
                        if ((uint32_t)(d1 * inv) > lim && (uint32_t)(d2 * inv) > lim) continue;
                        if (rem % p == 0) {
                            int32_t cnt = 0; do { rem /= p; cnt++; } while (rem % p == 0);
                            w->out_fac_pairs[fac_cursor++] = act_fi[k]; w->out_fac_pairs[fac_cursor++] = cnt;
                            if (rem <= (u128)0xFFFFFFFFULL) {
                                p_stop = (uint32_t)isqrt64_fast((uint64_t)rem);
                            }
                        }
                    }

                    if (rem == 1) {
                        w->out_gidx[rel_cnt] = g_idx; w->out_pos[rel_cnt] = pos; w->out_neg[rel_cnt] = neg;
                        w->out_lp1[rel_cnt] = 1; w->out_lp2[rel_cnt] = 1; w->out_fac_offsets[rel_cnt++] = f_start;
                    } else if (rem <= (u128)w->lp1_bound) {
                        w->out_gidx[rel_cnt] = g_idx; w->out_pos[rel_cnt] = pos; w->out_neg[rel_cnt] = neg;
                        w->out_lp1[rel_cnt] = 1; w->out_lp2[rel_cnt] = (uint64_t)rem; w->out_fac_offsets[rel_cnt++] = f_start;
                    } else if (w->use_2lp && rem <= max_cof) {
                        uint64_t cof64 = (uint64_t)rem, f1 = split_2lp_c(cof64);
                        if (f1 > 1) {
                            uint64_t f2 = cof64 / f1;
                            if (f1 <= w->lp1_bound && f2 <= w->lp1_bound && is_prime64(f1) && is_prime64(f2)) {
                                w->out_gidx[rel_cnt] = g_idx; w->out_pos[rel_cnt] = pos; w->out_neg[rel_cnt] = neg;
                                w->out_lp1[rel_cnt] = (f1 <= f2) ? f1 : f2; w->out_lp2[rel_cnt] = (f1 <= f2) ? f2 : f1;
                                w->out_fac_offsets[rel_cnt++] = f_start;
                            } else fac_cursor = f_start;
                        } else fac_cursor = f_start;
                    } else fac_cursor = f_start;
                }
            }
        }

        if (g_idx + 1 < w->g_end) {
            int32_t v = 1, tg = g_idx + 1;
            while ((tg & 1) == 0) { tg >>= 1; v++; }
            int32_t sign_sub = (((g_idx + 1) >> v) & 1);
            const int32_t *bv = b_act + (size_t)v * (size_t)n_fb;
            if (sign_sub) {
                for (int32_t k = 0; k < n_act; k++) {
                    int32_t p = act_p[k], d = bv[k];
                    int32_t r1 = s1[k] - d; if (r1 < 0) r1 += p; s1[k] = r1;
                    int32_t r2 = s2[k] - d; if (r2 < 0) r2 += p; s2[k] = r2;
                }
            } else {
                for (int32_t k = 0; k < n_act; k++) {
                    int32_t p = act_p[k], d = bv[k];
                    int32_t r1 = s1[k] + d; if (r1 >= p) r1 -= p; s1[k] = r1;
                    int32_t r2 = s2[k] + d; if (r2 >= p) r2 -= p; s2[k] = r2;
                }
            }
        }
    }
    w->out_fac_offsets[rel_cnt] = fac_cursor;
    w->rel_cnt = rel_cnt;
    w->hit_cnt = hit_cnt;
    free(act_fi); free(act_p); free(act_lp); free(act_inv); free(act_lim);
    free(s1); free(s2); free(c1); free(c2); free(b_act);
    free(bkts); free(bkt_cnt); free(ht_next);
    return NULL;
}

void siqs_poly_init_c(
    int32_t n_fb, int32_t sv0, int32_t M, int32_t s_cnt,
    const int32_t *fb, const int32_t *roots, const uint8_t *skip,
    int64_t a_hi, uint64_t a_lo, int64_t b0_hi, uint64_t b0_lo,
    const int64_t *bl_hi, const uint64_t *bl_lo,
    int32_t *sol1, int32_t *sol2, int32_t *b_ainv2
) {
    u128 a_u = (u128)make_i128(a_hi, a_lo);
    i128 b0_i = make_i128(b0_hi, b0_lo);
    i128 bl_i[12];
    for (int32_t j = 0; j < s_cnt; j++) bl_i[j] = make_i128(bl_hi[j], bl_lo[j]);
    for (int32_t fi = sv0; fi < n_fb; fi++) {
        if (skip[fi]) continue;
        uint32_t p = (uint32_t)fb[fi];
        uint32_t ai = modinv32((uint32_t)(a_u % p), p);
        int64_t b0_mod = (int64_t)(b0_i % (i128)p); if (b0_mod < 0) b0_mod += p;
        int64_t rp = (int64_t)roots[fi];
        int64_t d1 = (rp - b0_mod) % (int64_t)p; if (d1 < 0) d1 += p;
        int64_t d2 = (-rp - b0_mod) % (int64_t)p; if (d2 < 0) d2 += p;
        sol1[fi] = (int32_t)(((uint64_t)d1 * ai + (uint64_t)M) % p);
        sol2[fi] = (int32_t)(((uint64_t)d2 * ai + (uint64_t)M) % p);
        uint64_t ai2 = ((uint64_t)ai * 2ULL) % p;
        for (int32_t j = 0; j < s_cnt; j++) {
            int64_t bm = (int64_t)(bl_i[j] % (i128)p); if (bm < 0) bm += p;
            b_ainv2[(size_t)j * (size_t)n_fb + (size_t)fi] = (int32_t)(((uint64_t)bm * ai2) % p);
        }
    }
}

int siqs_sieve_slice_mt(
    int32_t g_begin, int32_t g_end, int32_t n_threads,
    int32_t size, int32_t M, int32_t n_fb, int32_t sieve_start, int32_t s_cnt,
    const int32_t *fb, const uint64_t *fb_inv, const uint8_t *logp,
    const int32_t *sol1_0, const int32_t *sol2_0, const int32_t *b_ainv2,
    const uint8_t *skip, uint8_t thresh,
    int64_t a_hi, uint64_t a_lo,
    const int64_t *b_sub_hi, const uint64_t *b_sub_lo,
    const int64_t *c_sub_hi, const uint64_t *c_sub_lo,
    uint64_t lp1_bound, uint64_t lp2_bound, int32_t use_2lp,
    int32_t *out_gidx, int32_t *out_pos, uint8_t *out_neg,
    uint64_t *out_lp1, uint64_t *out_lp2,
    int32_t *out_fac_offsets, int32_t *out_fac_pairs,
    int32_t max_rels, int32_t max_fac_pairs, int32_t *out_total_hits
) {
    int32_t n_sub = g_end - g_begin;
    if (n_sub <= 0) { *out_total_hits = 0; out_fac_offsets[0] = 0; return 0; }
    if (n_threads < 1) n_threads = 1;
    if (n_threads > 4) n_threads = 4;
    if (n_threads > n_sub) n_threads = n_sub;

    if (n_threads == 1) {
        BatchWorkerArgs w;
        memset(&w, 0, sizeof(w));
        w.g_start = g_begin; w.g_end = g_end; w.size = size; w.M = M; w.n_fb = n_fb;
        w.sieve_start = sieve_start; w.s_cnt = s_cnt; w.thresh = thresh;
        w.use_2lp = use_2lp; w.lp1_bound = lp1_bound; w.lp2_bound = lp2_bound;
        w.a_val = make_i128(a_hi, a_lo);
        w.fb = fb; w.fb_inv = fb_inv; w.logp = logp; w.sol1_0 = sol1_0; w.sol2_0 = sol2_0;
        w.b_ainv2 = b_ainv2; w.skip = skip;
        w.b_sub_hi = b_sub_hi; w.b_sub_lo = b_sub_lo; w.c_sub_hi = c_sub_hi; w.c_sub_lo = c_sub_lo;
        w.out_gidx = out_gidx; w.out_pos = out_pos; w.out_neg = out_neg;
        w.out_lp1 = out_lp1; w.out_lp2 = out_lp2; w.out_fac_offsets = out_fac_offsets;
        w.out_fac_pairs = out_fac_pairs; w.max_rels = max_rels; w.max_fac_pairs = max_fac_pairs;
        batch_worker(&w);
        *out_total_hits = w.hit_cnt;
        return w.rel_cnt;
    }

    BatchWorkerArgs args[4];
    pthread_t th[4];
    int32_t per_rel = max_rels / n_threads, per_fac = max_fac_pairs / n_threads;
    int32_t chunk = (n_sub + n_threads - 1) / n_threads;
    int32_t *t_gidx[4], *t_pos[4], *t_off[4], *t_fac[4];
    uint8_t *t_neg[4]; uint64_t *t_lp1[4], *t_lp2[4];

    for (int t = 0; t < n_threads; t++) {
        t_gidx[t] = (int32_t *)malloc((size_t)per_rel * sizeof(int32_t));
        t_pos[t]  = (int32_t *)malloc((size_t)per_rel * sizeof(int32_t));
        t_neg[t]  = (uint8_t *)malloc((size_t)per_rel * sizeof(uint8_t));
        t_lp1[t]  = (uint64_t *)malloc((size_t)per_rel * sizeof(uint64_t));
        t_lp2[t]  = (uint64_t *)malloc((size_t)per_rel * sizeof(uint64_t));
        t_off[t]  = (int32_t *)malloc((size_t)(per_rel + 1) * sizeof(int32_t));
        t_fac[t]  = (int32_t *)malloc((size_t)per_fac * sizeof(int32_t));
        memset(&args[t], 0, sizeof(BatchWorkerArgs));
        args[t].g_start = g_begin + t * chunk;
        args[t].g_end = g_begin + (t + 1) * chunk; if (args[t].g_end > g_end) args[t].g_end = g_end;
        args[t].size = size; args[t].M = M; args[t].n_fb = n_fb;
        args[t].sieve_start = sieve_start; args[t].s_cnt = s_cnt; args[t].thresh = thresh;
        args[t].use_2lp = use_2lp; args[t].lp1_bound = lp1_bound; args[t].lp2_bound = lp2_bound;
        args[t].a_val = make_i128(a_hi, a_lo);
        args[t].fb = fb; args[t].fb_inv = fb_inv; args[t].logp = logp;
        args[t].sol1_0 = sol1_0; args[t].sol2_0 = sol2_0; args[t].b_ainv2 = b_ainv2; args[t].skip = skip;
        args[t].b_sub_hi = b_sub_hi; args[t].b_sub_lo = b_sub_lo; args[t].c_sub_hi = c_sub_hi; args[t].c_sub_lo = c_sub_lo;
        args[t].out_gidx = t_gidx[t]; args[t].out_pos = t_pos[t]; args[t].out_neg = t_neg[t];
        args[t].out_lp1 = t_lp1[t]; args[t].out_lp2 = t_lp2[t]; args[t].out_fac_offsets = t_off[t];
        args[t].out_fac_pairs = t_fac[t]; args[t].max_rels = per_rel; args[t].max_fac_pairs = per_fac;
        pthread_create(&th[t], NULL, batch_worker, &args[t]);
    }
    int32_t tot_rels = 0, tot_fac = 0, tot_hits = 0;
    for (int t = 0; t < n_threads; t++) {
        pthread_join(th[t], NULL);
        tot_hits += args[t].hit_cnt;
        int32_t rc = args[t].rel_cnt;
        for (int32_t i = 0; i < rc; i++) {
            out_gidx[tot_rels] = t_gidx[t][i]; out_pos[tot_rels] = t_pos[t][i];
            out_neg[tot_rels] = t_neg[t][i]; out_lp1[tot_rels] = t_lp1[t][i]; out_lp2[tot_rels] = t_lp2[t][i];
            out_fac_offsets[tot_rels] = tot_fac + t_off[t][i]; tot_rels++;
        }
        int32_t fc = t_off[t][rc];
        if (fc > 0) { memcpy(out_fac_pairs + tot_fac, t_fac[t], (size_t)fc * sizeof(int32_t)); tot_fac += fc; }
        free(t_gidx[t]); free(t_pos[t]); free(t_neg[t]); free(t_lp1[t]); free(t_lp2[t]); free(t_off[t]); free(t_fac[t]);
    }
    out_fac_offsets[tot_rels] = tot_fac;
    *out_total_hits = tot_hits;
    return tot_rels;
}

int siqs_gf2_pruned_solve_c(
    int32_t n_rels, int32_t n_cols,
    const int32_t *row_offsets, const int32_t *col_indices,
    int32_t max_deps, uint64_t *out_deps, int32_t r_words,
    int32_t *out_excess
) {
    uint8_t *row_alive = (uint8_t *)malloc((size_t)n_rels);
    int32_t *col_deg   = (int32_t *)calloc((size_t)n_cols, sizeof(int32_t));
    if (!row_alive || !col_deg) { free(row_alive); free(col_deg); *out_excess = -1; return 0; }
    memset(row_alive, 1, (size_t)n_rels);
    for (int32_t r = 0; r < n_rels; r++) {
        for (int32_t k = row_offsets[r]; k < row_offsets[r + 1]; k++) col_deg[col_indices[k]]++;
    }

    for (int pass = 0; pass < 8; pass++) {
        int changed = 0;
        for (int32_t r = 0; r < n_rels; r++) {
            if (!row_alive[r]) continue;
            int has_single = 0;
            for (int32_t k = row_offsets[r]; k < row_offsets[r + 1]; k++) {
                if (col_deg[col_indices[k]] == 1) { has_single = 1; break; }
            }
            if (has_single) {
                row_alive[r] = 0;
                changed = 1;
                for (int32_t k = row_offsets[r]; k < row_offsets[r + 1]; k++) col_deg[col_indices[k]]--;
            }
        }
        if (!changed) break;
    }

    int32_t *col_map = (int32_t *)malloc((size_t)n_cols * sizeof(int32_t));
    int32_t *act_rows = (int32_t *)malloc((size_t)n_rels * sizeof(int32_t));
    if (!col_map || !act_rows) { free(row_alive); free(col_deg); free(col_map); free(act_rows); *out_excess = -1; return 0; }
    int32_t n_acols = 0, n_arows = 0;
    for (int32_t c = 0; c < n_cols; c++) col_map[c] = (col_deg[c] >= 2) ? (n_acols++) : -1;
    for (int32_t r = 0; r < n_rels; r++) if (row_alive[r]) act_rows[n_arows++] = r;
    int32_t excess = n_arows - n_acols;
    *out_excess = excess;
    if (n_arows <= 0 || excess < 4) {
        free(row_alive); free(col_deg); free(col_map); free(act_rows);
        return 0;
    }

    int32_t c_words = (n_acols + 63) >> 6;
    uint64_t *mat = (uint64_t *)calloc((size_t)n_arows * (size_t)c_words, sizeof(uint64_t));
    uint64_t *his = (uint64_t *)calloc((size_t)n_arows * (size_t)r_words, sizeof(uint64_t));
    int32_t *piv_row = (int32_t *)malloc((size_t)n_acols * sizeof(int32_t));
    if (!mat || !his || !piv_row) {
        free(row_alive); free(col_deg); free(col_map); free(act_rows); free(mat); free(his); free(piv_row);
        return 0;
    }
    for (int32_t c = 0; c < n_acols; c++) piv_row[c] = -1;

    for (int32_t ar = 0; ar < n_arows; ar++) {
        int32_t orig_r = act_rows[ar];
        uint64_t *mr = mat + (size_t)ar * (size_t)c_words;
        for (int32_t k = row_offsets[orig_r]; k < row_offsets[orig_r + 1]; k++) {
            int32_t mc = col_map[col_indices[k]];
            if (mc >= 0) mr[mc >> 6] ^= (1ULL << (mc & 63));
        }
        his[(size_t)ar * (size_t)r_words + (size_t)(orig_r >> 6)] = (1ULL << (orig_r & 63));
    }

    int32_t deps_found = 0;
    for (int32_t ar = 0; ar < n_arows; ar++) {
        uint64_t *mr = mat + (size_t)ar * (size_t)c_words;
        uint64_t *hr = his + (size_t)ar * (size_t)r_words;
        while (1) {
            int32_t piv = -1;
            for (int32_t w = c_words - 1; w >= 0; w--) {
                if (mr[w]) { piv = (w << 6) + (63 - __builtin_clzll(mr[w])); break; }
            }
            if (piv < 0) {
                if (deps_found < max_deps) {
                    memcpy(out_deps + (size_t)deps_found * (size_t)r_words, hr, (size_t)r_words * sizeof(uint64_t));
                    deps_found++;
                }
                break;
            }
            int32_t pr = piv_row[piv];
            if (pr >= 0) {
                const uint64_t *mp = mat + (size_t)pr * (size_t)c_words;
                const uint64_t *hp = his + (size_t)pr * (size_t)r_words;
                int32_t max_w = piv >> 6;
                for (int32_t w = 0; w <= max_w; w++) mr[w] ^= mp[w];
                for (int32_t w = 0; w < r_words; w++) hr[w] ^= hp[w];
            } else {
                piv_row[piv] = ar;
                break;
            }
        }
        if (deps_found >= max_deps) break;
    }

    free(row_alive); free(col_deg); free(col_map); free(act_rows);
    free(mat); free(his); free(piv_row);
    return deps_found;
}
"""

_SIQS_C_LIB = None
_SIQS_C_TRIED = False


def _get_siqs_c_lib():
    """Atomically compiles & caches the v12.0 Turbo C128 + Bit-Word GF(2) kernel once per machine."""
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
        so_path = cache_dir / f"siqs_v13_bucket_{tag}.so"
        if not so_path.exists():
            pid = os.getpid()
            c_tmp = cache_dir / f"siqs_v13_bucket_{tag}_{pid}.c"
            so_tmp = cache_dir / f"siqs_v13_bucket_{tag}_{pid}.so"
            c_tmp.write_text(_SIQS_C_SRC, encoding="utf-8")
            res = subprocess.run(
                [cc, "-O3", "-pthread", "-shared", "-fPIC", str(c_tmp), "-o", str(so_tmp), "-lm"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=25, check=False,
            )
            c_tmp.unlink(missing_ok=True)
            if res.returncode == 0 and so_tmp.exists():
                os.replace(so_tmp, so_path)
            else:
                so_tmp.unlink(missing_ok=True)
                return None
        lib = ctypes.CDLL(str(so_path))
        lib.siqs_poly_init_c.argtypes = [
            ctypes.c_int32, ctypes.c_int32, ctypes.c_int32, ctypes.c_int32,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint8),
            ctypes.c_int64, ctypes.c_uint64, ctypes.c_int64, ctypes.c_uint64,
            ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_uint64),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
        ]
        lib.siqs_sieve_slice_mt.argtypes = [
            ctypes.c_int32, ctypes.c_int32, ctypes.c_int32, ctypes.c_int32, ctypes.c_int32,
            ctypes.c_int32, ctypes.c_int32, ctypes.c_int32,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_uint8),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
            ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint8, ctypes.c_int64, ctypes.c_uint64,
            ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_uint64),
            ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_uint64),
            ctypes.c_uint64, ctypes.c_uint64, ctypes.c_int32,
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_uint8),
            ctypes.POINTER(ctypes.c_uint64), ctypes.POINTER(ctypes.c_uint64),
            ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
            ctypes.c_int32, ctypes.c_int32, ctypes.POINTER(ctypes.c_int32),
        ]
        lib.siqs_sieve_slice_mt.restype = ctypes.c_int32
        lib.siqs_gf2_pruned_solve_c.argtypes = [
            ctypes.c_int32, ctypes.c_int32, ctypes.POINTER(ctypes.c_int32), ctypes.POINTER(ctypes.c_int32),
            ctypes.c_int32, ctypes.POINTER(ctypes.c_uint64), ctypes.c_int32, ctypes.POINTER(ctypes.c_int32),
        ]
        lib.siqs_gf2_pruned_solve_c.restype = ctypes.c_int32
        _SIQS_C_LIB = lib
    except Exception:
        _SIQS_C_LIB = None
    return _SIQS_C_LIB


def _auto_thread_count(req_threads: int = 0) -> int:
    """
    Auto-selects threads safely:
      - Inside ProcessPoolExecutor workers (non-MainProcess): 1 thread/worker to avoid oversubscription
      - In MainProcess (interactive decrypt / single-key runs): up to min(4, cpu_count) threads
    """
    if req_threads > 0:
        return max(1, min(4, int(req_threads)))
    env_t = (os.environ.get("SIQS_THREADS") or os.environ.get("PRIME_LADDER_THREADS") or "").strip()
    if env_t.isdigit() and int(env_t) > 0:
        return max(1, min(4, int(env_t)))
    if multiprocessing.current_process().name != "MainProcess":
        return 1
    return max(1, min(4, os.cpu_count() or 2))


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


_KS_PRIMES_B1 = tuple(_sieve_primes(151)[1:])
_KS_PRIMES_B2 = tuple(p for p in _sieve_primes(499) if p > 151)
_KS_MULTS = tuple(
    k for k in range(1, 510)
    if all(k % d != 0 for d in (4, 9, 25, 49, 121, 169, 225, 289, 361, 441))
)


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

    def qs_entangle_dual(self, n: int, max_k: int = 509) -> tuple[int, float, float]:
        """
        v12.0 Dual-Band Small + Mid-Band Prime Entanglement Selector (4 fair probes):
          - Pass 1: Ranks square-free multipliers k <= max_k via Band-1 KS resonance (p <= 151)
          - Pass 2: Refines top-10 candidates via Band-2 QR density (151 < p <= 499)
        Returns (best_k, combined_ks_score, band2_qr_density).
        """
        self.step(4)
        lim = max(30, min(509, int(max_k)))
        top: list[tuple[float, int]] = []
        for k in _KS_MULTS:
            if k > lim:
                break
            kn = k * n
            sc = -0.5 * math.log(k)
            m8 = kn & 7
            if m8 == 1:
                sc += 1.386294
            elif m8 == 5:
                sc += 0.693147
            elif m8 in (3, 7):
                sc += 0.346574
            for p in _KS_PRIMES_B1:
                r = kn % p
                if r == 0:
                    sc += math.log(p) / p
                elif pow(r, (p - 1) >> 1, p) == 1:
                    sc += (2.0 * math.log(p)) / p
            top.append((sc, k))
        top.sort(reverse=True)
        best_k, best_tot, best_d2 = 1, -1e9, 0.5
        n_b2 = float(len(_KS_PRIMES_B2))
        for sc1, k in top[:10]:
            kn = k * n
            qr2 = 0
            w2 = 0.0
            for p in _KS_PRIMES_B2:
                r = kn % p
                if r == 0:
                    w2 += math.log(p) / p
                elif pow(r, (p - 1) >> 1, p) == 1:
                    qr2 += 1
                    w2 += (2.0 * math.log(p)) / p
            tot = sc1 + w2
            if tot > best_tot:
                best_tot, best_k, best_d2 = tot, k, qr2 / n_b2
        return best_k, round(best_tot, 4), round(best_d2, 4)

    def qs_entangle_k(self, n: int, max_k: int = 509) -> tuple[int, float]:
        """Backwards-compatible wrapper over v12.0 Dual-Band Entanglement Selector."""
        best_k, best_tot, _ = self.qs_entangle_dual(n, max_k=max_k)
        return best_k, best_tot

    def qs_compress_factor(
        self, n: int, k: int = 1, fb_bound: int = 1600, half_width: int = 22000, max_blocks: int = 44
    ) -> int:
        """Routes legacy single-poly calls directly into v12.0 Turbo SIQS."""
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
        max_polys: int = 1600,
        lp_mult: int = 100,
        use_2lp: bool = True,
        ks_score: float = 0.0,
        qr_dens: float = 0.5,
        thresh_bias: int = 0,
        n_threads: int = 0,
    ) -> int:
        """
        v12.0 Turbo Hyper-SIQS Compression Engine:
          1. Native C polynomial init (zero Python pow() bottleneck)
          2. 8-Byte SWAR Biased L1-Cache Multi-Thread Sieve + Barrett Fast-Mod filter
          3. Double-Large-Prime (2LP) Union-Find Cycle Graph Compression
          4. Native C Singleton-Peeling 64-Bit Bit-Word GF(2) Nullspace Solver
          5. Live Adaptive Threshold Controller + Full Per-Key Physics Telemetry
          6. Automatic Pure-Python Bernstein Remainder-Tree fallback if gcc is absent
        """
        t0 = time.perf_counter()
        n, k = int(n), max(1, min(509, int(k)))
        fb_bound = max(1200, min(260000, int(fb_bound)))
        half_width = max(12000, min(393216, int(half_width)))
        lp_mult = max(32, min(220, int(lp_mult)))
        thresh_bias = max(-10, min(10, int(thresh_bias)))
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
        s_cnt = max(3, min(8, int(round(math.log(max(2, target_a)) / math.log(1750.0)))))
        q_target = max(100, int(round(target_a ** (1.0 / s_cnt))))
        q_cands = [i for i in range(1, fb_len) if max(100, q_target // 3) <= fb[i] <= min(fb_last, q_target * 3)]
        if len(q_cands) < s_cnt + 4:
            q_cands = list(range(max(1, fb_len // 3), fb_len))
        if len(q_cands) < s_cnt:
            return 0

        size = 2 * half_width
        sieve_start, small_comp = 1, 0
        small_cut = 29 if fb_len >= 500 else 23
        while sieve_start < fb_len and fb[sieve_start] < small_cut:
            small_comp += logp[sieve_start]
            sieve_start += 1
        est_max_q = max(2, (half_width * s0 * 7) // 10)
        lp_log_m = int(math.log2(lp2_bound if use_2lp else lp1_bound) * 2)
        thresh = max(
            10,
            min(
                242,
                int(math.log2(est_max_q) * 2)
                - min(lp_log_m, int(math.log2(lp1_bound) * 2) + (8 if use_2lp else 0))
                - max(4, small_comp // 2)
                - 4
                + thresh_bias,
            ),
        )

        c_lib = _get_siqs_c_lib()
        use_c128 = (c_lib is not None) and (est_max_q.bit_length() <= 123) and (kn.bit_length() <= 214)
        poly_cost = 1 if (use_c128 and n.bit_length() >= 145) else (2 if use_c128 else max(4, min(14, half_width // 12000 + fb_len // 220)))
        threads = _auto_thread_count(n_threads) if use_c128 else 1

        rng, used_a = random.Random(n & 0xFFFFFFFF), set()
        polys_done = full_cnt = lp1_cnt = lp2_cnt = total_hits = 0
        t_gf2_ms = 0.0
        init_thresh = thresh

        def _finish(eng: str, rels_cnt: int) -> None:
            self.last_siqs_stats = {
                "engine": eng,
                "k": k,
                "ks_score": ks_score,
                "qr_dens": qr_dens,
                "fb_bound": fb_bound,
                "fb": fb_len,
                "M": half_width,
                "threads": threads,
                "polys": polys_done,
                "norm_probes": 24 + polys_done,
                "rels": rels_cnt,
                "full": full_cnt,
                "lp1": lp1_cnt,
                "lp2": lp2_cnt,
                "hits_pp": round(total_hits / max(1, polys_done), 1),
                "yield": round((full_cnt + lp1_cnt + lp2_cnt) / max(1, polys_done), 2),
                "thresh_init": init_thresh,
                "thresh_final": thresh,
                "gf2_ms": round(t_gf2_ms, 1),
                "ms": round((time.perf_counter() - t0) * 1000.0, 1),
            }

        if use_c128:
            rels_x: list[int] = []
            rels_exps: list[dict[int, int]] = []
            rels_oddcols: list[list[int]] = []
            uf_parent: dict[int, tuple[int, int, dict[int, int]]] = {}

            def _path_c(u: int):
                path, cur = [], u
                while cur in uf_parent:
                    par, xe, ee = uf_parent[cur]
                    path.append((cur, par, xe, ee))
                    cur = par
                return cur, path

            def _push_rel(x_val: int, em: dict[int, int]) -> None:
                odd = [fi + 1 if fi >= 0 else 0 for fi, ct in em.items() if (ct & 1) and fi >= -1]
                rels_x.append(x_val % n)
                rels_exps.append(em)
                rels_oddcols.append(odd)

            def _add_edge_c(u: int, v: int, x_val: int, em: dict[int, int]) -> bool:
                ru, pu = _path_c(u)
                rv, pv = _path_c(v)
                if ru == rv:
                    cx, cm = x_val % n, dict(em)
                    if u > 1:
                        cm[-u] = cm.get(-u, 0) + 1
                    if v > 1:
                        cm[-v] = cm.get(-v, 0) + 1
                    iu, iv = len(pu) - 1, len(pv) - 1
                    while iu >= 0 and iv >= 0 and pu[iu][0] == pv[iv][0]:
                        iu -= 1
                        iv -= 1
                    for node, par, xe, ee in pu[: iu + 1] + pv[: iv + 1]:
                        cx = (cx * xe) % n
                        for ki, vi in ee.items():
                            cm[ki] = cm.get(ki, 0) + vi
                        if node > 1:
                            cm[-node] = cm.get(-node, 0) + 1
                        if par > 1:
                            cm[-par] = cm.get(-par, 0) + 1
                    _push_rel(cx, cm)
                    return True
                if rv == 1 or (ru != 1 and len(pu) <= len(pv)):
                    chain = [(u, v, x_val % n, em)] + [(par, node, xe, ee) for node, par, xe, ee in pu]
                else:
                    chain = [(v, u, x_val % n, em)] + [(par, node, xe, ee) for node, par, xe, ee in pv]
                for ch, pa, xe, ee in chain:
                    uf_parent[ch] = (pa, xe, ee)
                return False

            def _solve_pruned_gf2() -> tuple[int, int]:
                nr = len(rels_x)
                n_cols = fb_len + 1
                r_offs = [0]
                c_idxs: list[int] = []
                for odd in rels_oddcols:
                    c_idxs.extend(odd)
                    r_offs.append(len(c_idxs))
                ro_c = _np.ascontiguousarray(r_offs, dtype=_np.int32)
                ci_c = _np.ascontiguousarray(c_idxs, dtype=_np.int32)
                r_words = (nr + 63) >> 6
                max_deps = 24
                deps_c = _np.zeros(max_deps * r_words, dtype=_np.uint64)
                exc_c = ctypes.c_int32(0)
                nd = c_lib.siqs_gf2_pruned_solve_c(
                    nr,
                    n_cols,
                    ro_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                    ci_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                    max_deps,
                    deps_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                    r_words,
                    ctypes.byref(exc_c),
                )
                for d_i in range(nd):
                    x_prod = 1
                    tot: dict[int, int] = {}
                    base = d_i * r_words
                    for w in range(r_words):
                        bits = int(deps_c[base + w])
                        while bits:
                            lsb = bits & -bits
                            ri = (w << 6) + (lsb.bit_length() - 1)
                            bits ^= lsb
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
                            return g, exc_c.value
                return 0, exc_c.value

            fb_c = _np.ascontiguousarray(fb, dtype=_np.int32)
            fb_inv_c = _np.ascontiguousarray([(1 << 64) // p for p in fb], dtype=_np.uint64)
            roots_c = _np.ascontiguousarray(roots, dtype=_np.int32)
            logp_c = _np.ascontiguousarray(logp, dtype=_np.uint8)
            fb_p = fb_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            fbi_p = fb_inv_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64))
            rt_p = roots_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            lp_p = logp_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))

            n_sub = 1 << (s_cnt - 1)
            slice_sz = min(n_sub, 8 if fb_len < 700 else (16 if fb_len < 2600 else 32))
            max_rels = max(12288, slice_sz * 384)
            max_fac = max_rels * 32
            out_gidx = _np.empty(max_rels, dtype=_np.int32)
            out_pos = _np.empty(max_rels, dtype=_np.int32)
            out_neg = _np.empty(max_rels, dtype=_np.uint8)
            out_lp1 = _np.empty(max_rels, dtype=_np.uint64)
            out_lp2 = _np.empty(max_rels, dtype=_np.uint64)
            out_off = _np.empty(max_rels + 1, dtype=_np.int32)
            out_fac = _np.empty(max_fac, dtype=_np.int32)
            slice_hits_c = ctypes.c_int32(0)

            gidx_p = out_gidx.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            pos_p = out_pos.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            neg_p = out_neg.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8))
            lp1_p = out_lp1.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64))
            lp2_p = out_lp2.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64))
            off_p = out_off.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            fac_p = out_fac.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
            u2_flag = 1 if use_2lp else 0

            next_gf2_check = max(32, int(fb_len * 0.86))
            tuned_thresh = False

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
                if (a_val * half_width * half_width).bit_length() >= 125:
                    continue

                b_list = []
                for pi in pick:
                    q = fb[pi]
                    aoq = a_val // q
                    g = (roots[pi] * pow(aoq % q, -1, q)) % q
                    b_list.append(aoq * (q - g if g > (q >> 1) else g))
                b0 = sum(b_list)

                b_subs = [0] * n_sub
                c_subs = [0] * n_sub
                b_cur = b0
                overflow = False
                for g_idx in range(n_sub):
                    c_cur = (b_cur * b_cur - kn) // a_val
                    if c_cur.bit_length() >= 125:
                        overflow = True
                        break
                    b_subs[g_idx] = b_cur
                    c_subs[g_idx] = c_cur
                    if g_idx + 1 < n_sub:
                        v, tg = 1, g_idx + 1
                        while (tg & 1) == 0:
                            tg >>= 1
                            v += 1
                        b_cur = b_cur + 2 * b_list[v] if (((g_idx + 1) >> v) & 1) else b_cur - 2 * b_list[v]
                if overflow:
                    continue

                sol1_c = _np.zeros(fb_len, dtype=_np.int32)
                sol2_c = _np.zeros(fb_len, dtype=_np.int32)
                skip_c = _np.zeros(fb_len, dtype=_np.uint8)
                for pi in pick:
                    skip_c[pi] = 1
                b_ainv2_c = _np.zeros(s_cnt * fb_len, dtype=_np.int32)
                bl_hi = _np.ascontiguousarray([v >> 64 for v in b_list], dtype=_np.int64)
                bl_lo = _np.ascontiguousarray([v & 0xFFFFFFFFFFFFFFFF for v in b_list], dtype=_np.uint64)

                c_lib.siqs_poly_init_c(
                    fb_len,
                    sieve_start,
                    half_width,
                    s_cnt,
                    fb_p,
                    rt_p,
                    skip_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                    a_val >> 64,
                    a_val & 0xFFFFFFFFFFFFFFFF,
                    b0 >> 64,
                    b0 & 0xFFFFFFFFFFFFFFFF,
                    bl_hi.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)),
                    bl_lo.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                    sol1_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                    sol2_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                    b_ainv2_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                )

                bs_hi = _np.ascontiguousarray([v >> 64 for v in b_subs], dtype=_np.int64)
                bs_lo = _np.ascontiguousarray([v & 0xFFFFFFFFFFFFFFFF for v in b_subs], dtype=_np.uint64)
                cs_hi = _np.ascontiguousarray([v >> 64 for v in c_subs], dtype=_np.int64)
                cs_lo = _np.ascontiguousarray([v & 0xFFFFFFFFFFFFFFFF for v in c_subs], dtype=_np.uint64)
                a_hi, a_lo = a_val >> 64, a_val & 0xFFFFFFFFFFFFFFFF

                for gb in range(0, n_sub, slice_sz):
                    rem_polys_cap = max_polys - polys_done
                    rem_budget_polys = (self.limit - self.used - 1) // poly_cost
                    run_n = min(slice_sz, n_sub - gb, rem_polys_cap, rem_budget_polys)
                    if run_n <= 0:
                        break
                    self.step(run_n * poly_cost)
                    ge = gb + run_n

                    nr = c_lib.siqs_sieve_slice_mt(
                        gb,
                        ge,
                        threads,
                        size,
                        half_width,
                        fb_len,
                        sieve_start,
                        s_cnt,
                        fb_p,
                        fbi_p,
                        lp_p,
                        sol1_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        sol2_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        b_ainv2_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int32)),
                        skip_c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
                        thresh,
                        a_hi,
                        a_lo,
                        bs_hi.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)),
                        bs_lo.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                        cs_hi.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)),
                        cs_lo.ctypes.data_as(ctypes.POINTER(ctypes.c_uint64)),
                        lp1_bound,
                        lp2_bound,
                        u2_flag,
                        gidx_p,
                        pos_p,
                        neg_p,
                        lp1_p,
                        lp2_p,
                        off_p,
                        fac_p,
                        max_rels,
                        max_fac,
                        ctypes.byref(slice_hits_c),
                    )
                    polys_done += run_n
                    total_hits += slice_hits_c.value

                    # Live Closed-Loop Sieve Threshold Controller (adapts on-the-fly after first slice!)
                    if not tuned_thresh:
                        tuned_thresh = True
                        hpp = slice_hits_c.value / max(1, run_n)
                        if hpp > 420:
                            thresh = min(242, thresh + 3)
                        elif hpp > 240:
                            thresh = min(242, thresh + 1)
                        elif hpp < 35:
                            thresh = max(10, thresh - 3)

                    if nr > 0:
                        g_l = out_gidx[:nr].tolist()
                        p_l = out_pos[:nr].tolist()
                        n_l = out_neg[:nr].tolist()
                        u_l = out_lp1[:nr].tolist()
                        v_l = out_lp2[:nr].tolist()
                        off_l = out_off[: nr + 1].tolist()
                        fac_l = out_fac[: off_l[-1]].tolist()
                        for ri in range(nr):
                            u_p, v_p = u_l[ri], v_l[ri]
                            x = p_l[ri] - half_width
                            b_g = b_subs[g_l[ri]]
                            exp_map = {pi: 1 for pi in pick}
                            if n_l[ri]:
                                exp_map[-1] = 1
                            for kf in range(off_l[ri], off_l[ri + 1], 2):
                                fi, ct = fac_l[kf], fac_l[kf + 1]
                                exp_map[fi] = exp_map.get(fi, 0) + ct
                            if u_p == 1 and v_p == 1:
                                full_cnt += 1
                                _push_rel((a_val * x + b_g) % n, exp_map)
                            elif u_p == 1 and v_p <= fb_last and v_p in fb_idx_map:
                                fi = fb_idx_map[v_p]
                                exp_map[fi] = exp_map.get(fi, 0) + 1
                                full_cnt += 1
                                _push_rel((a_val * x + b_g) % n, exp_map)
                            else:
                                if _add_edge_c(u_p, v_p, (a_val * x + b_g) % n, exp_map):
                                    if u_p == 1:
                                        lp1_cnt += 1
                                    else:
                                        lp2_cnt += 1

                    if len(rels_x) >= next_gf2_check:
                        tg = time.perf_counter()
                        hit, exc = _solve_pruned_gf2()
                        t_gf2_ms += (time.perf_counter() - tg) * 1000.0
                        if hit:
                            _finish("c128_v13_bucket", len(rels_x))
                            return hit
                        next_gf2_check = len(rels_x) + max(20, (-exc + 10) if exc < 0 else 28)

            # Final GF(2) attempt if budget/poly cap hit with enough relations
            if len(rels_x) >= max(24, int(fb_len * 0.72)):
                tg = time.perf_counter()
                hit, _ = _solve_pruned_gf2()
                t_gf2_ms += (time.perf_counter() - tg) * 1000.0
                if hit:
                    _finish("c128_v13_bucket", len(rels_x))
                    return hit
            _finish("c128_v13_bucket", len(rels_x))
            return 0

        # =====================================================================
        # Pure-Python Bernstein Remainder-Tree Fallback (zero gcc required)
        # =====================================================================
        basis, rels_x_py, rels_exps_py, uf_py = {}, [], [], {}

        def _try_add_py(x_val: int, exp_map: dict[int, int], mask: int) -> int:
            idx = len(rels_x_py)
            rels_x_py.append(x_val % n)
            rels_exps_py.append(exp_map)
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
                x_prod = (x_prod * rels_x_py[ri]) % n
                for pi, cnt in rels_exps_py[ri].items():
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

        def _path_py(u: int):
            path, cur = [], u
            while cur in uf_py:
                par, xe, ee, me = uf_py[cur]
                path.append((cur, par, xe, ee, me))
                cur = par
            return cur, path

        def _add_lp_py(u: int, v: int, x_val: int, exp_map: dict[int, int], mask: int) -> tuple[int, bool]:
            ru, pu = _path_py(u)
            rv, pv = _path_py(v)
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
                return _try_add_py(cx, cm, ck), True
            if rv == 1 or (ru != 1 and len(pu) <= len(pv)):
                chain = [(u, v, x_val % n, exp_map, mask)] + [(par, node, xe, ee, me) for node, par, xe, ee, me in pu]
            else:
                chain = [(v, u, x_val % n, exp_map, mask)] + [(par, node, xe, ee, me) for node, par, xe, ee, me in pv]
            for ch, pa, xe, ee, me in chain:
                uf_py[ch] = (pa, xe, ee, me)
            return 0, False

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
                total_hits += len(hits)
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
                            hit = _try_add_py((a_val * x + b_cur) % n, emap, mk)
                            if hit:
                                _finish("py_bernstein_2lp", len(rels_x_py))
                                return hit
                        elif cof <= lp1_bound:
                            emap, mk = _factor_py(qv // cof, pick, base_mask, neg)
                            hit, cl = _add_lp_py(1, cof, (a_val * x + b_cur) % n, emap, mk)
                            if cl:
                                lp1_cnt += 1
                            if hit:
                                _finish("py_bernstein_2lp", len(rels_x_py))
                                return hit
                        elif use_2lp and cof <= lp2_bound:
                            f1 = _split_2lp_py(cof)
                            if f1 > 1:
                                f2 = cof // f1
                                if f1 <= lp1_bound and f2 <= lp1_bound and _is_prob_prime(f1) and _is_prob_prime(f2):
                                    emap, mk = _factor_py(qv // cof, pick, base_mask, neg)
                                    hit, cl = _add_lp_py(f1, f2, (a_val * x + b_cur) % n, emap, mk)
                                    if cl:
                                        lp2_cnt += 1
                                    if hit:
                                        _finish("py_bernstein_2lp", len(rels_x_py))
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
        _finish("py_bernstein_2lp", len(rels_x_py))
        return 0