# Prime Ladder v6 (Path B) — Fair Algebraic, SQUFOF & Lucas AI Report
- **Unlocked AI Stage:** **`40-bit` RSA** (`n <= 1,099,511,627,775`, ~`13` digits) | **Interactive Decrypt Limit:** `7 char(s) (A-Z/0-9)` OR integer `<= 549,755,813,887`
- **Active Stage Blind Score:** `81.2%` accuracy | `724.4` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `1778` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.639, "b2": 0.444, "b3": 0.417, "b4": 0.472, "b5": 0.472, "b6": 0.5, "b7": 0.514, "b8": 0.361, "b9": 0.542, "b10": 0.514, "b11": 0.403, "b12": 0.514, "b13": 0.431}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£1.50`, rem `£1.50`) | Lifetime: **`£0.9539` / `$1.2229`** (cap `£15.00`, rem `£14.05`) | `7` API calls vs `30` £0.00 local cycles | Tokens: `214391` (`94848` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `37` cycles | `8` user tests | `3997` Mod-210 wheel rules (`4416` hits) | `1261` Mod-30 rules | Full archive: `reports/FULL_HISTORY.md`

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
| #8 | `DECRYPT_BLIND_VAULT` | text_base42: 'LEGEND' | `(7, 772245228739, 95158805628)` | `pollard_p_minus_1` (92p) | 1718260115 (`'LEGEND'`) | `110320492463` | Seal e967ea8b -> d=110320492463, m=1718260115 | **PASS** |
| #7 | `DECRYPT_PUBLIC_KEY` | key=(3,655828759), c=445749591 | `(3, 655828759, 445749591)` | `pollard_rho` (85p) | 28473286 (`'HELLO'`) | `437168811` | External (pow(m,e,n)==c) | **PASS** |
| #6 | `USER_MESSAGE_VAULT` | text_base42: 'CAT' | `(257, 756779, 362707)` | `ml_lehman_warp` (43p) | 7161 (`'CAT'`) | `261473` | da2050985bd53ca8 | **PASS** |
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | NONE (External Key) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | NONE (External Key) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | a79e9d0fbe883450 | **PASS** |
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | NONE (External Key) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #37 | **40b** | 72 | -0.245 | 99.7% | 88.9% | **88.9%** | `+0.0%` | `648.6->623.9` | `2135 k/s` | Yes | - | `{"pollard_p_minus_1": 25, "lucas_p_plus_1": 13, "budget_exhausted": 8, "fair_brent_orbit": 21, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1, "ml_squfof_shrink_restore": 2}` |
| #36 | **39b** | 72 | -0.210 | 99.6% | 88.9% | **91.7%** | `+2.8%` | `832.9->495.3` | `2622 k/s` | Yes | UP! | `{"lucas_p_plus_1": 11, "pollard_p_minus_1": 32, "fair_brent_orbit": 19, "ml_cipher_lap_root": 2, "ml_bit_beam": 1, "budget_exhausted": 6, "ml_squfof_shrink_restore": 1}` |
| #35 | **38b** | 72 | -0.131 | 99.6% | 83.3% | **91.7%** | `+8.3%` | `928.6->820.9` | `1948 k/s` | Saved | UP! | `{"lucas_p_plus_1": 15, "ml_squfof_shrink_restore": 32, "fair_brent_orbit": 5, "pollard_p_minus_1": 9, "budget_exhausted": 6, "ml_bit_beam": 2, "ml_lehman_warp": 3}` |
| #34 | **37b** | 70 | 0.910 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `24.9->31.2` | `7471 k/s` | Saved | UP! | `{"pollard_rho": 45, "primorial_gcd": 24, "ml_lehman_warp": 1}` |
| #33 | **36b** | 71 | 0.930 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `22.6->29.4` | `8336 k/s` | Saved | UP! | `{"pollard_rho": 45, "ml_lehman_warp": 4, "primorial_gcd": 20, "ml_cipher_lap_root": 2}` |
| #32 | **35b** | 72 | 0.895 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `17.9->23.2` | `10603 k/s` | Saved | UP! | `{"pollard_rho": 39, "primorial_gcd": 30, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1}` |
| #31 | **34b** | 71 | 0.896 | 99.7% | 98.6% | **100.0%** | `+1.4%` | `49.8->26.6` | `9543 k/s` | Yes | UP! | `{"primorial_gcd": 25, "pollard_rho": 44, "ml_residue_fermat": 1, "ml_lehman_warp": 1}` |
| #30 | **33b** | 71 | 0.852 | 99.7% | 98.6% | **93.0%** | `-5.6%` | `46.9->67.5` | `11587 k/s` | Saved | UP! | `{"pollard_rho": 43, "primorial_gcd": 16, "budget_exhausted": 5, "ml_lehman_warp": 4, "ml_prime_atlas_window": 1, "ml_cipher_lap_root": 2}` |
| #29 | **32b** | 70 | 0.904 | 99.7% | 100.0% | **95.7%** | `-4.3%` | `32.0->53.5` | `14471 k/s` | Saved | UP! | `{"ml_lehman_warp": 5, "pollard_rho": 34, "primorial_gcd": 27, "budget_exhausted": 3, "ml_residue_fermat": 1}` |
| #28 | **31b** | 70 | 0.905 | 96.8% | 100.0% | **100.0%** | `+0.0%` | `22.7->28.4` | `28907 k/s` | Saved | UP! | `{"primorial_gcd": 41, "pollard_rho": 23, "ml_lehman_warp": 3, "ml_residue_fermat": 2, "ml_cipher_lap_root": 1}` |
| #27 | **30b** | 69 | 0.926 | 97.1% | 100.0% | **100.0%** | `+0.0%` | `19.3->23.5` | `43561 k/s` | Saved | UP! | `{"pollard_rho": 18, "primorial_gcd": 45, "ml_lehman_warp": 5, "ml_residue_fermat": 1}` |
| #26 | **29b** | 71 | 0.931 | 97.0% | 100.0% | **100.0%** | `+0.0%` | `14.0->18.3` | `58720 k/s` | Saved | UP! | `{"pollard_rho": 14, "ml_residue_fermat": 4, "primorial_gcd": 50, "ml_lehman_warp": 3}` |
| #25 | **28b** | 66 | 0.940 | 97.1% | 100.0% | **100.0%** | `+0.0%` | `15.2->19.3` | `59442 k/s` | Saved | UP! | `{"primorial_gcd": 42, "pollard_rho": 14, "ml_lehman_warp": 9, "ml_residue_fermat": 1}` |
| #24 | **27b** | 70 | 0.894 | 97.0% | 100.0% | **100.0%** | `+0.0%` | `31.2->12.5` | `74029 k/s` | Yes | UP! | `{"primorial_gcd": 53, "pollard_rho": 9, "ml_lehman_warp": 8}` |
| #23 | **26b** | 70 | 0.863 | 97.0% | 100.0% | **97.1%** | `-2.9%` | `19.2->30.8` | `55107 k/s` | Saved | UP! | `{"pollard_rho": 14, "primorial_gcd": 38, "ml_prime_pair_sieve": 9, "budget_exhausted": 2, "ml_lehman_warp": 4, "ml_cipher_lap_root": 1, "ml_residue_fermat": 2}` |
| #22 | **25b** | 69 | 0.876 | 96.8% | 100.0% | **100.0%** | `+0.0%` | `13.7->24.3` | `66562 k/s` | Saved | UP! | `{"primorial_gcd": 42, "pollard_rho": 11, "ml_lehman_warp": 11, "ml_cipher_lap_root": 3, "ml_prime_pair_sieve": 2}` |
| #21 | **24b** | 66 | 0.935 | 97.0% | 100.0% | **98.5%** | `-1.5%` | `14.4->26.9` | `65029 k/s` | Saved | UP! | `{"pollard_rho": 10, "primorial_gcd": 38, "ml_prime_pair_sieve": 5, "ml_cipher_lap_root": 2, "ml_lehman_warp": 7, "budget_exhausted": 1, "ml_residue_fermat": 3}` |
| #20 | **23b** | 67 | 0.948 | 97.3% | 100.0% | **100.0%** | `+0.0%` | `14.1->22.4` | `73934 k/s` | Saved | UP! | `{"primorial_gcd": 40, "pollard_rho": 6, "ml_prime_pair_sieve": 6, "ml_lehman_warp": 12, "ml_bit_beam": 1, "ml_residue_fermat": 2}` |
| #19 | **22b** | 69 | 0.781 | 97.0% | 59.4% | **100.0%** | `+40.6%` | `54.8->10.3` | `109082 k/s` | Yes | UP! | `{"primorial_gcd": 52, "ml_lehman_warp": 5, "ml_prime_pair_sieve": 6, "pollard_rho": 2, "ml_residue_fermat": 1, "ml_cipher_lap_root": 3}` |
| #18 | **21b** | 70 | 0.892 | 97.1% | 75.7% | **95.7%** | `+20.0%` | `37.9->29.9` | `74573 k/s` | Saved | UP! | `{"primorial_gcd": 36, "ml_bit_beam": 5, "ml_cipher_lap_root": 1, "budget_exhausted": 3, "ml_lehman_warp": 11, "ml_residue_fermat": 10, "ml_prime_pair_sieve": 4}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 39 | `(638440516009, 575082560241) -> 534637*1194157` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 39 | `(845253810949, 686881771665) -> 57367*14734147` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 39 | `(1088474846087, 486238944332) -> 806381*1349827` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 37 | `(1005265579343, 716511159621) -> 129277*7776059` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 36 | `(971979399047, 228188427920) -> 246637*3940931` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 35 | `(969605179427, 529127824866) -> 340297*2849291` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 35 | `(140650517327, 110323892271) -> 56767*2477681` |
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 34 | `(1092477642497, 206674207508) -> 595057*1835921` |
| `23` | `7` | `1` | `(7, 29)` | 97.7% | 34 | `(1087285029503, 638404401210) -> 179917*6043259` |
| `17` | `13` | `1` | `(7, 11)` | 97.2% | 33 | `(680292096947, 542231906933) -> 36277*18752711` |

## 3. Evolved Equations & Simulated Loop-Around Formulas (£0.00 Local Discovery)
| Bits | Source | Target / Loop Family | Discovered Public Formula | Train / Sim Score | Unseen Val Score | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 38b | `python_algebra_sim` | `p_plus_1_lucas_loop` | `gcd(V_M(cipher_twist_P, 1) - 2, n) over smooth q^a <= 97` | 0.412 | **0.412** | **VERIFIED** |
| 39b | `python_algebra_sim` | `p_plus_1_lucas_loop` | `gcd(V_M(fixed_P5_P7, 1) - 2, n) over smooth q^a <= 97` | 0.400 | **0.400** | **VERIFIED** |
| 38b | `python_algebra_sim` | `p_minus_1_power_loop` | `gcd((base_cipher_plus_2)^M - 1, n) over smooth q^a <= 97` | 0.400 | **0.400** | **VERIFIED** |
| 39b | `python_algebra_sim` | `p_minus_1_power_loop` | `gcd((base_cipher_plus_2)^M - 1, n) over smooth q^a <= 97` | 0.362 | **0.362** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #37 | `BLIND_FINAL_TEST` | `(17, 582309156347, 536815283422)` | elim=99.6%, sq_k=[51, 55, 43], lucas_P=[16, 18] | `lucas_p_plus_1` (251p) | `m=528161417466, d=34252805921` | `[90e3025d]` `51059*11404633, d=34252805921, m=528161417466` | **OK** |
| #37 | `BLIND_FINAL_TEST` | `(7, 563067989273, 537346446089)` | elim=99.7%, sq_k=[21, 17, 29], lucas_P=[14, 15] | `pollard_p_minus_1` (142p) | `m=430543820561, d=321752193463` | `[2b5f3338]` `481633*1169081, d=321752193463, m=430543820561` | **OK** |
| #37 | `BLIND_PRACTICE` | `(11, 744729785179, 680171503271)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[6, 8] | `pollard_p_minus_1` (186p) | `m=438832185753, d=203105519123` | `[a7df0e24]` `78643*9469753, d=203105519123, m=438832185753` | **OK** |
| #37 | `BLIND_PRACTICE` | `(23, 1072065477517, 814563721529)` | elim=99.6%, sq_k=[33, 29, 21], lucas_P=[9, 10] | `budget_exhausted` (2048p) | `m=None, d=None` | `[37ec5f85]` `567751*1888267, d=233057178587, m=909435390505` | **MISS** |
| #37 | `OPEN_BOOK_TRAIN` | `(7, 1053301118531, 1043218971751)` | Learned: p%210=107, q%210=163, ln(q/p)=0.28 | `open_book_fit` (0p) | `m=7943612982, d=902827753159` | `[OPEN (Tr]` `890927*1182253, d=902827753159, m=7943612982` | **OK** |
| #36 | `BLIND_FINAL_TEST` | `(13, 292207366723, 127961019946)` | elim=99.6%, sq_k=[51, 55, 43], lucas_P=[12, 14] | `lucas_p_plus_1` (318p) | `m=149399739441, d=179819011845` | `[54dd878a]` `236399*1236077, d=179819011845, m=149399739441` | **OK** |
| #36 | `BLIND_FINAL_TEST` | `(23, 538779039041, 103911740514)` | elim=99.6%, sq_k=[13, 5, 17], lucas_P=[12, 13] | `lucas_p_plus_1` (262p) | `m=221564674404, d=468502148567` | `[a1038a19]` `508367*1059823, d=468502148567, m=221564674404` | **OK** |
| #36 | `BLIND_PRACTICE` | `(13, 549295982479, 499762255740)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[21, 22] | `pollard_p_minus_1` (97p) | `m=422588277743, d=380270386645` | `[1742aea9]` `33287*16501817, d=380270386645, m=422588277743` | **OK** |
| #36 | `BLIND_PRACTICE` | `(23, 407846939909, 142374881507)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[6, 8] | `pollard_p_minus_1` (203p) | `m=177843470028, d=248248114727` | `[90a31f6f]` `38069*10713361, d=248248114727, m=177843470028` | **OK** |
| #36 | `OPEN_BOOK_TRAIN` | `(13, 416835446849, 36343826175)` | Learned: p%210=167, q%210=67, ln(q/p)=5.01 | `open_book_fit` (0p) | `m=10123929546, d=320636522797` | `[OPEN (Tr]` `52667*7914547, d=320636522797, m=10123929546` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 40b | `gemini_hydrogen` | Odd-k Lehman Mod-4 Stride-4 Sieve | For odd k, 4kn = a^2 - b^2 forces a = 2m with m even when kn = 3 (mod 4) and m odd when kn = 1 (mod 4), giving stride=4 in a. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `gemini_hydrogen` | 2-Seed Williams (p+1) Jacobi Coverage | Running 2 distinct Lucas seeds P1, P2 raises P(Jacobi(P^2-4, p) == -1) from 50% to 75%, eliminating misses on smooth p+1 primes such as 567751. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `gemini_hydrogen` | 6k +/- 1 Wheel for Pollard (p-1) and Williams (p+1) Stage-2 | Stepping two progressions by d6 = acc^6 mod n (or Lucas V_{m+6} = V_m * V_6 - V_{m-6} mod n) tests both 6k-1 and 6k+1 in 1 probe (4 mod ops), doubling Stage-2 prime coverage. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `python_ml` | SQUFOF + Lucas + Atlas (`n_mod_19`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 24.7 probes | `-2.8%` | `+0.0%` | **VERIFIED** |
| 39b | `gemini_hydrogen` | Round-Robin SQUFOF Multiplier Racing + Unbalanced Brent Budget | Interleaving 3 SQUFOF multipliers avoids stalling on a single slow discriminant while reserving >= 800 probes for Brent's Rho resolves unbalanced 39-bit semiprimes with sqrt(p) <= 550. | `+6.9%` | `+2.8%` | **VERIFIED** |
| 39b | `gemini_hydrogen` | Stage-2 Lucas V-Sequence Stepping | Using V_{m+2} = V_m * V_2 - V_{m-2} (mod n) after Stage-1 Lucas V_M(P) extends Williams (p+1) to all odd prime factors q in [129, 365] at 1 probe per odd step. | `+6.9%` | `+2.8%` | **VERIFIED** |
| 39b | `python_ml` | SQUFOF + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -72.3 probes | `-4.2%` | `-6.9%` | **REJECTED** |
| 38b | `python_ml` | SQUFOF + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 107.7 probes | `+0.0%` | `+8.3%` | **VERIFIED** |
| 37b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 99.6% prime pairs; trained 425 keys; saved -6.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 36b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 99.7% prime pairs; trained 428 keys; saved -6.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 35b | `python_ml` | Bit-Beam + Prime Elimination (`has_factor_le_53`) | Eliminated 99.7% prime pairs; trained 421 keys; saved -5.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 34b | `gemini_hydrogen` | Zero-Probe <=53-Bit Exact e-th Root & 8-Step Lehman Window | For c + k*n <= 2^53, round((c+k*n)**(1/e)) resolves low-lap small-e roots in 0 probes; testing 8 parity-aligned steps per Farey multiplier k captures rational q/p ratios (e.g., 5/4, 2/1, 7/3) inside 12 probes. | `+5.6%` | `+14.1%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #37 | 40b | `(7, 921058920293, 911645308618)` | `23.871` | `899.172` | 2048 | `budget_exhausted` |
| #37 | 40b | `(11, 997846885873, 136634169396)` | `24.291` | `28.784` | 2048 | `budget_exhausted` |
| #37 | 40b | `(11, 904371342557, 426118649514)` | `64.032` | `5.245` | 2048 | `budget_exhausted` |
| #36 | 39b | `(23, 285251967487, 19476674181)` | `225.114` | `39.067` | 2048 | `budget_exhausted` |
| #36 | 39b | `(257, 320590873531, 257606099016)` | `17.508` | `8.457` | 2048 | `budget_exhausted` |
| #36 | 39b | `(13, 446764614217, 245176674091)` | `112.674` | `13.231` | 2048 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #7 [medium] — KEPT CURRENT)
- **Rationale & Cost:** Upgraded Variant A fixes the exact bottlenecks revealed by the 40-bit sample failures: (1) Pollard (p-1) Stage-2 now uses a 6k +/- 1 wheel (4 modular ops/probe) to double its prime reach from 365 to 733 for fewer probes, directly resolving failures like p=659941 (p-1 = 60*17*647); (2) Williams (p+1) now runs 2 Lucas seeds with a 6k +/- 1 wheel Stage-2 up to 523, raising Jacobi(-1) coverage from 50% to 75% and catching 103-smooth p+1 failures like p=567751; (3) Lehman warp uses mod-4 parity to double stride (stride=4) for odd multipliers; (4) SQUFOF runs 1 active multiplier at a time (preferring k=1 when n%4==1) so remaining probes are not diluted across 2 slow discriminants. (`37470` tokens, `15140` thinking, **`£0.1592`**)

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_SMOOTH_POWERS = (
    64, 81, 125, 49, 121, 169, 17, 19, 23, 29, 31, 37, 41, 43,
    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
)
_DEFAULT_FAREY_K = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15)
_DEFAULT_SQUFOF_K = (3, 5, 7, 11, 15, 21, 33, 35, 1)
_QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)


def _derive_private_and_decrypt(p: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None, None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    return pow(c, d, n), d


def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
    if val < 0 or e <= 0:
        return None
    if val <= 1:
        return val
    lo = 1 << ((val.bit_length() - 1) // e)
    hi = lo << 1
    while lo <= hi and budget.used < budget.limit:
        budget.step()
        mid = (lo + hi) >> 1
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, budget: ProbeBudget) -> int:
    if r <= 1:
        return 0
    b0 = (S - P_sq) // r
    P_prev = b0 * r + P_sq
    Q_prev = r
    Q_cur = (D - P_prev * P_prev) // Q_prev
    max_rev = min(budget.limit - budget.used, 384)
    for _ in range(max_rev):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        if P_cur == P_prev:
            if budget.used >= budget.limit:
                return 0
            f = budget.gcd(Q_cur, n)
            return f if 1 < f < n else 0
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def _squfof_race(n: int, squfof_ks: list[int] | tuple[int, ...], end_limit: int, budget: ProbeBudget) -> int:
    states = []
    for k in squfof_ks:
        if len(states) >= 2 or budget.used >= end_limit or budget.used >= budget.limit:
            break
        if k <= 0:
            budget.step()
            continue
        g = budget.gcd(k, n)
        if 1 < g < n:
            return g
        if g == 1:
            D = k * n
            S = math.isqrt(D)
            if S * S == D:
                return budget.gcd(S, n) if budget.used < budget.limit else 0
            states.append([D, S, 1, S, D - S * S, 0])
    idx = 0
    while states and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i = st
        if Q_cur <= 0:
            states.pop(idx)
            if states:
                idx %= len(states)
            continue
        step_i += 1
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next:
                if r <= 1:
                    states.pop(idx)
                    if states:
                        idx %= len(states)
                    continue
                f = _squfof_reverse_restore(D, S, P_cur, r, n, budget)
                if 1 < f < n:
                    return f
        st[2], st[3], st[4], st[5] = Q_cur, P_cur, Q_next, step_i
        idx = (idx + 1) % len(states)
    return 0


def _brent_orbit(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shift = (c % 29) + 1
    if shift % n in (0, n - 2):
        shift += 1
    y = x = ys = 2
    r_pow = 1
    q_prod = 1
    step_in_r = 0
    while budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        diff = x - y if x >= y else y - x
        q_prod = (q_prod * diff) % n
        step_in_r += 1
        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                return g_orb
            if g_orb == n:
                for _ in range(16):
                    if budget.used + 2 > budget.limit:
                        break
                    budget.step()
                    ys = (ys * ys + shift) % n
                    d_back = x - ys if x >= ys else ys - x
                    g_back = budget.gcd(d_back, n)
                    if 1 < g_back < n:
                        return g_back
                    if g_back == n:
                        break
                shift += 2
                y = x = ys = 2
                r_pow = 1
                q_prod = 1
                step_in_r = 0
                continue
            ys = y
        if step_in_r == r_pow:
            x = y
            ys = y
            r_pow <<= 1
            step_in_r = 0
    return 0


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
    hints = ml_hints or {}
    root = math.isqrt(n)

    if budget.used < budget.limit:
        g = budget.gcd(c, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "gcd_shared"
    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"

    found_p = 0
    for sp in _TINY_PRIMES:
        if budget.used >= budget.limit:
            break
        budget.step()
        if sp <= root and n % sp == 0:
            found_p = sp
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"

    if e <= 7:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if 3 <= p_cand <= root and n % p_cand == 0:
            m, d = _derive_private_and_decrypt(p_cand, n, e, c)
            if m is not None:
                return m, d, "ml_bit_beam"

    for k in hints.get("lehman_multipliers", _DEFAULT_FAREY_K)[:10]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if k <= 0:
            continue
        kn4 = 4 * k * n
        a0 = math.isqrt(kn4 - 1) + 1
        if (k & 1) == 1 and (a0 & 1) == 1:
            a0 += 1
        stride = 2 if (k & 1) == 1 else 1
        for off in range(3):
            if budget.used >= budget.limit:
                break
            budget.step()
            a = a0 + off * stride
            b2 = a * a - kn4
            if (b2 & 63) not in _QR64:
                continue
            b = math.isqrt(b2)
            if b * b == b2 and budget.used < budget.limit:
                f = budget.gcd(a - b, n)
                if 1 < f < n:
                    found_p = f
                    break
        if found_p:
            break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_lehman_warp"

    acc = (c % (n - 3)) + 2 if n > 5 else 2
    for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
        if budget.used + 2 > budget.limit:
            break
        acc = budget.powmod(acc, q_pow, n)
        if (idx % 10 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
            f = budget.gcd((acc - 1) % n, n)
            if 1 < f < n:
                found_p = f
                break
            if f == n:
                break
    if not found_p and budget.used + 10 < budget.limit:
        d2 = budget.powmod(acc, 2, n)
        cur = budget.powmod(acc, 127, n)
        prod = 1
        for s_idx in range(1, 120):
            if budget.used + 2 > budget.limit:
                break
            budget.step()
            cur = (cur * d2) % n
            prod = (prod * (cur - 1)) % n
            if (s_idx & 15) == 0 or s_idx == 119:
                f = budget.gcd(prod, n)
                if 1 < f < n:
                    found_p = f
                    break
                if f == n:
                    break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "pollard_p_minus_1"

    for P_seed in hints.get("lucas_seeds", [5, 7])[:1]:
        if budget.used + 2 > budget.limit:
            break
        budget.step()
        v = P_seed % n
        for idx, q_pow in enumerate(_SMOOTH_POWERS, start=1):
            if budget.used + 2 > budget.limit:
                break
            v = budget.lucas_v(v, q_pow, n)
            if (idx % 10 == 0 or idx == len(_SMOOTH_POWERS)) and budget.used < budget.limit:
                f = budget.gcd((v - 2) % n, n)
                if 1 < f < n:
                    found_p = f
                    break
                if f == n:
                    break
        if not found_p and budget.used + 10 < budget.limit:
            v2 = budget.lucas_v(v, 2, n)
            v_prev = budget.lucas_v(v, 125, n)
            v_cur = budget.lucas_v(v, 127, n)
            prod = 1
            for s_idx in range(1, 100):
                if budget.used + 2 > budget.limit:
                    break
                budget.step()
                v_next = (v_cur * v2 - v_prev) % n
                v_prev, v_cur = v_cur, v_next
                prod = (prod * (v_cur - 2)) % n
                if (s_idx & 15) == 0 or s_idx == 99:
                    f = budget.gcd(prod, n)
                    if 1 < f < n:
                        found_p = f
                        break
                    if f == n:
                        break
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "lucas_p_plus_1"

    brent_end = min(budget.limit, budget.used + 900)
    found_p = _brent_orbit(n, c, brent_end, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "fair_brent_orbit"

    found_p = _squfof_race(n, hints.get("squfof_multipliers", _DEFAULT_SQUFOF_K), budget.limit, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "ml_squfof_shrink_restore"

    return None, None, "budget_exhausted"
```
