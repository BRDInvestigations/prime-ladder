# Prime Ladder v3 — Bit-by-Bit AI & Equation Discovery Report
- **Unlocked AI Stage:** **`12-bit` RSA** (`n <= 4,095`, ~`4` digits) | **Interactive Decrypt Limit:** `2 char(s) (A-Z/0-9)` OR integer `<= 2,047`
- **Active Stage Blind Score:** `100.0%` accuracy | `6.7` avg probes (Cap: `128`) | `97375` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.875, "b2": 0.781, "b3": 0.844, "b4": 0.781, "b5": 0.938}`
- **Permanent DB Memory (`data/rsa_lab.db`):** `7` cycles | `5` user tests | `607` unique remainder->prime rules (`1560` observations) | Full archive: `reports/FULL_HISTORY.md`
- **Cost Optimization Ledger:** `1` Gemini calls vs. `6` local **$0.00** cycles | Tokens: `26796` (`24576` thinking)

## 0. Interactive User Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault Unsealed After | Verified |
|---:|---|---|---|---|---|---|---|---|
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | External (`pow(m,e,n)==c`) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | External (`pow(m,e,n)==c`) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | Seal `a79e9d0f` -> `d=2459, m=388` | **PASS** |
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | External (`pow(m,e,n)==c`) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #7 | **11b** | 32 | 0.985 | 97.7% | 75.0% | **100.0%** | `+25.0%` | `58.7->5.3` | `129778 k/s` | Saved | UP! | `{"ml_bit_beam": 27, "ml_prime_pair_sieve": 5}` |
| #6 | **10b** | 15 | 0.990 | 98.4% | 93.3% | **100.0%** | `+6.7%` | `56.5->4.9` | `116451 k/s` | Saved | UP! | `{"ml_bit_beam": 13, "ml_prime_pair_sieve": 2}` |
| #5 | **9b** | 10 | 0.853 | 98.3% | 100.0% | **100.0%** | `+0.0%` | `19.0->5.4` | `77640 k/s` | Saved | UP! | `{"ml_bit_beam": 8, "ml_cipher_lap_root": 1, "ml_prime_pair_sieve": 1}` |
| #4 | **8b** | 5 | -2.416 | 98.4% | 100.0% | **100.0%** | `+0.0%` | `10.0->5.4` | `50000 k/s` | Saved | UP! | `{"ml_bit_beam": 5}` |
| #3 | **7b** | 62 | 1.000 | 98.7% | 100.0% | **100.0%** | `+0.0%` | `8.1->4.7` | `216773 k/s` | Saved | UP! | `{"ml_bit_beam": 61, "ml_cipher_lap_root": 1}` |
| #2 | **6b** | 23 | 1.000 | 99.5% | 100.0% | **100.0%** | `+0.0%` | `5.7->2.2` | `164501 k/s` | Saved | UP! | `{"ml_bit_beam": 23}` |
| #1 | **6b** | 29 | 0.824 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `128.0->128.0` | `0 k/s` | Yes | - | `{}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 11 | `(2177, 521) -> 7*311` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 10 | `(2779, 1130) -> 7*397` |
| `19` | `257` | `-1` | `(29, 11)` | 95.0% | 10 | `(3799, 154) -> 29*131` |
| `25` | `11` | `-1` | `(5, 11)` | 99.5% | 9 | `(3505, 1873) -> 5*701` |
| `23` | `7` | `1` | `(7, 29)` | 97.7% | 9 | `(2183, 189) -> 37*59` |
| `19` | `17` | `-1` | `(7, 7)` | 95.6% | 9 | `(3199, 1667) -> 7*457` |
| `25` | `17` | `-1` | `(5, 11)` | 99.5% | 8 | `(3505, 3388) -> 5*701` |
| `5` | `257` | `1` | `(5, 7)` | 99.5% | 8 | `(3035, 2297) -> 5*607` |
| `25` | `5` | `1` | `(5, 23)` | 99.5% | 8 | `(3265, 3163) -> 5*653` |
| `23` | `13` | `-1` | `(7, 29)` | 97.2% | 8 | `(3293, 604) -> 37*89` |

## 3. Out-of-the-Box Evolved Equations (Genetic Discovery — $0 API)
| Bits | Source | Target | Discovered Public-Only Equation | Train Corr | Unseen Val Corr | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 11b | `python_genetic` | `p_over_isqrt_n` | `((r_norm /+ n_mod7) - pop_diff)` | 0.227 | **0.268** | **VERIFIED** |
| 10b | `python_genetic` | `p_over_isqrt_n` | `((r_norm /+ c_ratio) /+ n_mod30)` | 0.264 | **0.214** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #7 | `BLIND_FINAL_TEST` | `(29, 1199, 331)` | elim=96.9%, beam_p=[3, 19, 11], q/p=9.84 | `ml_bit_beam` (3p) | `m=1024, d=149` | `[0be0624c]` `11*109, d=149, m=1024` | **OK** |
| #7 | `BLIND_FINAL_TEST` | `(5, 1299, 101)` | elim=99.5%, beam_p=[3, 11, 19], q/p=147.76 | `ml_bit_beam` (4p) | `m=779, d=173` | `[a94711db]` `3*433, d=173, m=779` | **OK** |
| #7 | `BLIND_PRACTICE` | `(11, 1829, 445)` | elim=97.3%, beam_p=[19, 23, 3], q/p=2.07 | `ml_bit_beam` (11p) | `m=396, d=791` | `[22b6ed7f]` `31*59, d=791, m=396` | **OK** |
| #7 | `BLIND_PRACTICE` | `(3, 2031, 1453)` | elim=99.5%, beam_p=[3, 19, 7], q/p=219.81 | `ml_bit_beam` (6p) | `m=1567, d=451` | `[658196b6]` `3*677, d=451, m=1567` | **OK** |
| #7 | `OPEN_BOOK_TRAIN` | `(7, 1253, 18)` | Learned: p%30=7, q%30=29, q/p=25.57 | `open_book_fit` (0p) | `m=242, d=763` | `[OPEN (Tr]` `7*179, d=763, m=242` | **OK** |
| #6 | `BLIND_FINAL_TEST` | `(17, 917, 9)` | elim=97.1%, beam_p=[5, 7, 13], q/p=14.49 | `ml_bit_beam` (5p) | `m=704, d=413` | `[ed4e80fd]` `7*131, d=413, m=704` | **OK** |
| #6 | `BLIND_FINAL_TEST` | `(17, 791, 785)` | elim=97.1%, beam_p=[5, 7, 21], q/p=14.56 | `ml_bit_beam` (5p) | `m=589, d=593` | `[9608b8c0]` `7*113, d=593, m=589` | **OK** |
| #6 | `BLIND_PRACTICE` | `(11, 689, 475)` | elim=97.3%, beam_p=[3, 11, 19], q/p=3.67 | `ml_prime_pair_sieve` (14p) | `m=41, d=227` | `[e890c0de]` `13*53, d=227, m=41` | **OK** |
| #6 | `BLIND_PRACTICE` | `(3, 517, 125)` | elim=99.2%, beam_p=[11, 3, 15], q/p=5.49 | `ml_cipher_lap_root` (4p) | `m=5, d=None` | `[969d79b0]` `11*47, d=307, m=5` | **OK** |
| #6 | `OPEN_BOOK_TRAIN` | `(29, 703, 172)` | Learned: p%30=19, q%30=7, q/p=1.95 | `open_book_fit` (0p) | `m=39, d=581` | `[OPEN (Tr]` `19*37, d=581, m=39` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 11b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.7% prime pairs; trained 204 keys (0 replayed); saved 53.4 probes | `+19.4%` | `+25.0%` | **VERIFIED** |
| 10b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.4% prime pairs; trained 95 keys (0 replayed); saved 51.6 probes | `+0.0%` | `+6.7%` | **VERIFIED** |
| 9b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.3% prime pairs; trained 42 keys (0 replayed); saved 13.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 8b | `python_ml` | Bit-Beam + Prime Elimination (`frac_above_isqrt`) | Eliminated 98.4% prime pairs; trained 21 keys (0 replayed); saved 4.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 7b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.7% prime pairs; trained 186 keys (0 replayed); saved 3.5 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 6b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_19`) | Eliminated 99.5% prime pairs; trained 68 keys (0 replayed); saved 3.5 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 6b | `python_ml` | Open-Book->Blind Transfer (`n_mod_3`) | Trained on private (p,q,d,phi); predicted blind totient jump & 4uvn multipliers (n_mod_3 imp=0.484, saved 0.0 probes) | `+0.0%` | `+0.0%` | **REJECTED** |

## 7. Latest Gemini Code Audit (Call #1 — REJECTED/SKIPPED)
- **Rationale:** API/Parse Guard caught error: JSON parse failed (status=incomplete, thought_tokens=24576): Empty response text (model output was truncated or blank). (`26796` tokens, `24576` thinking)

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget


def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
    if val < 0 or e <= 0:
        return None
    if val in (0, 1):
        return val
    lo = 1 << ((val.bit_length() - 1) // e)
    hi = lo << 1
    while lo <= hi:
        budget.step()
        mid = (lo + hi) // 2
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _derive_private_and_decrypt(p: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None, None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    m = pow(c, d, n)
    return m, d


def _check_prime_candidate(cand: int, root: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    if cand < 3 or cand > root:
        return None, None
    # Crossing-off rule: RSA guarantees gcd(e, p - 1) == 1, so skip impossible primes immediately
    if math.gcd(e, cand - 1) != 1:
        return None, None
    if n % cand == 0:
        return _derive_private_and_decrypt(cand, n, e, c)
    return None, None


def _try_fermat_candidate(
    cand_a: int,
    min_a: int,
    valid_mod12: set[int],
    n: int,
    e: int,
    c: int,
) -> tuple[int | None, int | None]:
    if cand_a < min_a or (cand_a % 12) not in valid_mod12:
        return None, None
    b2 = cand_a * cand_a - n
    if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
        return None, None
    b = math.isqrt(b2)
    if b * b == b2 and 1 < (cand_a - b) < n:
        return _derive_private_and_decrypt(cand_a - b, n, e, c)
    return None, None


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
    """
    Strictly blind public-key cracker. Receives ONLY (e, n, c) and public AI/elimination hints.
    Every single for/while loop calls budget.step().
    Returns (recovered_m, derived_private_d_or_None, method_tag).
    """
    hints = ml_hints or {}
    root = math.isqrt(n)

    g = math.gcd(c, n)
    if 1 < g < n:
        m, d = _derive_private_and_decrypt(g, n, e, c)
        return m, d, "gcd_shared"

    # Stage 1: AI Ciphertext Low-Lap Root (reverses remainder without needing private key d)
    if e <= 17:
        for k in hints.get("cand_laps", [0])[:4]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: Pure AI Bit-by-Bit Beam Candidates (direct prime predictions from bit probabilities)
    for p_cand in hints.get("p_beam_candidates", [])[:10]:
        budget.step()
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: Reverse Remainder Prime-Pair Sieve (mod-30 legal buckets + e-coprime crossing-off)
    ranked_res = hints.get("ranked_p_mod30", [])[:4]
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        if 3 in ranked_res and n % 3 == 0:
            m, d = _derive_private_and_decrypt(3, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        if 5 in ranked_res and n % 5 == 0:
            m, d = _derive_private_and_decrypt(5, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

        base30 = (p_est // 30) * 30
        for step_idx in range(5):
            budget.step()
            offset = step_idx * 30
            for r30 in ranked_res:
                budget.step()
                m, d = _check_prime_candidate(base30 + offset + r30, root, n, e, c)
                if m is not None:
                    return m, d, "ml_prime_pair_sieve"
                if offset > 0:
                    m, d = _check_prime_candidate(base30 - offset + r30, root, n, e, c)
                    if m is not None:
                        return m, d, "ml_prime_pair_sieve"

    # Stage 4: ML Direct Totient / Prime-Sum Jump around predicted a = (p + q) / 2
    a_est = hints.get("pred_a_center", 0)
    valid_mod12 = set(hints.get("valid_a_mod12", range(12)))
    min_a = math.isqrt(n - 1) + 1
    if a_est >= min_a:
        for delta in range(12):
            budget.step()
            m, d = _try_fermat_candidate(a_est + delta, min_a, valid_mod12, n, e, c)
            if m is not None:
                return m, d, "ml_totient_jump"
            if delta > 0:
                m, d = _try_fermat_candidate(a_est - delta, min_a, valid_mod12, n, e, c)
                if m is not None:
                    return m, d, "ml_totient_jump"

    # Stage 5: ML Warped Lehman-Fermat (4*u*v*n = A^2 - B^2 from continued-fraction quantiles)
    for k in hints.get("lehman_multipliers", [1])[:12]:
        budget.step()
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        for offset in range(2):
            budget.step()
            a = a_start + offset
            b2 = a * a - kn4
            if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
                continue
            b = math.isqrt(b2)
            if b * b == b2:
                f = math.gcd(a - b, n)
                if 1 < f < n:
                    m, d = _derive_private_and_decrypt(f, n, e, c)
                    return m, d, "ml_lehman_warp"

    # Stage 6: ML Residue-Sieved Fermat on (p + q) mod 24
    a = min_a
    while budget.used < budget.limit:
        budget.step()
        m, d = _try_fermat_candidate(a, min_a, valid_mod12, n, e, c)
        if m is not None:
            return m, d, "ml_residue_fermat"
        a += 1

    return None, None, "budget_exhausted"
```
