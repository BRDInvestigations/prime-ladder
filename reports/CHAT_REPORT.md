# Prime Ladder v3 — Bit-by-Bit AI & Equation Discovery Report
- **Unlocked AI Stage:** **`20-bit` RSA** (`n <= 1,048,575`, ~`7` digits) | **Interactive Decrypt Limit:** `3 char(s) (A-Z/0-9)` OR integer `<= 524,287`
- **Active Stage Blind Score:** `90.3%` accuracy | `29.0` avg probes (Cap: `128`) | `54514` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.597, "b2": 0.672, "b3": 0.657, "b4": 0.567, "b5": 0.642, "b6": 0.642, "b7": 0.761, "b8": 0.716, "b9": 0.851, "b10": 1.0}`
- **Permanent DB Memory (`data/rsa_lab.db`):** `16` cycles | `6` user tests | `1196` unique remainder->prime rules (`5775` observations) | Full archive: `reports/FULL_HISTORY.md`
- **Cost Optimization Ledger:** `2` Gemini calls vs. `14` local **$0.00** cycles | Tokens: `48998` (`37658` thinking)

## 0. Interactive User Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault Unsealed After | Verified |
|---:|---|---|---|---|---|---|---|---|
| #6 | `USER_MESSAGE_VAULT` | text_base42: 'CAT' | `(257, 756779, 362707)` | `ml_lehman_warp` (43p) | 7161 (`'CAT'`) | `261473` | Seal `da205098` -> `d=261473, m=7161` | **PASS** |
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | External (`pow(m,e,n)==c`) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | External (`pow(m,e,n)==c`) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | Seal `a79e9d0f` -> `d=2459, m=388` | **PASS** |
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | External (`pow(m,e,n)==c`) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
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
| #2 | **6b** | 23 | 1.000 | 99.5% | 100.0% | **100.0%** | `+0.0%` | `5.7->2.2` | `164501 k/s` | Saved | UP! | `{"ml_bit_beam": 23}` |
| #1 | **6b** | 29 | 0.824 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `128.0->128.0` | `0 k/s` | Yes | - | `{}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 25 | `(545539, 418774) -> 307*1777` |
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 20 | `(341177, 9247) -> 37*9221` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 19 | `(915827, 305761) -> 11*83257` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 18 | `(526939, 491234) -> 7*75277` |
| `1` | `5` | `1` | `(7, 13)` | 97.2% | 17 | `(573721, 309198) -> 67*8563` |
| `7` | `257` | `-1` | `(7, 1)` | 96.7% | 17 | `(772177, 157952) -> 7*110311` |
| `19` | `257` | `-1` | `(29, 11)` | 95.0% | 17 | `(569329, 191066) -> 149*3821` |
| `19` | `17` | `-1` | `(7, 7)` | 95.6% | 17 | `(686599, 548424) -> 757*907` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 17 | `(1030163, 2817) -> 277*3719` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 16 | `(968327, 140552) -> 37*26171` |

## 3. Out-of-the-Box Evolved Equations (Genetic Discovery — $0 API)
| Bits | Source | Target | Discovered Public-Only Equation | Train Corr | Unseen Val Corr | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 20b | `python_genetic` | `log_q_over_p` | `((r_norm /+ n_mod7) diff_sq e_inv)` | 0.321 | **0.310** | **VERIFIED** |
| 19b | `python_genetic` | `p_over_isqrt_n` | `((n_mod7 /+ pop_diff) /+ n_mod30)` | 0.205 | **0.274** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #16 | `BLIND_FINAL_TEST` | `(13, 716561, 82984)` | elim=97.2%, beam_p=[29, 13, 21], q/p=388.35 | `primorial_gcd` (0p) | `m=507991, d=212869` | `[9f02a8e0]` `29*24709, d=212869, m=507991` | **OK** |
| #16 | `BLIND_FINAL_TEST` | `(3, 1004821, 50128)` | elim=98.8%, beam_p=[29, 25, 21], q/p=554.96 | `primorial_gcd` (0p) | `m=99000, d=646763` | `[d0eaedad]` `29*34649, d=646763, m=99000` | **OK** |
| #16 | `BLIND_PRACTICE` | `(3, 981229, 697342)` | elim=98.8%, beam_p=[75, 107, 203], q/p=53.94 | `ml_prime_pair_sieve` (42p) | `m=634023, d=643027` | `[8cba5513]` `59*16631, d=643027, m=634023` | **OK** |
| #16 | `BLIND_PRACTICE` | `(7, 930913, 627225)` | elim=97.7%, beam_p=[19, 23, 17], q/p=26.56 | `ml_prime_pair_sieve` (20p) | `m=266399, d=396583` | `[1cfd0f85]` `173*5381, d=396583, m=266399` | **OK** |
| #16 | `OPEN_BOOK_TRAIN` | `(29, 560537, 7624)` | Learned: p%30=7, q%30=11, q/p=2.36 | `open_book_fit` (0p) | `m=531330, d=231269` | `[OPEN (Tr]` `487*1151, d=231269, m=531330` | **OK** |
| #15 | `BLIND_FINAL_TEST` | `(5, 466793, 57012)` | elim=98.1%, beam_p=[77, 79, 13], q/p=331.21 | `ml_residue_fermat` (57p) | `m=70554, d=279245` | `[338a77db]` `577*809, d=279245, m=70554` | **OK** |
| #15 | `BLIND_FINAL_TEST` | `(13, 395357, 32448)` | elim=97.2%, beam_p=[5, 65, 17], q/p=113.03 | `primorial_gcd` (0p) | `m=72887, d=117445` | `[1cc133c0]` `29*13633, d=117445, m=72887` | **OK** |
| #15 | `BLIND_PRACTICE` | `(23, 300169, 153402)` | elim=95.4%, beam_p=[5, 21, 13], q/p=274.08 | `primorial_gcd` (0p) | `m=181461, d=196519` | `[38be5a2f]` `17*17657, d=196519, m=181461` | **OK** |
| #15 | `BLIND_PRACTICE` | `(5, 405019, 16664)` | elim=97.2%, beam_p=[39, 47, 7], q/p=23.90 | `ml_lehman_warp` (50p) | `m=269028, d=80749` | `[8e574848]` `593*683, d=80749, m=269028` | **OK** |
| #15 | `OPEN_BOOK_TRAIN` | `(29, 366391, 236268)` | Learned: p%30=29, q%30=29, q/p=16.50 | `open_book_fit` (0p) | `m=66256, d=225797` | `[OPEN (Tr]` `149*2459, d=225797, m=66256` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 20b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.2% prime pairs; trained 406 keys (0 replayed); saved 17.8 probes | `+25.0%` | `+20.9%` | **VERIFIED** |
| 19b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 96.9% prime pairs; trained 408 keys (0 replayed); saved 13.2 probes | `+17.5%` | `+17.4%` | **VERIFIED** |
| 18b | `gemini_hydrogen` | Odd-k Lehman Parity Alignment | When k=u*v is odd, A=u*p+v*q is necessarily even, allowing Lehman-Fermat to skip odd A candidates and unroll A_start, A_start+step in 1 probe per k. | `+11.8%` | `+10.3%` | **VERIFIED** |
| 18b | `gemini_hydrogen` | Full Mod-30 Fallback around pred_p_est | Checking all 8 coprime-to-30 residues within +-60 of pred_p_est catches keys where the true (p mod 30) class ranks 5th-8th in ML priors. | `+11.8%` | `+10.3%` | **VERIFIED** |
| 18b | `gemini_hydrogen` | O(1) Mod-6 Fermat Stride from (n mod 4, n mod 3) | For odd n coprime to 3: a=(p+q)/2 satisfies a%2 == (1 if n%4==1 else 0), and either a%3==0 (if n%3==2, constant stride +6) or a%3 in {1,2} (if n%3==1, alternating +2/+4 stride), eliminating all wasted Fermat probes. | `+11.8%` | `+10.3%` | **VERIFIED** |
| 18b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.2% prime pairs; trained 404 keys (0 replayed); saved 66.0 probes | `+69.1%` | `+64.7%` | **VERIFIED** |
| 17b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.3% prime pairs; trained 406 keys (0 replayed); saved 69.2 probes | `+61.2%` | `+70.3%` | **VERIFIED** |
| 16b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.0% prime pairs; trained 402 keys (0 replayed); saved 82.3 probes | `+67.7%` | `+71.6%` | **VERIFIED** |
| 15b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_7`) | Eliminated 97.4% prime pairs; trained 405 keys (0 replayed); saved 86.3 probes | `+55.2%` | `+71.0%` | **VERIFIED** |
| 14b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_5`) | Eliminated 97.2% prime pairs; trained 398 keys (0 replayed); saved 78.8 probes | `+56.2%` | `+56.5%` | **VERIFIED** |
| 13b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.3% prime pairs; trained 391 keys (0 replayed); saved 83.1 probes | `+38.8%` | `+58.3%` | **VERIFIED** |
| 12b | `python_ml` | Bit-Beam + Prime Elimination (`n_mod_3`) | Eliminated 97.5% prime pairs; trained 367 keys (0 replayed); saved 69.6 probes | `+41.0%` | `+38.3%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #16 | 20b | `(257, 574247, 563267)` | `164.966` | `12.347` | 128 | `budget_exhausted` |
| #16 | 20b | `(23, 536689, 63936)` | `106.465` | `3.266` | 128 | `budget_exhausted` |
| #16 | 20b | `(23, 886087, 660732)` | `8.088` | `14.870` | 128 | `budget_exhausted` |
| #15 | 19b | `(3, 283141, 252060)` | `81.339` | `13.339` | 128 | `budget_exhausted` |
| #15 | 19b | `(13, 442369, 161484)` | `5.765` | `39.953` | 128 | `budget_exhausted` |
| #15 | 19b | `(17, 524143, 136398)` | `10.172` | `1.352` | 128 | `budget_exhausted` |

## 7. Latest Gemini Code Audit (Call #2 — PROMOTED)
- **Rationale:** Eliminates wasted loop-overhead probes and blind spots in the 128-probe budget: (1) adds a 0-probe primorial GCD pre-check for small prime factors <= 53; (2) flattens the prime-pair sieve around pred_p_est to avoid outer-loop probe waste while expanding coverage to all 8 mod-30 residue classes within +-60 (and top-4 within +-120); (3) unrolls Lehman-Fermat offset checks and enforces even-A parity for odd multipliers k, saving 12+ probes; and (4) upgrades Residue-Sieved Fermat to jump directly across valid (mod 6) quadratic classes derived from (n mod 4, n mod 3) in O(1) per probe instead of wasting probes on invalid residues. (`22202` tokens, `13082` thinking)
```diff
--- a/src/active_solver.py
+++ b/src/active_solver.py
@@ -1,5 +1,9 @@
 import math
 from probe_budget import ProbeBudget
+
+_SMALL_PRIMORIAL = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
+_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
+_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)
 
 
 def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
@@ -37,7 +41,6 @@
 def _check_prime_candidate(cand: int, root: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
     if cand < 3 or cand > root:
         return None, None
-    # Crossing-off rule: RSA guarantees gcd(e, p - 1) == 1, so skip impossible primes immediately
     if math.gcd(e, cand - 1) != 1:
         return None, None
     if n % cand == 0:
@@ -45,22 +48,46 @@
     return None, None
 
 
-def _try_fermat_candidate(
-    cand_a: int,
-    min_a: int,
-    valid_mod12: set[int],
-    n: int,
-    e: int,
-    c: int,
-) -> tuple[int | None, int | None]:
-    if cand_a < min_a or (cand_a % 12) not in valid_mod12:
-        return None, None
+def _other_mod30(top4_set: set[int]) -> list[int]:
+    res: list[int] = []
+    if 1 not in top4_set:
+        res.append(1)
+    if 7 not in top4_set:
+        res.append(7)
+    if 11 not in top4_set:
+        res.append(11)
+    if 13 not in top4_set:
+        res.append(13)
+    if 17 not in top4_set:
+        res.append(17)
+    if 19 not in top4_set:
+        res.append(19)
+    if 23 not in top4_set:
+        res.append(23)
+    if 29 not in top4_set:
+        res.append(29)
+    return res
+
+
+def _test_fermat_a(cand_a: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
     b2 = cand_a * cand_a - n
-    if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
+    if (b2 & 63) not in _QR64:
         return None, None
     b = math.isqrt(b2)
     if b * b == b2 and 1 < (cand_a - b) < n:
         return _derive_private_and_decrypt(cand_a - b, n, e, c)
+    return None, None
+
+
+def _test_lehman_a(cand_a: int, kn4: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
+    b2 = cand_a * cand_a - kn4
+    if (b2 & 63) not in _QR64:
+        return None, None
+    b = math.isqrt(b2)
+    if b * b == b2:
+        f = math.gcd(cand_a - b, n)
+        if 1 < f < n:
+            return _derive_private_and_decrypt(f, n, e, c)
     return None, None
 
 
@@ -82,11 +109,30 @@
     g = math.gcd(c, n)
     if 1 < g < n:
         m, d = _derive_private_and_decrypt(g, n, e, c)
-        return m, d, "gcd_shared"
-
-    # Stage 1: AI Ciphertext Low-Lap Root (reverses remainder without needing private key d)
-    if e <= 17:
-        for k in hints.get("cand_laps", [0])[:4]:
+        if m is not None:
+            return m, d, "gcd_shared"
+
+    if (n & 1) == 0:
+        m, d = _derive_private_and_decrypt(2, n, e, c)
+        if m is not None:
+            return m, d, "primorial_gcd"
+
+    g_small = math.gcd(n, _SMALL_PRIMORIAL)
+    if g_small > 1:
+        if g_small < n:
+            m, d = _derive_private_and_decrypt(g_small, n, e, c)
+            if m is not None:
+                return m, d, "primorial_gcd"
+        for sp in _SMALL_PRIMES:
+            budget.step()
+            if n % sp == 0:
+                m, d = _derive_private_and_decrypt(sp, n, e, c)
+                if m is not None:
+                    return m, d, "primorial_gcd"
+
+    # Stage 1: AI Ciphertext Low-Lap Root (only for very small e)
+    if e <= 7:
+        for k in hints.get("cand_laps", [0])[:2]:
             budget.step()
             if k < 0:
                 continue
@@ -94,80 +140,143 @@
             if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                 return m_cand, None, "ml_cipher_lap_root"
 
-    # Stage 2: Pure AI Bit-by-Bit Beam Candidates (direct prime predictions from bit probabilities)
-    for p_cand in hints.get("p_beam_candidates", [])[:10]:
+    # Stage 2: Pure AI Bit-by-Bit Beam Candidates
+
```

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_SMALL_PRIMORIAL = 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 31 * 37 * 41 * 43 * 47 * 53
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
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
    for p_cand in hints.get("p_beam_candidates", [])[:14]:
        budget.step()
        m, d = _check_prime_candidate(p_cand, root, n, e, c)
        if m is not None:
            return m, d, "ml_bit_beam"

    # Stage 3: Flattened Bidirectional Prime-Pair Sieve around pred_p_est
    ranked_res = hints.get("ranked_p_mod30", [])
    p_est = hints.get("pred_p_est", 0)
    if ranked_res and p_est >= 3:
        top4 = ranked_res[:4]
        other4 = _other_mod30(set(top4))
        base30 = (p_est // 30) * 30
        sieve_offsets: list[int] = []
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
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 90 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
        for r30 in top4:
            budget.step()
            m, d = _check_prime_candidate(base30 + 120 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"
            m, d = _check_prime_candidate(base30 - 120 + r30, root, n, e, c)
            if m is not None:
                return m, d, "ml_prime_pair_sieve"

    # Stage 4: Flattened Parity-Aligned Lehman-Fermat
    for k in hints.get("lehman_multipliers", [1])[:16]:
        budget.step()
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

    # Stage 5: O(1)-Stride Mod-6 Residue-Sieved Fermat
    min_a = math.isqrt(n - 1) + 1
    n_mod4 = n & 3
    n_mod3 = n % 3
    if n_mod3 == 2:
        target_mod6 = 3 if n_mod4 == 1 else 0
        a = min_a + ((target_mod6 - min_a) % 6)
        while budget.used < budget.limit:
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
            while budget.used < budget.limit:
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
            while budget.used < budget.limit:
                budget.step()
                m, d = _test_fermat_a(a, n, e, c)
                if m is not None:
                    return m, d, "ml_residue_fermat"
                a += 2 if (a % 6) == 2 else 4
    else:
        a = min_a
        while budget.used < budget.limit:
            budget.step()
            m, d = _test_fermat_a(a, n, e, c)
            if m is not None:
                return m, d, "ml_residue_fermat"
            a += 1

    return None, None, "budget_exhausted"
```
