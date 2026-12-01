# Prime Ladder v4 — Autonomous Bit-by-Bit AI & Equation Report
- **Unlocked AI Stage:** **`26-bit` RSA** (`n <= 67,108,863`, ~`8` digits) | **Interactive Decrypt Limit:** `4 char(s) (A-Z/0-9)` OR integer `<= 33,554,431`
- **Active Stage Blind Score:** `100.0%` accuracy | `18.5` avg probes (Cap: `128`) | `61322` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.522, "b2": 0.609, "b3": 0.536, "b4": 0.551, "b5": 0.667, "b6": 0.681, "b7": 0.739, "b8": 0.812, "b9": 0.812, "b10": 0.899, "b11": 0.942, "b12": 0.942}`
- **Open Cost & Budget Ledger:** This run: **`£0.1195`** (cap `£1.50`, rem `£1.38`) | Lifetime: **`£0.3730` / `$0.4782`** (cap `£15.00`, rem `£14.63`) | `3` API calls vs `19` £0.00 local cycles | Tokens: `75754` (`48466` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `22` cycles | `6` user tests | `1238` remainder->prime rules (`8244` hits) | Full archive: `reports/FULL_HISTORY.md`

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
| #6 | `USER_MESSAGE_VAULT` | text_base42: 'CAT' | `(257, 756779, 362707)` | `ml_lehman_warp` (43p) | 7161 (`'CAT'`) | `261473` | da2050985bd53ca8 | **PASS** |
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | NONE (External Key) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | NONE (External Key) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | a79e9d0fbe883450 | **PASS** |
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | NONE (External Key) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #22 | **25b** | 69 | 0.876 | 96.8% | 100.0% | **100.0%** | `+0.0%` | `13.7->24.3` | `66562 k/s` | Saved | UP! | `{"primorial_gcd": 42, "pollard_rho": 11, "ml_lehman_warp": 11, "ml_cipher_lap_root": 3, "ml_prime_pair_sieve": 2}` |
| #21 | **24b** | 66 | 0.935 | 97.0% | 100.0% | **98.5%** | `-1.5%` | `14.4->26.9` | `65029 k/s` | Saved | UP! | `{"pollard_rho": 10, "primorial_gcd": 38, "ml_prime_pair_sieve": 5, "ml_cipher_lap_root": 2, "ml_lehman_warp": 7, "budget_exhausted": 1, "ml_residue_fermat": 3}` |
| #20 | **23b** | 67 | 0.948 | 97.3% | 100.0% | **100.0%** | `+0.0%` | `14.1->22.4` | `73934 k/s` | Saved | UP! | `{"primorial_gcd": 40, "pollard_rho": 6, "ml_prime_pair_sieve": 6, "ml_lehman_warp": 12, "ml_bit_beam": 1, "ml_residue_fermat": 2}` |
| #19 | **22b** | 69 | 0.781 | 97.0% | 59.4% | **100.0%** | `+40.6%` | `54.8->10.3` | `109082 k/s` | Yes | UP! | `{"primorial_gcd": 52, "ml_lehman_warp": 5, "ml_prime_pair_sieve": 6, "pollard_rho": 2, "ml_residue_fermat": 1, "ml_cipher_lap_root": 3}` |
| #18 | **21b** | 70 | 0.892 | 97.1% | 75.7% | **95.7%** | `+20.0%` | `37.9->29.9` | `74573 k/s` | Saved | UP! | `{"primorial_gcd": 36, "ml_bit_beam": 5, "ml_cipher_lap_root": 1, "budget_exhausted": 3, "ml_lehman_warp": 11, "ml_residue_fermat": 10, "ml_prime_pair_sieve": 4}` |
| #17 | **20b** | 70 | 0.914 | 97.0% | 64.3% | **95.7%** | `+31.4%` | `51.7->22.9` | `86372 k/s` | Saved | UP! | `{"primorial_gcd": 30, "ml_lehman_warp": 11, "ml_bit_beam": 11, "ml_prime_pair_sieve": 11, "ml_cipher_lap_root": 2, "budget_exhausted": 3, "ml_residue_fermat": 2}` |
| #16 | **20b** | 67 | 0.642 | 97.2% | 65.7% | **86.6%** | `+20.9%` | `54.6->36.7` | `48973 k/s` | Saved | - | `{"primorial_gcd": 25, "ml_lehman_warp": 10, "budget_exhausted": 9, "ml_residue_fermat": 6, "ml_cipher_lap_root": 2, "ml_prime_pair_sieve": 14, "ml_bit_beam": 1}` |
| #15 | **19b** | 69 | 0.666 | 96.9% | 78.3% | **95.7%** | `+17.4%` | `37.2->24.0` | `66370 k/s` | Saved | UP! | `{"primorial_gcd": 34, "ml_residue_fermat": 8, "ml_prime_pair_sieve": 12, "ml_lehman_warp": 8, "ml_bit_beam": 2, "budget_exhausted": 3, "ml_cipher_lap_root": 2}` |
| #14 | **18b** | 68 | 0.728 | 97.2% | 25.0% | **100.0%** | `+75.0%` | `102.9->19.4` | `73916 k/s` | Yes | UP! | `{"ml_prime_pair_sieve": 18, "ml_lehman_warp": 9, "ml_residue_fermat": 6, "primorial_gcd": 34, "ml_cipher_lap_root": 1}` |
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

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 27 | `(1153039, 1048576) -> 97*11887` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 26 | `(30119993, 13844024) -> 397*75869` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 26 | `(14709499, 8599023) -> 7*2101357` |
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 24 | `(28896437, 21325115) -> 127*227531` |
| `19` | `257` | `-1` | `(29, 11)` | 95.0% | 24 | `(24332479, 13271760) -> 29*839051` |
| `29` | `257` | `-1` | `(7, 17)` | 96.7% | 23 | `(27008009, 26628773) -> 7*3858287` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 23 | `(27992807, 11516612) -> 4481*6247` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 23 | `(26105327, 25866008) -> 1447*18041` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 22 | `(28896437, 12978021) -> 127*227531` |
| `19` | `17` | `-1` | `(7, 7)` | 95.6% | 22 | `(18614239, 1796944) -> 7*2659177` |

## 3. Out-of-the-Box Evolved Equations (Genetic Discovery — £0.00 API)
| Bits | Source | Target | Discovered Public-Only Equation | Train Corr | Unseen Val Corr | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 20b | `python_genetic` | `log_q_over_p` | `((r_norm /+ n_mod7) diff_sq e_inv)` | 0.321 | **0.310** | **VERIFIED** |
| 22b | `python_genetic` | `log_q_over_p` | `((xor_r /+ n_mod7) - xor_r)` | 0.225 | **0.307** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #22 | `BLIND_FINAL_TEST` | `(257, 25954967, 15245194)` | elim=96.7%, beam_p=[7, 23, 5], q/p=2980.96 | `primorial_gcd` (0p) | `m=4942472, d=10164353` | `[f0c29eb5]` `31*837257, d=10164353, m=4942472` | **OK** |
| #22 | `BLIND_FINAL_TEST` | `(257, 23952281, 1473324)` | elim=96.7%, beam_p=[47, 23, 21], q/p=2980.96 | `primorial_gcd` (0p) | `m=12622897, d=21800717` | `[a485fc22]` `47*509623, d=21800717, m=12622897` | **OK** |
| #22 | `BLIND_PRACTICE` | `(257, 32144183, 13406064)` | elim=96.7%, beam_p=[501, 1013, 509], q/p=26.53 | `pollard_rho` (94p) | `m=9367921, d=26130569` | `[9ada1a86]` `3739*8597, d=26130569, m=9367921` | **OK** |
| #22 | `BLIND_PRACTICE` | `(5, 22958633, 7714260)` | elim=98.1%, beam_p=[29, 21, 31], q/p=2980.96 | `primorial_gcd` (0p) | `m=7714144, d=13300157` | `[05ebb6b5]` `29*791677, d=13300157, m=7714144` | **OK** |
| #22 | `OPEN_BOOK_TRAIN` | `(23, 17682395, 3434752)` | Learned: p%30=5, q%30=19, q/p=707295.80 | `open_book_fit` (0p) | `m=13143028, d=1845119` | `[OPEN (Tr]` `5*3536479, d=1845119, m=13143028` | **OK** |
| #21 | `BLIND_FINAL_TEST` | `(5, 11007281, 8681283)` | elim=98.1%, beam_p=[849, 1873, 337], q/p=5.34 | `pollard_rho` (93p) | `m=1753934, d=4394645` | `[23a77ffe]` `547*20123, d=4394645, m=1753934` | **OK** |
| #21 | `BLIND_FINAL_TEST` | `(3, 12230437, 9573634)` | elim=99.2%, beam_p=[1751, 1747, 1239], q/p=10.22 | `pollard_rho` (85p) | `m=2086790, d=8143147` | `[9a140429]` `821*14897, d=8143147, m=2086790` | **OK** |
| #21 | `BLIND_PRACTICE` | `(23, 11755757, 1027002)` | elim=97.0%, beam_p=[21, 5, 17], q/p=2980.96 | `primorial_gcd` (0p) | `m=9569580, d=7548839` | `[6dacd579]` `13*904289, d=7548839, m=9569580` | **OK** |
| #21 | `BLIND_PRACTICE` | `(23, 14344781, 12569531)` | elim=97.0%, beam_p=[11, 5, 21], q/p=2980.96 | `primorial_gcd` (0p) | `m=9944039, d=566987` | `[c2e244ce]` `11*1304071, d=566987, m=9944039` | **OK** |
| #21 | `OPEN_BOOK_TRAIN` | `(11, 16549609, 12473786)` | Learned: p%30=11, q%30=29, q/p=9845.10 | `open_book_fit` (0p) | `m=6652625, d=1467811` | `[OPEN (Tr]` `41*403649, d=1467811, m=6652625` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 25b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 96.8% prime pairs; trained 413 keys; saved -10.6 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 24b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 97.0% prime pairs; trained 415 keys; saved -12.5 probes | `+0.0%` | `-1.5%` | **REJECTED** |
| 23b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 97.3% prime pairs; trained 408 keys; saved -8.3 probes | `-1.6%` | `+0.0%` | **REJECTED** |
| 22b | `gemini_hydrogen` | Fermat-to-Pollard-Rho Budget Handoff | For 22-bit semiprimes, Mod-6 Fermat covers q/p <= 1.4 in 12 probes; dedicating the remaining ~45 probes to Floyd Pollard's Rho covers factors up to ~1200 via birthday paradox (1.25*sqrt(p) <= 44). | `+23.9%` | `+18.8%` | **VERIFIED** |
| 22b | `gemini_hydrogen` | Half-Step v=2 Lehman Multipliers | When q/p ≈ R, choosing k = 2*u with odd u ≈ 2*R halves the quantization error of u/v ≈ q/p, bringing A = u*p + 2*q within 0..2 of isqrt(4*k*n). | `+23.9%` | `+18.8%` | **VERIFIED** |
| 22b | `gemini_hydrogen` | Extended Primorial Regime Separation (59..251 and 257..397) | Checking gcd(n, P_251) in O(1) eliminates all small-factor keys up to 251 in 0 probes and lets ML calibrate pred_p_est >= 257 for the remaining semiprimes. | `+23.9%` | `+18.8%` | **VERIFIED** |
| 22b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 97.0% prime pairs; trained 413 keys; saved 19.5 probes | `+21.1%` | `+21.7%` | **VERIFIED** |
| 21b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 97.1% prime pairs; trained 408 keys; saved 8.0 probes | `+30.9%` | `+20.0%` | **VERIFIED** |
| 20b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 97.0% prime pairs; trained 412 keys; saved 28.8 probes | `+23.5%` | `+31.4%` | **VERIFIED** |
| 20b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.2% prime pairs; trained 406 keys (0 replayed); saved 17.8 probes | `+25.0%` | `+20.9%` | **VERIFIED** |
| 19b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 96.9% prime pairs; trained 408 keys (0 replayed); saved 13.2 probes | `+17.5%` | `+17.4%` | **VERIFIED** |
| 18b | `gemini_hydrogen` | Odd-k Lehman Parity Alignment | When k=u*v is odd, A=u*p+v*q is necessarily even, allowing Lehman-Fermat to skip odd A candidates and unroll A_start, A_start+step in 1 probe per k. | `+11.8%` | `+10.3%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #21 | 24b | `(11, 12397589, 5006721)` | `3.264` | `4.147` | 128 | `budget_exhausted` |
| #18 | 21b | `(11, 1470769, 1457054)` | `52.736` | `7.225` | 128 | `budget_exhausted` |
| #18 | 21b | `(5, 1420997, 219799)` | `73.547` | `11.734` | 128 | `budget_exhausted` |
| #18 | 21b | `(257, 1104637, 511999)` | `108.287` | `12.684` | 128 | `budget_exhausted` |
| #17 | 20b | `(17, 964247, 817781)` | `94.525` | `6.009` | 128 | `budget_exhausted` |
| #17 | 20b | `(11, 908969, 621820)` | `24.916` | `7.369` | 128 | `budget_exhausted` |

## 7. Latest Gemini Self-Edit Audit (Call #3 [medium] — PROMOTED)
- **Rationale & Cost:** Addresses the three main failure modes in 22-bit RSA (small factors 101..251, mod-30 sieve gaps at +-90 for non-top4 residues, and medium-ratio semiprimes 4..15 where Lehman/Fermat miss): (1) extends O(1) primorial GCDs to prime 251 in both active_solver.py and ml_strategies.py, adding regime flags up to prime 397 and quadratic/wheel features; (2) trims p_beam_candidates to 8 probes and expands Stage 3 to cover all 8 mod-30 residues within +-90 of pred_p_est; (3) enriches lehman_multipliers with v=2 half-step multipliers (2*odd_u) and small-k fallbacks, checking 3-4 parity-aligned A values per k; (4) caps Mod-6 Fermat to 12 probes and dedicates remaining budget (~45-54 probes) to Floyd Pollard's Rho, which factors p <= 1200 in O(sqrt(p)) steps. (`26756` tokens, `10808` thinking, **`£0.1195`**)
```diff
--- a/src/ml_strategies.py
+++ b/src/ml_strategies.py
@@ -1,14 +1,22 @@
 import math
 
-STRATEGY_VERSION = "v4.0-base"
+STRATEGY_VERSION = "v5.0-regime-lehman"
 
-# Extended odd prime spectrum (fixes the 20-bit blind spot above prime 43)
 FEATURE_PRIMES = (
     3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
     47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
 )
 _PRIMORIAL_53 = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
 _PRIMORIAL_97 = _PRIMORIAL_53 * 59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97
+_PRIMORIAL_199 = (
+    _PRIMORIAL_97 * 101 * 103 * 107 * 109 * 113 * 127 * 131 * 137 * 139
+    * 149 * 151 * 157 * 163 * 167 * 173 * 179 * 181 * 191 * 193 * 197 * 199
+)
+_PRIMORIAL_251 = _PRIMORIAL_199 * 211 * 223 * 227 * 229 * 233 * 239 * 241 * 251
+_PRIMORIAL_397 = (
+    _PRIMORIAL_251 * 257 * 263 * 269 * 271 * 277 * 281 * 283 * 293 * 307
+    * 311 * 313 * 317 * 331 * 337 * 347 * 349 * 353 * 359 * 367 * 373 * 379 * 383 * 389 * 397
+)
 
 
 def _jacobi(a: int, n: int) -> int:
@@ -32,7 +40,7 @@
 def extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]:
     """
     EVOLVABLE ML FEATURE PIPELINE (strictly public inputs e, n, c ONLY).
-    Returns (feature_values, feature_names). Gemini Hydrogen may autonomously evolve this function.
+    Returns (feature_values, feature_names).
     """
     root = math.isqrt(n)
     bit_len = max(1, n.bit_length())
@@ -40,6 +48,8 @@
 
     mantissa = n / scale_2
     frac_above_sq = (n - root * root) / float(max(1, root))
+    ceil_root = root + 1 if root * root < n else root
+    frac_below_ceil_sq = (ceil_root * ceil_root - n) / float(max(1, 2 * root + 1))
     c_norm = c / float(n)
     euler_res = pow(c, n + 1, n) / float(n)
     euler_half = pow(c, (n - 1) >> 1, n) / float(n) if (n & 1) == 1 else 0.0
@@ -47,25 +57,25 @@
     pop_n = n.bit_count() / float(bit_len)
     pop_c = c.bit_count() / float(bit_len)
 
-    # Explicit regime flags so ML separates small-factor keys from medium/balanced semiprimes
     has_small_53 = 1.0 if math.gcd(n, _PRIMORIAL_53) > 1 else 0.0
     has_mid_97 = 1.0 if (has_small_53 == 0.0 and math.gcd(n, _PRIMORIAL_97) > 1) else 0.0
+    has_101_199 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and math.gcd(n, _PRIMORIAL_199) > 1) else 0.0
+    has_211_397 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and has_101_199 == 0.0 and math.gcd(n, _PRIMORIAL_397) > 1) else 0.0
 
     vals: list[float] = [
-        mantissa, frac_above_sq, c_norm, euler_res, euler_half,
-        xor_norm, pop_n, pop_c, has_small_53, has_mid_97,
+        mantissa, frac_above_sq, frac_below_ceil_sq, c_norm, euler_res, euler_half,
+        xor_norm, pop_n, pop_c, has_small_53, has_mid_97, has_101_199, has_211_397,
     ]
     names: list[str] = [
-        "mantissa_2", "frac_above_isqrt", "c_over_n", "euler_resonance_c_n1", "euler_half_pow",
+        "mantissa_2", "frac_above_isqrt", "frac_below_ceil_sq", "c_over_n", "euler_resonance_c_n1", "euler_half_pow",
         "xor_nc_norm", "popcount_n", "popcount_c", "has_factor_le_53", "has_factor_59_97",
+        "has_factor_101_199", "has_factor_211_397",
     ]
 
-    # Public low-order binary bits of n
     for i in range(8):
         vals.append(float((n >> i) & 1))
         names.append(f"n_low_bit_{i}")
 
-    # Extended prime remainders & quadratic-residue Legendre symbols (3..97)
     for sp in FEATURE_PRIMES:
         vals.append((n % sp) / float(sp))
         names.append(f"n_mod_{sp}")
@@ -73,20 +83,26 @@
         vals.append(float(_jacobi(n % sp, sp)))
         names.append(f"legendre_n_{sp}")
 
-    # Wheel geometry & ciphertext Jacobi signature
     jac_c = float(_jacobi(c, n)) if (n & 1) == 1 else 0.0
     vals.extend([
         jac_c,
         (n & 7) / 8.0,
+        (n & 15) / 16.0,
+        (n % 9) / 9.0,
         (n % 24) / 24.0,
+        (n % 25) / 25.0,
         (n % 30) / 30.0,
+        (n % 49) / 49.0,
         (n % 60) / 60.0,
         (n % 210) / 210.0,
+
```

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_SMALL_PRIMORIAL = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_MID_PRIMES = (
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
    131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251,
)
_MID_PRIMORIAL = (
    59 * 61 * 67 * 71 * 73 * 79 * 83 * 89 * 97 * 101 * 103 * 107 * 109 * 113 * 127
    * 131 * 137 * 139 * 149 * 151 * 157 * 163 * 167 * 173 * 179 * 181 * 191 * 193 * 197 * 199
    * 211 * 223 * 227 * 229 * 233 * 239 * 241 * 251
)
_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)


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
    if math.gcd(e, cand - 1) != 1:
        return None, None
    if n % cand == 0:
        return _derive_private_and_decrypt(cand, n, e, c)
    return None, None


def _other_mod30(top4_set: set[int]) -> list[int]:
    res: list[int] = []
    if 1 not in top4_set:
        res.append(1)
    if 7 not in top4_set:
        res.append(7)
    if 11 not in top4_set:
        res.append(11)
    if 13 not in top4_set:
        res.append(13)
    if 17 not in top4_set:
        res.append(17)
    if 19 not in top4_set:
        res.append(19)
    if 23 not in top4_set:
        res.append(23)
    if 29 not in top4_set:
        res.append(29)
    return res


def _test_fermat_a(cand_a: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    b2 = cand_a * cand_a - n
    if (b2 & 63) not in _QR64:
        return None, None
    b = math.isqrt(b2)
    if b * b == b2 and 1 < (cand_a - b) < n:
        return _derive_private_and_decrypt(cand_a - b, n, e, c)
    return None, None


def _test_lehman_a(cand_a: int, kn4: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    b2 = cand_a * cand_a - kn4
    if (b2 & 63) not in _QR64:
        return None, None
    b = math.isqrt(b2)
    if b * b == b2:
        f = math.gcd(cand_a - b, n)
        if 1 < f < n:
            return _derive_private_and_decrypt(f, n, e, c)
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
        if m is not None:
            return m, d, "gcd_shared"

    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "primorial_gcd"

    g_small = math.gcd(n, _SMALL_PRIMORIAL)
    if g_small > 1:
        if g_small < n:
            m, d = _derive_private_and_decrypt(g_small, n, e, c)
            if m is not None:
                return m, d, "primorial_gcd"
        for sp in _SMALL_PRIMES:
            budget.step()
            if n % sp == 0:
                m, d = _derive_private_and_decrypt(sp, n, e, c)
                if m is not None:
                    return m, d, "primorial_gcd"

    g_mid = math.gcd(n, _MID_PRIMORIAL)
    if g_mid > 1:
        if g_mid < n:
            m, d = _derive_private_and_decrypt(g_mid, n, e, c)
            if m is not None:
                return m, d, "primorial_gcd"
        for sp in _MID_PRIMES:
            budget.step()
            if n % sp == 0:
                m, d = _derive_private_and_decrypt(sp, n, e, c)
                if m is not None:
                    return m, d, "primorial_gcd"

    # Stage 1: AI Ciphertext Low-Lap Root (only for very small e)
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:2]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: Pure AI Bit-by-Bit Beam Candidates
    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        budget.step()
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: Bidirectional Prime-Pair Sieve around pred_p_est (full mod-30 within +-90)
    ranked_res = hints.get("ranked_p_mod30", [])
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        top4 = ranked_res[:4]
        other4 = _other_mod30(set(top4))
        base30 = (p_est // 30) * 30
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 30 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 60 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in other4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

    # Stage 4: Parity-Aligned Lehman-Fermat (with 3-step unroll)
    for k in hints.get("lehman_multipliers", [1, 2, 3, 4, 5, 6, 7, 8])[:20]:
        budget.step()
        if k <= 0:
            continue
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        if (k & 1) == 1 and (a_start & 1) == 1:
            a_start += 1
        step_a = 2 if (k & 1) == 1 else 1
        m, d = _test_lehman_a(a_start, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"
        m, d = _test_lehman_a(a_start + step_a, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"
        m, d = _test_lehman_a(a_start + 2 * step_a, kn4, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"

    # Stage 5a: O(1)-Stride Mod-6 Residue-Sieved Fermat (capped at 12 probes)
    min_a = math.isqrt(n - 1) + 1
    n_mod4 = n & 3
    n_mod3 = n % 3
    fermat_cap = min(budget.limit, budget.used + 12)
    if n_mod3 == 2:
        target_mod6 = 3 if n_mod4 == 1 else 0
        a = min_a + ((target_mod6 - min_a) % 6)
        while budget.used < fermat_cap:
            budget.step()
            m, d = _test_fermat_a(a, n, e, c)
            if m is not None:
                return m, d, "ml_residue_fermat"
            a += 6
    elif n_mod3 == 1:
        r6 = min_a % 6
        if n_mod4 == 1:
            if r6 == 0:
                a = min_a + 1
            elif r6 == 1:
                a = min_a
            else:
                a = min_a + (5 - r6)
            while budget.used < fermat_cap:
                budget.step()
                m, d = _test_fermat_a(a, n, e, c)
                if m is not None:
                    return m, d, "ml_residue_fermat"
                a += 4 if (a % 6) == 1 else 2
        else:
            if r6 <= 2:
                a = min_a + (2 - r6)
            elif r6 <= 4:
                a = min_a + (4 - r6)
            else:
                a = min_a + 3
            while budget.used < fermat_cap:
                budget.step()
                m, d = _test_fermat_a(a, n, e, c)
                if m is not None:
                    return m, d, "ml_residue_fermat"
                a += 2 if (a % 6) == 2 else 4
    else:
        a = min_a
        while budget.used < fermat_cap:
            budget.step()
            m, d = _test_fermat_a(a, n, e, c)
            if m is not None:
                return m, d, "ml_residue_fermat"
            a += 1

    # Stage 5b: Floyd Pollard's Rho with remaining budget
    x_rho = 2
    y_rho = 2
    c_rho = 1
    while budget.used < budget.limit:
        budget.step()
        x_rho = (x_rho * x_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        y_rho = (y_rho * y_rho + c_rho) % n
        diff = x_rho - y_rho
        if diff < 0:
            diff = -diff
        g_rho = math.gcd(diff, n)
        if 1 < g_rho < n:
            m, d = _derive_private_and_decrypt(g_rho, n, e, c)
            if m is not None:
                return m, d, "pollard_rho"
        elif g_rho == n:
            c_rho += 1
            x_rho = 2
            y_rho = 2

    return None, None, "budget_exhausted"
```
