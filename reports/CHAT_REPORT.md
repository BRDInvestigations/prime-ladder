# Prime Ladder v7 (Path B) — Autonomous Compression, ECM & Theorist Report
- **Unlocked AI Stage:** **`53-bit` RSA** (`n <= 9,007,199,254,740,991`, ~`16` digits) | **Interactive Decrypt Limit:** `9 char(s) (A-Z/0-9)` OR integer `<= 4,503,599,627,370,495`
- **Active Stage Blind Score:** `100.0%` accuracy | `278.0` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `253` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.528, "b2": 0.569, "b3": 0.5, "b4": 0.583, "b5": 0.514, "b6": 0.514, "b7": 0.611, "b8": 0.486, "b9": 0.417, "b10": 0.472, "b11": 0.514, "b12": 0.417, "b13": 0.486}`
- **Open Cost & Budget Ledger:** This run: **`£0.3491`** (cap `£1.50`, rem `£1.15`) | Lifetime: **`£1.9525` / `$2.5198`** (cap `£15.00`, rem `£13.05`) | `10` API calls vs `41` £0.00 local cycles | Tokens: `422344` (`215081` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `51` cycles | `8` user tests | `8665` Mod-210 wheel rules (`10469` hits) | `1261` Mod-30 rules | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(cipher_twist_P)`: `2.8%` | `pollard_p_minus_1_best(base_2)`: `2.8%` | `fair_twisted_orbit_best(shift_e_plus_n30)`: `1.4%` | `empirical_lehman_top_k`: `[3, 70, 1, 2, 4, 5]` | `empirical_lehman_peak_rate`: `1.4%` | `ecm_suyama_4curve`: `4.2%`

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
| #51 | **52b** | 72 | -0.202 | 99.6% | 79.2% | **100.0%** | `+20.8%` | `575.2->263.2` | `292 k/s` | Yes | UP! | `{"ecm_wave1": 24, "ecm_wave2": 27, "ecm_wave3": 13, "ecm_stage2_mod60": 6, "lucas_p_plus_1": 1, "ml_cipher_lap_root": 1}` |
| #50 | **51b** | 72 | -0.460 | 99.6% | 90.3% | **91.7%** | `+1.4%` | `404.7->393.6` | `291 k/s` | Saved | UP! | `{"ecm_wave3": 14, "ecm_wave2": 32, "budget_exhausted": 6, "ecm_wave1": 15, "adaptive_mod8_squfof": 1, "lucas_p_plus_1": 3, "ml_cipher_lap_root": 1}` |
| #49 | **51b** | 72 | -0.217 | 99.6% | 87.5% | **87.5%** | `+0.0%` | `431.1->438.0` | `358 k/s` | Yes | - | `{"ecm_wave2": 29, "ecm_wave1": 23, "budget_exhausted": 9, "ecm_wave3": 6, "lucas_p_plus_1": 3, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #48 | **50b** | 72 | -0.385 | 99.6% | 90.3% | **90.3%** | `+0.0%` | `396.0->403.1` | `320 k/s` | Saved | UP! | `{"ecm_wave2": 36, "ecm_wave3": 13, "budget_exhausted": 7, "ecm_wave1": 13, "ml_cipher_lap_root": 1, "lucas_p_plus_1": 2}` |
| #47 | **49b** | 72 | -0.288 | 99.7% | 93.1% | **94.4%** | `+1.4%` | `346.5->334.8` | `313 k/s` | Saved | UP! | `{"ecm_wave2": 27, "ecm_wave1": 22, "ecm_wave3": 12, "adaptive_mod8_squfof": 3, "budget_exhausted": 4, "pollard_p_minus_1": 1, "lucas_p_plus_1": 2, "ml_cipher_lap_root": 1}` |
| #46 | **48b** | 72 | -0.452 | 99.7% | 93.1% | **93.1%** | `+0.0%` | `354.7->362.2` | `347 k/s` | Saved | UP! | `{"budget_exhausted": 5, "ecm_wave1": 19, "ecm_wave3": 10, "ml_cipher_lap_root": 2, "ecm_wave2": 32, "pollard_p_minus_1": 4}` |
| #45 | **47b** | 72 | -0.315 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `223.5->231.3` | `460 k/s` | Saved | UP! | `{"ecm_wave1": 31, "ecm_wave2": 29, "lucas_p_plus_1": 1, "ecm_wave3": 8, "budget_exhausted": 2, "ml_cipher_lap_root": 1}` |
| #44 | **46b** | 72 | -0.199 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `210.8->231.3` | `328 k/s` | Saved | UP! | `{"ecm_wave1": 38, "ecm_wave2": 26, "ecm_wave3": 2, "budget_exhausted": 2, "lucas_p_plus_1": 2, "ml_cipher_lap_root": 1, "fair_brent_orbit": 1}` |
| #43 | **45b** | 72 | -0.317 | 99.6% | 95.8% | **95.8%** | `+0.0%` | `220.9->228.6` | `591 k/s` | Saved | UP! | `{"ecm_wave1": 44, "ecm_wave2": 20, "budget_exhausted": 3, "ecm_wave3": 3, "lucas_p_plus_1": 2}` |
| #42 | **44b** | 72 | -0.119 | 99.6% | 98.6% | **98.6%** | `+0.0%` | `159.2->167.1` | `806 k/s` | Saved | UP! | `{"ecm_wave1": 50, "ecm_wave2": 20, "budget_exhausted": 1, "fair_brent_orbit": 1}` |
| #41 | **43b** | 72 | -0.303 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `122.1->130.0` | `803 k/s` | Saved | UP! | `{"ecm_wave2": 18, "ecm_wave1": 49, "ecm_wave3": 3, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #40 | **42b** | 72 | -0.118 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `104.3->112.0` | `947 k/s` | Saved | UP! | `{"ecm_wave1": 47, "ecm_wave2": 22, "ml_cipher_lap_root": 3}` |
| #39 | **41b** | 72 | -0.015 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `95.6->103.8` | `1026 k/s` | Saved | UP! | `{"ecm_wave1": 56, "ecm_wave2": 16}` |
| #38 | **40b** | 72 | -0.086 | 99.6% | 87.5% | **100.0%** | `+12.5%` | `670.3->89.6` | `2016 k/s` | Yes | UP! | `{"ecm_wave1": 62, "ecm_wave2": 9, "ml_cipher_lap_root": 1}` |
| #37 | **40b** | 72 | -0.245 | 99.7% | 88.9% | **88.9%** | `+0.0%` | `648.6->623.9` | `2135 k/s` | Yes | - | `{"pollard_p_minus_1": 25, "lucas_p_plus_1": 13, "budget_exhausted": 8, "fair_brent_orbit": 21, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1, "ml_squfof_shrink_restore": 2}` |
| #36 | **39b** | 72 | -0.210 | 99.6% | 88.9% | **91.7%** | `+2.8%` | `832.9->495.3` | `2622 k/s` | Yes | UP! | `{"lucas_p_plus_1": 11, "pollard_p_minus_1": 32, "fair_brent_orbit": 19, "ml_cipher_lap_root": 2, "ml_bit_beam": 1, "budget_exhausted": 6, "ml_squfof_shrink_restore": 1}` |
| #35 | **38b** | 72 | -0.131 | 99.6% | 83.3% | **91.7%** | `+8.3%` | `928.6->820.9` | `1948 k/s` | Saved | UP! | `{"lucas_p_plus_1": 15, "ml_squfof_shrink_restore": 32, "fair_brent_orbit": 5, "pollard_p_minus_1": 9, "budget_exhausted": 6, "ml_bit_beam": 2, "ml_lehman_warp": 3}` |
| #34 | **37b** | 70 | 0.910 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `24.9->31.2` | `7471 k/s` | Saved | UP! | `{"pollard_rho": 45, "primorial_gcd": 24, "ml_lehman_warp": 1}` |
| #33 | **36b** | 71 | 0.930 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `22.6->29.4` | `8336 k/s` | Saved | UP! | `{"pollard_rho": 45, "ml_lehman_warp": 4, "primorial_gcd": 20, "ml_cipher_lap_root": 2}` |
| #32 | **35b** | 72 | 0.895 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `17.9->23.2` | `10603 k/s` | Saved | UP! | `{"pollard_rho": 39, "primorial_gcd": 30, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 49 | `(1278449047048519, 117691932574213) -> 1060177*1205882647` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 49 | `(2037975486372857, 666810927266981) -> 23793191*85653727` |
| `23` | `29` | `-1` | `(7, 29)` | 96.9% | 46 | `(1356741130420253, 764639941204061) -> 9570487*141763019` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 46 | `(1701783176377073, 125047109823208) -> 15177517*112125269` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 45 | `(2424569272805689, 1198722686048922) -> 17314417*140031817` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 44 | `(2658044033708597, 160516040215311) -> 7726237*344028281` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 43 | `(2658044033708597, 2294866397316505) -> 7726237*344028281` |
| `29` | `257` | `-1` | `(7, 17)` | 96.7% | 42 | `(1393366119637259, 321675318473213) -> 3069007*454012037` |
| `19` | `23` | `1` | `(7, 7)` | 95.4% | 42 | `(1278449047048519, 1031810347143404) -> 1060177*1205882647` |
| `23` | `29` | `1` | `(11, 13)` | 96.9% | 42 | `(1672417982436653, 475623595101192) -> 21057671*79420843` |

## 3. Evolved Equations & Simulated Compression Formulas (£0.00 Local Discovery)
| Bits | Source | Target / Loop Family | Discovered Public Formula | Train / Sim Score | Unseen Val Score | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 45b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=53)` | 0.917 | **0.917** | **VERIFIED** |
| 44b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 43b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 42b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 41b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 40b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 46b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 15] (<=140 steps, median_depth=63)` | 0.833 | **0.833** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 47b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 1, 33, 21, 11] (<=140 steps, median_depth=69)` | 0.792 | **0.792** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #51 | `BLIND_FINAL_TEST` | `(13, 2337667404041873, 2032784893641594)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[12, 13] | `ecm_wave2` (114p) | `m=539979073080465, d=179820561276277` | `[f4217bb5]` `30300301*77149973, d=179820561276277, m=539979073080465` | **OK** |
| #51 | `BLIND_FINAL_TEST` | `(3, 3207659815861603, 2139506764945257)` | elim=99.9%, sq_k=[91, 55, 51], lucas_P=[6, 7] | `ecm_wave1` (73p) | `m=2932699447342055, d=2138439187729787` | `[3bbb75ef]` `3110741*1031156183, d=2138439187729787, m=2932699447342055` | **OK** |
| #51 | `BLIND_PRACTICE` | `(13, 3360677730434467, 1099916311822506)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[13, 14] | `ecm_wave2` (264p) | `m=2894692125040824, d=1809595327367141` | `[8a6c5e14]` `4877489*689018003, d=1809595327367141, m=2894692125040824` | **OK** |
| #51 | `BLIND_PRACTICE` | `(11, 3836594058087829, 2032508615290882)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[16, 17] | `ecm_wave1` (47p) | `m=955386323695934, d=2092496537558051` | `[a6bd9d3a]` `10949*350405887121, d=2092496537558051, m=955386323695934` | **OK** |
| #51 | `OPEN_BOOK_TRAIN` | `(257, 2739465747704927, 2716324818924325)` | Learned: p%210=101, q%210=127, ln(q/p)=4.42 | `open_book_fit` (0p) | `m=448968213778288, d=2707487070034673` | `[OPEN (Tr]` `5728691*478200997, d=2707487070034673, m=448968213778288` | **OK** |
| #50 | `BLIND_FINAL_TEST` | `(29, 1228197449761831, 170732064198773)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[21, 22] | `ecm_wave2` (160p) | `m=918968540069959, d=1143493117049669` | `[f2481a3f]` `1079471*1137777161, d=1143493117049669, m=918968540069959` | **OK** |
| #50 | `BLIND_FINAL_TEST` | `(17, 2053209067251989, 1393915935668468)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[26, 28] | `ecm_wave3` (390p) | `m=331357177568517, d=603884976718193` | `[a4b1a020]` `15709217*130700917, d=603884976718193, m=331357177568517` | **OK** |
| #50 | `BLIND_PRACTICE` | `(11, 1938983506844557, 406690638287166)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[16, 17] | `ecm_wave2` (256p) | `m=1139185067636323, d=1233898394623043` | `[ea1c47d9]` `6274633*309019429, d=1233898394623043, m=1139185067636323` | **OK** |
| #50 | `BLIND_PRACTICE` | `(23, 1807935702211423, 1765781105702468)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[21, 25] | `ecm_wave2` (196p) | `m=793269467356552, d=235817588201015` | `[4ba90f50]` `2109049*857227927, d=235817588201015, m=793269467356552` | **OK** |
| #50 | `OPEN_BOOK_TRAIN` | `(29, 1167113629992997, 469160129808927)` | Learned: p%210=151, q%210=37, ln(q/p)=3.15 | `open_book_fit` (0p) | `m=172361022543937, d=442698208289609` | `[OPEN (Tr]` `7086811*164688127, d=442698208289609, m=172361022543937` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 52b | `gemini_hydrogen` | Chunked Primorial-97 GCD Pre-Filter | Replace 15-24 serial % checks with 5 small (<31-bit) coprime prime-product GCD probes covering primes 3..97, cutting early trial-division overhead by 67%. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `gemini_hydrogen` | Mod-8 Parity-Filtered Fermat + Chained B1=283 p+-1 Split Recovery | Parity-aligned Fermat (a_lsb = 1 if n%4==1 else 0, step=2, QR64 filter) catches q/p ~ 1.0037 failures in <70 probes; chaining kw1*kw2*kw3 (B1=283) into Mod-30/Mod-60 BSGS Stage-2 with snapshotted g==n replay recovers simultaneous p,q hits. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `gemini_hydrogen` | Mod-60 Montgomery ECM Stage-2 Continuation | Precompute 8 baby steps b in {1,7,11,13,17,19,23,29} via ecm_mul, then step [60k]P via differential xADD (9 heavy ops/step) and accumulate prod((X_60k*Z_b - Z_60k*X_b)*Z_60k) mod n with 8-step batch GCD and exact replay split on g==n. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -6.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 435 keys; saved 11.1 probes | `+0.0%` | `+1.4%` | **VERIFIED** |
| 51b | `gemini_hydrogen` | Long-Orbit Twisted Brent Threshold | Resetting Brent orbits every 400 steps prevents collisions on 24..26-bit primes (expected rho length ~5000); raising the reset horizon to 1200-1600 steps matches 51-bit prime scale. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `gemini_hydrogen` | Two-Batch Front-Loaded ECM Curve Schedule | Running top 6 Suyama sigmas through W1+W2 before initializing curves 7..12 avoids paying W1 on curves 7..12 for ~45% of keys solved in W2, reducing average probes while preserving full W3/W4 depth on hard keys. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `gemini_hydrogen` | Chained B1=283 Stage-1 Dual Smoothness + g==n Split Recovery | Failure n=1539830524608083 had p-1 = 2*3^2*11*149*283, escaping B1=139 Stage-2 because two primes (149, 283) exceeded B1. Chaining kw1*kw2 -> kw3 (B1=283) costs +14 probes and splits g==n by replaying _ECM_W3. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -6.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 50b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_71`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.1 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 49b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 11.7 probes | `+0.0%` | `+1.4%` | **VERIFIED** |
| 48b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved -7.5 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #50 | 51b | `(29, 2182514151066377, 312149471119126)` | `4.701` | `2710.859` | 2048 | `budget_exhausted` |
| #50 | 51b | `(17, 2218630142173051, 1439790996036243)` | `10.026` | `263.276` | 2048 | `budget_exhausted` |
| #50 | 51b | `(29, 2069647170207233, 160211833387109)` | `82.174` | `58.480` | 2048 | `budget_exhausted` |
| #49 | 51b | `(5, 2104682719797859, 1557994520024114)` | `1.912` | `24.242` | 2048 | `budget_exhausted` |
| #49 | 51b | `(5, 2085065503095833, 1300841168544978)` | `662.638` | `125.146` | 2048 | `budget_exhausted` |
| #49 | 51b | `(257, 1595533640442377, 826395231771005)` | `183.049` | `105.347` | 2048 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #10 [high] — PROMOTED)
- **Rationale & Cost:** [Variant-A(Optimizer)] Variant A (Proven Optimizer) upgrades the 52-bit pipeline with 4 key fixes: (1) 5-probe chunked GCD trial division for primes <= 97, (2) front-loaded Batch 1+2 (6+6 curves) ECM W1->W2->W3(B1=283) with g==n split recovery, (3) an early Mod-8 Fermat filter catching near-balanced keys (e.g. ratio=1.0037) in <=70 probes, (4) chained B1=283 Stage-1 + Mod-30 BSGS Stage-2 with g==n split recovery for Lucas p+1 and base-2 Pollard p-1, followed by Mod-60 ECM Stage-2 (B2=3929) on surviving B1=283 curves, 3-state Mod-8 SQUFOF, reserve ECM Batch 3, and 1600-step long-horizon Brent. (`72887` tokens, `40954` thinking, **`£0.3491`**)
```diff
--- a/src/active_solver.py
+++ b/src/active_solver.py
@@ -1,15 +1,18 @@
 import math
 from probe_budget import ProbeBudget
 
-_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
+_SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
+_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
 _ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
 _ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
 _ECM_W3 = (
     149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
     211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
 )
-_ECM_SIGMAS = (6, 23, 11, 17, 29, 37, 7, 13, 19, 31)
-_CAND_SQUFOF_K = (1, 3, 5, 7, 11, 15, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
+_SIGMAS_A = (6, 23, 11, 17, 29, 37)
+_SIGMAS_B = (7, 13, 19, 31, 41, 43)
+_SIGMAS_C = (47, 53, 59, 61)
+_CAND_SQUFOF_K = (15, 5, 1, 3, 7, 11, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
 _QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)
 
 
@@ -37,10 +40,7 @@
         p_val = pow(mid, e)
         if p_val == val:
             return mid
-        if p_val < val:
-            lo = mid + 1
-        else:
-            hi = mid - 1
+        lo, hi = (mid + 1, hi) if p_val < val else (lo, mid - 1)
     return None
 
 
@@ -48,19 +48,19 @@
     if n <= 0 or (n & 1) == 0:
         return 0
     a %= n
-    result = 1
+    res = 1
     while a != 0 and budget.used < budget.limit:
         budget.step()
         tz = (a & -a).bit_length() - 1
         if tz:
             a >>= tz
             if (tz & 1) == 1 and (n & 7) in (3, 5):
-                result = -result
+                res = -res
         a, n = n, a
         if (a & 3) == 3 and (n & 3) == 3:
-            result = -result
+            res = -res
         a %= n
-    return result if n == 1 else 0
+    return res if n == 1 else 0
 
 
 def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
@@ -71,6 +71,162 @@
         budget.step()
         k *= q
     return k
+
+
+def _fermat_mod8(n: int, max_steps: int, budget: ProbeBudget) -> int:
+    a = math.isqrt(n) + 1
+    if (a & 1) != (1 if (n & 3) == 1 else 0):
+        a += 1
+    b2 = a * a - n
+    for _ in range(max_steps):
+        if budget.used >= budget.limit:
+            break
+        budget.step()
+        if (b2 & 63) in _QR64:
+            b = math.isqrt(b2)
+            if b * b == b2 and 1 < a - b < n:
+                return a - b
+        b2 += (a << 2) + 4
+        a += 2
+    return 0
+
+
+def _split_ecm_wave(x: int, z: int, a24: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
+    cx, cz = x, z
+    for q in primes:
+        if budget.used + 3 >= budget.limit:
+            break
+        cx, cz = budget.ecm_mul(cx, cz, q, a24, n)
+        g = budget.gcd(cz, n)
+        if 1 < g < n:
+            return g
+    return 0
+
+
+def _run_ecm_init(sigmas: tuple[int, ...], kw1: int, n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
+    c_w1 = (kw1.bit_length() + 11) // 12
+    surv: list[tuple[int, int, int]] = []
+    for sigma in sigmas:
+        if budget.used + c_w1 + 3 > budget.limit:
+            break
+        x, z, a24 = budget.ecm_curve(sigma, n)
+        if x == 0:
+            if 1 < z < n:
+                return z, surv
+            continue
+        if z == 0:
+            continue
+        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
+        if budget.used >= budget.limit:
+            break
+        g = budget.gcd(z1, n)
+        if 1 < g < n:
+            return g, surv
+        if g == n:
+            f = _split_ecm_wave(x, z, a24, _ECM_W1, n, budget)
+            if 1 < f < n:
+                return f, surv
+        elif g == 1:
+            surv.append((x1, z1, a24))
+    return 0, surv
+
+
+def _advance_ecm_wave(curves: list[tuple[int, int, int]], kw: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -
```

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (
    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
)
_SIGMAS_A = (6, 23, 11, 17, 29, 37)
_SIGMAS_B = (7, 13, 19, 31, 41, 43)
_SIGMAS_C = (47, 53, 59, 61)
_CAND_SQUFOF_K = (15, 5, 1, 3, 7, 11, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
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
        p_val = pow(mid, e)
        if p_val == val:
            return mid
        lo, hi = (mid + 1, hi) if p_val < val else (lo, mid - 1)
    return None


def _jacobi(a: int, n: int, budget: ProbeBudget) -> int:
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    res = 1
    while a != 0 and budget.used < budget.limit:
        budget.step()
        tz = (a & -a).bit_length() - 1
        if tz:
            a >>= tz
            if (tz & 1) == 1 and (n & 7) in (3, 5):
                res = -res
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for q in powers:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= q
    return k


def _fermat_mod8(n: int, max_steps: int, budget: ProbeBudget) -> int:
    a = math.isqrt(n) + 1
    if (a & 1) != (1 if (n & 3) == 1 else 0):
        a += 1
    b2 = a * a - n
    for _ in range(max_steps):
        if budget.used >= budget.limit:
            break
        budget.step()
        if (b2 & 63) in _QR64:
            b = math.isqrt(b2)
            if b * b == b2 and 1 < a - b < n:
                return a - b
        b2 += (a << 2) + 4
        a += 2
    return 0


def _split_ecm_wave(x: int, z: int, a24: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cx, cz = x, z
    for q in primes:
        if budget.used + 3 >= budget.limit:
            break
        cx, cz = budget.ecm_mul(cx, cz, q, a24, n)
        g = budget.gcd(cz, n)
        if 1 < g < n:
            return g
    return 0


def _run_ecm_init(sigmas: tuple[int, ...], kw1: int, n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    c_w1 = (kw1.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for sigma in sigmas:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sigma, n)
        if x == 0:
            if 1 < z < n:
                return z, surv
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, _ECM_W1, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _advance_ecm_wave(curves: list[tuple[int, int, int]], kw: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    cost = (kw.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + cost + 2 > budget.limit:
            break
        x1, z1 = budget.ecm_mul(x, z, kw, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, primes, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xp60: int, xm60: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 2 >= budget.limit:
            break
        gz = budget.gcd(zc, n)
        if 1 < gz < n:
            return gz
        for xb, zb in babies:
            if budget.used >= budget.limit:
                break
            g = budget.gcd((xc * zb - zc * xb) % n, n)
            if 1 < g < n:
                return g
        u = ((xc - zc) * xp60) % n
        v = ((xc + zc) * xm60) % n
        xn = (zp * (u + v) * (u + v)) % n
        zn = (xp * (u - v) * (u - v)) % n
        xp, zp, xc, zc = xc, zc, xn, zn
    return 0


def _ecm_mod60_stage2(x: int, z: int, a24: int, n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
    babies: list[tuple[int, int]] = [(x, z)]
    z_acc = z
    for b in (7, 11, 13, 17, 19, 23, 29):
        if budget.used + 4 >= budget.limit:
            return 0
        xb, zb = budget.ecm_mul(x, z, b, a24, n)
        babies.append((xb, zb))
        z_acc = (z_acc * zb) % n
    if budget.used + 6 >= budget.limit:
        return 0
    x60, z60 = budget.ecm_mul(x, z, 60, a24, n)
    x_prev, z_prev = budget.ecm_mul(x, z, (k_start - 1) * 60, a24, n)
    x_cur, z_cur = budget.ecm_mul(x, z, k_start * 60, a24, n)
    gb = budget.gcd((z_acc * z60 * z_prev) % n, n)
    if 1 < gb < n:
        return gb
    if gb == n:
        return 0
    xp60, xm60 = (x60 + z60) % n, (x60 - z60) % n
    b0, b1, b2, b3, b4, b5, b6, b7 = babies
    prod, steps = 1, 0
    sx_p, sz_p, sx_c, sz_c = x_prev, z_prev, x_cur, z_cur
    for k in range(k_start, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        d1 = ((x_cur * b0[1] - z_cur * b0[0]) * (x_cur * b1[1] - z_cur * b1[0])) % n
        d2 = ((x_cur * b2[1] - z_cur * b2[0]) * (x_cur * b3[1] - z_cur * b3[0])) % n
        d3 = ((x_cur * b4[1] - z_cur * b4[0]) * (x_cur * b5[1] - z_cur * b5[0])) % n
        d4 = ((x_cur * b6[1] - z_cur * b6[0]) * (x_cur * b7[1] - z_cur * b7[0])) % n
        prod = (prod * d1 * d2 * d3 * d4 * z_cur) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return _ecm_s2_split(sx_p, sz_p, sx_c, sz_c, babies, xp60, xm60, n, steps, budget)
            prod, steps = 1, 0
        u = ((x_cur - z_cur) * xp60) % n
        v = ((x_cur + z_cur) * xm60) % n
        x_next = (z_prev * (u + v) * (u + v)) % n
        z_next = (x_prev * (u - v) * (u - v)) % n
        x_prev, z_prev, x_cur, z_cur = x_cur, z_cur, x_next, z_next
        if steps == 0:
            sx_p, sz_p, sx_c, sz_c = x_prev, z_prev, x_cur, z_cur
    if steps > 0 and prod != 1 and budget.used < budget.limit:
        g = budget.gcd(prod, n)
        if 1 < g < n:
            return g
        if g == n:
            return _ecm_s2_split(sx_p, sz_p, sx_c, sz_c, babies, xp60, xm60, n, steps, budget)
    return 0


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, max_rev: int, budget: ProbeBudget) -> int:
    if r <= 1 or budget.used >= budget.limit:
        return 0
    g = budget.gcd(r, n)
    if 1 < g < n:
        return g
    P_prev = ((S - P_sq) // r) * r + P_sq
    Q_prev, Q_cur = r, (D - P_prev * P_prev) // r
    for _ in range(min(max_rev, budget.limit - budget.used)):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_st = (S + P_prev) // Q_cur
        P_cur = q_st * Q_cur - P_prev
        if P_cur == P_prev:
            f = budget.gcd(Q_cur, n) if budget.used < budget.limit else 0
            return f if 1 < f < n else 0
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_prev + q_st * (P_prev - P_cur)
    return 0


def _adaptive_squfof(n: int, hints: dict, end_limit: int, max_steps: int, budget: ProbeBudget) -> int:
    scored: list[tuple[int, int]] = []
    seen: set[int] = set()
    cands = tuple(hints.get("squfof_multipliers", [])[:6]) + _CAND_SQUFOF_K
    for k in cands:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(k, int) and k > 0 and k not in seen:
            seen.add(k)
            kn = k * n
            sc = 4 if (kn & 7) == 1 else (2 if (kn & 3) == 1 else 0)
            sc += (2 if (kn % 3) == 1 else 0) + (1 if (kn % 5) in (1, 4) else 0)
            scored.append((sc, k))
    scored.sort(reverse=True)
    states: list[list] = []
    k_idx, idx = 0, 0
    while (states or k_idx < len(scored)) and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        if len(states) < 3 and k_idx < len(scored):
            k = scored[k_idx][1]
            k_idx += 1
            g = budget.gcd(k, n)
            if 1 < g < n:
                return g
            if g == 1:
                D = k * n
                S = math.isqrt(D)
                if S * S == D:
                    f = budget.gcd(S, n) if budget.used < budget.limit else 0
                    if 1 < f < n:
                        return f
                else:
                    states.append([D, S, 1, S, D - S * S, 0, k, set(), 2 * math.isqrt(2 * S)])
            if not states:
                continue
        idx = 0 if idx >= len(states) else idx
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i, k, bad, L = st
        if Q_cur <= 0:
            states.pop(idx)
            continue
        step_i += 1
        q_st = (S + P_prev) // Q_cur
        P_cur = q_st * Q_cur - P_prev
        Q_next = Q_prev + q_st * (P_prev - P_cur)
        if Q_cur <= L and len(bad) < 24:
            bad.add(Q_cur >> 1 if (Q_cur & 1) == 0 else Q_cur)
        if P_cur == P_prev:
            f = budget.gcd(Q_cur, n) if budget.used < budget.limit else 0
            if 1 < f < n:
                return f
            states.pop(idx)
            continue
        if Q_next == 1 or step_i >= max_steps:
            states.pop(idx)
            continue
        if (step_i & 1) == 1 and (Q_next & 63) in _QR64:
            r = math.isqrt(Q_next)
            if r * r == Q_next and r > 1 and r not in bad and (2 * k) % r != 0:
                f = _squfof_reverse_restore(D, S, P_cur, r, n, step_i + 12, budget)
                if 1 < f < n:
                    return f
                if len(bad) < 24:
                    bad.add(r)
        st[2], st[3], st[4], st[5] = Q_cur, P_cur, Q_next, step_i
        idx += 1
    return 0


def _split_mod30_lucas(vp: int, vc: int, v1: int, v7: int, v11: int, v13: int, v30: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in (v1, v7, v11, v13):
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * v30 - vp) % n
    return 0


def _mod30_bsgs_stage2(v1: int, n: int, max_k: int, budget: ProbeBudget) -> int:
    if budget.used + 10 >= budget.limit:
        return 0
    v7, v11, v13 = budget.lucas_v(v1, 7, n), budget.lucas_v(v1, 11, n), budget.lucas_v(v1, 13, n)
    v30, vp, vc = budget.lucas_v(v1, 30, n), budget.lucas_v(v1, 90, n), budget.lucas_v(v1, 120, n)
    prod, steps, sp, sc = 1, 0, vp, vc
    for k_step in range(4, max_k + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        prod = (prod * (vc - v1) * (vc - v7) * (vc - v11) * (vc - v13)) % n
        steps += 1
        if (steps & 7) == 0 or k_step == max_k:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return _split_mod30_lucas(sp, sc, v1, v7, v11, v13, v30, n, steps, budget)
            prod, steps = 1, 0
        vp, vc = vc, (vc * v30 - vp) % n
        if steps == 0:
            sp, sc = vp, vc
    return 0


def _twisted_brent(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shifts = ((c % 29) + 1, (c % 89) + 3, (n % 53) + 5, 1, 7, 11, 17, 23)
    s_idx, shift = 0, shifts[0] + (1 if shifts[0] % n in (0, n - 2) else 0)
    y = x = ys = 2
    r_pow, q_prod, step_in_r, total_steps = 1, 1, 0, 0
    while budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        q_prod = (q_prod * (x - y if x >= y else y - x)) % n
        step_in_r, total_steps = step_in_r + 1, total_steps + 1
        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                return g_orb
            if g_orb == n or total_steps >= 1600:
                if g_orb == n:
                    for _ in range(16):
                        if budget.used + 2 > budget.limit:
                            break
                        budget.step()
                        ys = (ys * ys + shift) % n
                        g_back = budget.gcd(x - ys if x >= ys else ys - x, n)
                        if 1 < g_back < n:
                            return g_back
                        if g_back == n:
                            break
                s_idx = (s_idx + 1) % len(shifts)
                shift = shifts[s_idx] + (1 if shifts[s_idx] % n in (0, n - 2) else 0)
                y = x = ys = 2
                r_pow, q_prod, step_in_r, total_steps = 1, 1, 0, 0
                continue
            ys = y
        if step_in_r == r_pow:
            x, ys, r_pow, step_in_r = y, y, r_pow << 1, 0
    return 0


def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
    hints = ml_hints or {}
    def _solve(p: int, tag: str) -> tuple[int, int | None, str] | None:
        if 1 < p < n:
            m, d = _derive_private_and_decrypt(p, n, e, c)
            if m is not None:
                return m, d, tag
        return None
    root = math.isqrt(n)
    if root * root == n:
        res = _solve(root, "square_root")
        if res:
            return res
    if (n & 1) == 0:
        res = _solve(2, "small_prime_trial")
        if res:
            return res
    if budget.used < budget.limit:
        res = _solve(budget.gcd(c, n), "gcd_shared")
        if res:
            return res
    for ch in _SMALL_CHUNKS:
        if budget.used >= budget.limit:
            break
        g = budget.gcd(n, ch)
        if 1 < g < n:
            res = _solve(g, "small_prime_trial")
            if res:
                return res
        if g == n:
            for sp in _SMALL_PRIMES:
                if budget.used >= budget.limit:
                    break
                budget.step()
                if n % sp == 0:
                    res = _solve(sp, "small_prime_trial")
                    if res:
                        return res
    if e <= 7:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    for p_cand in hints.get("p_beam_candidates", [])[:8]:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(p_cand, int) and 3 <= p_cand <= root and n % p_cand == 0:
            res = _solve(p_cand, "ml_bit_beam")
            if res:
                return res
    kw1 = _build_exp(_ECM_W1, budget)
    hit, surv1_a = _run_ecm_init(_SIGMAS_A, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    kw2 = _build_exp(_ECM_W2, budget)
    hit, surv2_a = _advance_ecm_wave(surv1_a, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, surv1_b = _run_ecm_init(_SIGMAS_B, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, surv2_b = _advance_ecm_wave(surv1_b, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    kw3 = _build_exp(_ECM_W3, budget)
    hit, surv3 = _advance_ecm_wave((surv2_a + surv2_b)[:10], kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    if budget.used + 72 < budget.limit:
        res = _solve(_fermat_mod8(n, 70, budget), "fermat_mod8")
        if res:
            return res
    k_s1 = kw1 * kw2 * kw3
    k_cost = (k_s1.bit_length() + 15) // 16
    p_seed = 5
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19):
        if budget.used + 20 >= budget.limit:
            break
        budget.step()
        if _jacobi(cand_s * cand_s - 4, n, budget) == -1:
            p_seed = cand_s
            break
    if budget.used + k_cost + 4 <= budget.limit:
        v = budget.lucas_v(p_seed % n, k_s1, n)
        g = budget.gcd((v - 2) % n, n)
        res = _solve(g, "lucas_p_plus_1")
        if res:
            return res
        if g == 1:
            res = _solve(_mod30_bsgs_stage2(v, n, 60, budget), "lucas_p_plus_1")
            if res:
                return res
    if budget.used + k_cost + 6 <= budget.limit:
        b = budget.powmod(2, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        res = _solve(g, "pollard_p_minus_1")
        if res:
            return res
        if g == 1 and b > 1 and budget.gcd(b, n) == 1:
            s1 = (b + pow(b, -1, n)) % n
            res = _solve(_mod30_bsgs_stage2(s1, n, 60, budget), "pollard_p_minus_1")
            if res:
                return res
    for x, z, a24 in surv3:
        if budget.used + 85 >= budget.limit:
            break
        res = _solve(_ecm_mod60_stage2(x, z, a24, n, 5, 65, budget), "ecm_stage2_mod60")
        if res:
            return res
    res = _solve(_adaptive_squfof(n, hints, min(budget.limit, budget.used + 360), 170, budget), "adaptive_mod8_squfof")
    if res:
        return res
    hit, surv1_c = _run_ecm_init(_SIGMAS_C, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, surv2_c = _advance_ecm_wave(surv1_c, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, surv3_c = _advance_ecm_wave(surv2_c, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    for x, z, a24 in surv3_c:
        if budget.used + 85 >= budget.limit:
            break
        res = _solve(_ecm_mod60_stage2(x, z, a24, n, 5, 65, budget), "ecm_stage2_mod60")
        if res:
            return res
    res = _solve(_twisted_brent(n, c, budget.limit, budget), "fair_brent_orbit")
    if res:
        return res
    return None, None, "budget_exhausted"
```
