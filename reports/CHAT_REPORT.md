# Prime Ladder v3 — Bit-by-Bit AI & Equation Discovery Report
- **Unlocked AI Stage:** **`18-bit` RSA** (`n <= 262,143`, ~`6` digits) | **Interactive Decrypt Limit:** `3 char(s) (A-Z/0-9)` OR integer `<= 131,071`
- **Active Stage Blind Score:** `79.3%` accuracy | `51.2` avg probes (Cap: `128`) | `58960` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.734, "b2": 0.562, "b3": 0.703, "b4": 0.562, "b5": 0.719, "b6": 0.656, "b7": 0.906, "b8": 0.859}`
- **Permanent DB Memory (`data/rsa_lab.db`):** `13` cycles | `5` user tests | `1101` unique remainder->prime rules (`4105` observations) | Full archive: `reports/FULL_HISTORY.md`
- **Cost Optimization Ledger:** `1` Gemini calls vs. `12` local **$0.00** cycles | Tokens: `26796` (`24576` thinking)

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
| #13 | **17b** | 64 | 0.785 | 97.3% | 25.0% | **95.3%** | `+70.3%` | `100.5->31.3` | `85505 k/s` | Saved | UP! | `{"budget_exhausted": 3, "ml_residue_fermat": 6, "ml_bit_beam": 24, "ml_prime_pair_sieve": 21, "ml_lehman_warp": 9, "ml_cipher_lap_root": 1}` |
| #12 | **16b** | 67 | 0.766 | 97.0% | 22.4% | **94.0%** | `+71.6%` | `106.9->24.6` | `98048 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 2, "ml_prime_pair_sieve": 9, "ml_bit_beam": 40, "ml_residue_fermat": 2, "ml_lehman_warp": 9, "budget_exhausted": 4, "ml_totient_jump": 1}` |
| #11 | **15b** | 69 | 0.883 | 97.4% | 27.5% | **98.6%** | `+71.0%` | `104.8->18.5` | `117404 k/s` | Saved | UP! | `{"ml_bit_beam": 46, "ml_totient_jump": 2, "ml_prime_pair_sieve": 11, "ml_lehman_warp": 6, "ml_cipher_lap_root": 1, "ml_residue_fermat": 2, "budget_exhausted": 1}` |
| #10 | **14b** | 62 | 0.929 | 97.2% | 40.3% | **96.8%** | `+56.5%` | `96.9->18.0` | `121039 k/s` | Saved | UP! | `{"ml_bit_beam": 42, "ml_prime_pair_sieve": 12, "budget_exhausted": 2, "ml_totient_jump": 1, "ml_lehman_warp": 4, "ml_residue_fermat": 1}` |
| #9 | **13b** | 60 | 0.951 | 97.3% | 41.7% | **100.0%** | `+58.3%` | `91.0->7.9` | `185265 k/s` | Saved | UP! | `{"ml_bit_beam": 49, "ml_prime_pair_sieve": 6, "ml_cipher_lap_root": 2, "ml_lehman_warp": 2, "ml_totient_jump": 1}` |
| #8 | **12b** | 60 | 0.935 | 97.5% | 61.7% | **100.0%** | `+38.3%` | `74.7->5.1` | `214160 k/s` | Saved | UP! | `{"ml_bit_beam": 58, "ml_prime_pair_sieve": 1, "ml_lehman_warp": 1}` |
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
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 20 | `(249979, 32053) -> 457*547` |
| `19` | `17` | `-1` | `(7, 7)` | 95.6% | 15 | `(111019, 60623) -> 67*1657` |
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 15 | `(42587, 23179) -> 37*1151` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 14 | `(153979, 87951) -> 7*21997` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 14 | `(200687, 47168) -> 101*1987` |
| `23` | `7` | `1` | `(7, 29)` | 97.7% | 14 | `(42623, 33211) -> 7*6089` |
| `1` | `5` | `1` | `(7, 13)` | 97.2% | 13 | `(105091, 35921) -> 7*15013` |
| `23` | `13` | `-1` | `(7, 29)` | 97.2% | 13 | `(87773, 75137) -> 7*12539` |
| `11` | `11` | `1` | `(7, 23)` | 97.3% | 13 | `(118511, 7260) -> 37*3203` |
| `19` | `257` | `-1` | `(29, 11)` | 95.0% | 13 | `(80299, 10787) -> 59*1361` |

## 3. Out-of-the-Box Evolved Equations (Genetic Discovery — $0 API)
| Bits | Source | Target | Discovered Public-Only Equation | Train Corr | Unseen Val Corr | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 15b | `python_genetic` | `p_over_isqrt_n` | `((euler_res /+ n_mod7) /+ euler_res)` | 0.273 | **0.273** | **VERIFIED** |
| 11b | `python_genetic` | `p_over_isqrt_n` | `((r_norm /+ n_mod7) - pop_diff)` | 0.227 | **0.268** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #13 | `BLIND_FINAL_TEST` | `(3, 105187, 90833)` | elim=99.2%, beam_p=[51, 59, 19], q/p=19.65 | `ml_residue_fermat` (91p) | `m=57050, d=69691` | `[b82f5737]` `293*359, d=69691, m=57050` | **OK** |
| #13 | `BLIND_FINAL_TEST` | `(5, 96491, 89654)` | elim=98.1%, beam_p=[85, 117, 69], q/p=9.21 | `budget_exhausted` (128p) | `m=None, d=None` | `[87187ebd]` `47*2053, d=37757, m=63991` | **MISS** |
| #13 | `BLIND_PRACTICE` | `(13, 93511, 40764)` | elim=95.8%, beam_p=[11, 139, 9], q/p=522.20 | `ml_bit_beam` (4p) | `m=91007, d=13077` | `[b54cbb22]` `11*8501, d=13077, m=91007` | **OK** |
| #13 | `BLIND_PRACTICE` | `(23, 96413, 62708)` | elim=97.0%, beam_p=[31, 23, 15], q/p=16.38 | `ml_prime_pair_sieve` (12p) | `m=33987, d=66023` | `[88bfea84]` `67*1439, d=66023, m=33987` | **OK** |
| #13 | `OPEN_BOOK_TRAIN` | `(3, 117277, 89597)` | Learned: p%30=23, q%30=29, q/p=221.70 | `open_book_fit` (0p) | `m=56294, d=74771` | `[OPEN (Tr]` `23*5099, d=74771, m=56294` | **OK** |
| #12 | `BLIND_FINAL_TEST` | `(29, 51251, 30463)` | elim=96.9%, beam_p=[43, 41, 47], q/p=17.86 | `ml_prime_pair_sieve` (14p) | `m=37669, d=12125` | `[0fb79d18]` `53*967, d=12125, m=37669` | **OK** |
| #12 | `BLIND_FINAL_TEST` | `(7, 63827, 2187)` | elim=97.7%, beam_p=[21, 5, 85], q/p=13.21 | `ml_cipher_lap_root` (2p) | `m=3, d=None` | `[e000d6fb]` `83*769, d=44983, m=3` | **OK** |
| #12 | `BLIND_PRACTICE` | `(23, 51113, 34051)` | elim=97.0%, beam_p=[7, 23, 39], q/p=29.84 | `ml_lehman_warp` (79p) | `m=39748, d=30671` | `[71c61fac]` `79*647, d=30671, m=39748` | **OK** |
| #12 | `BLIND_PRACTICE` | `(11, 47849, 23263)` | elim=97.3%, beam_p=[7, 3, 71], q/p=7.44 | `ml_prime_pair_sieve` (23p) | `m=33333, d=4271` | `[bfbcfac6]` `59*811, d=4271, m=33333` | **OK** |
| #12 | `OPEN_BOOK_TRAIN` | `(23, 33527, 28152)` | Learned: p%30=13, q%30=29, q/p=198.38 | `open_book_fit` (0p) | `m=15589, d=29591` | `[OPEN (Tr]` `13*2579, d=29591, m=15589` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 17b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.3% prime pairs; trained 406 keys (0 replayed); saved 69.2 probes | `+61.2%` | `+70.3%` | **VERIFIED** |
| 16b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.0% prime pairs; trained 402 keys (0 replayed); saved 82.3 probes | `+67.7%` | `+71.6%` | **VERIFIED** |
| 15b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_7`) | Eliminated 97.4% prime pairs; trained 405 keys (0 replayed); saved 86.3 probes | `+55.2%` | `+71.0%` | **VERIFIED** |
| 14b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.2% prime pairs; trained 398 keys (0 replayed); saved 78.8 probes | `+56.2%` | `+56.5%` | **VERIFIED** |
| 13b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.3% prime pairs; trained 391 keys (0 replayed); saved 83.1 probes | `+38.8%` | `+58.3%` | **VERIFIED** |
| 12b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.5% prime pairs; trained 367 keys (0 replayed); saved 69.6 probes | `+41.0%` | `+38.3%` | **VERIFIED** |
| 11b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.7% prime pairs; trained 204 keys (0 replayed); saved 53.4 probes | `+19.4%` | `+25.0%` | **VERIFIED** |
| 10b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.4% prime pairs; trained 95 keys (0 replayed); saved 51.6 probes | `+0.0%` | `+6.7%` | **VERIFIED** |
| 9b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.3% prime pairs; trained 42 keys (0 replayed); saved 13.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 8b | `python_ml` | Bit-Beam + Prime Elimination (`frac_above_isqrt`) | Eliminated 98.4% prime pairs; trained 21 keys (0 replayed); saved 4.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 7b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 98.7% prime pairs; trained 186 keys (0 replayed); saved 3.5 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 6b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_19`) | Eliminated 99.5% prime pairs; trained 68 keys (0 replayed); saved 3.5 probes | `+0.0%` | `+0.0%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #13 | 17b | `(23, 127181, 35564)` | `16.056` | `4.075` | 128 | `budget_exhausted` |
| #13 | 17b | `(11, 106259, 75110)` | `30.525` | `11.385` | 128 | `budget_exhausted` |
| #13 | 17b | `(5, 96491, 89654)` | `43.681` | `9.210` | 128 | `budget_exhausted` |
| #12 | 16b | `(13, 37637, 14455)` | `10.115` | `16.620` | 128 | `budget_exhausted` |
| #12 | 16b | `(17, 65531, 9162)` | `181.526` | `66.782` | 128 | `budget_exhausted` |
| #12 | 16b | `(257, 57691, 24061)` | `60.032` | `29.320` | 128 | `budget_exhausted` |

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
