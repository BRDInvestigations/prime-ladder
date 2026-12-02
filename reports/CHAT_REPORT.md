# Prime Ladder v7 (Path B) — Autonomous Compression, ECM & Theorist Report
- **Unlocked AI Stage:** **`59-bit` RSA** (`n <= 576,460,752,303,423,487`, ~`18` digits) | **Interactive Decrypt Limit:** `10 char(s) (A-Z/0-9)` OR integer `<= 288,230,376,151,711,743`
- **Active Stage Blind Score:** `96.9%` accuracy | `607.1` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `147` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.444, "b2": 0.528, "b3": 0.486, "b4": 0.528, "b5": 0.472, "b6": 0.486, "b7": 0.556, "b8": 0.486, "b9": 0.486, "b10": 0.625, "b11": 0.542, "b12": 0.458, "b13": 0.5}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£1.50`, rem `£1.50`) | Lifetime: **`£1.9525` / `$2.5198`** (cap `£15.00`, rem `£13.05`) | `10` API calls vs `47` £0.00 local cycles | Tokens: `422344` (`215081` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `57` cycles | `8` user tests | `10443` Mod-210 wheel rules (`13061` hits) | `1261` Mod-30 rules | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(cipher_twist_P)`: `4.2%` | `pollard_p_minus_1_best(base_2)`: `8.3%` | `fair_twisted_orbit_best(shift_e_plus_n30)`: `2.8%` | `empirical_lehman_top_k`: `[3, 70, 1, 2, 4, 5]` | `empirical_lehman_peak_rate`: `1.4%` | `ecm_suyama_4curve`: `4.2%`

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
| #57 | **58b** | 72 | -0.071 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `424.7->432.4` | `188 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 17, "ecm_wave2": 19, "ecm_wave1": 14, "ecm_wave3": 14, "ml_cipher_lap_root": 2, "lucas_p_plus_1": 5, "pollard_p_minus_1": 1}` |
| #56 | **57b** | 72 | -0.154 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `355.2->363.1` | `212 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 9, "ecm_wave2": 24, "lucas_p_plus_1": 3, "ecm_wave3": 20, "ecm_wave1": 14, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #55 | **56b** | 72 | -0.657 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `425.9->433.9` | `174 k/s` | Saved | UP! | `{"ecm_wave3": 20, "ecm_wave1": 8, "ecm_stage2_mod60": 16, "ecm_wave2": 24, "lucas_p_plus_1": 3, "pollard_p_minus_1": 1}` |
| #54 | **55b** | 72 | -0.222 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `307.2->315.2` | `246 k/s` | Saved | UP! | `{"ecm_wave3": 12, "ecm_wave2": 35, "lucas_p_plus_1": 5, "ecm_stage2_mod60": 8, "ecm_wave1": 12}` |
| #53 | **54b** | 72 | -0.078 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `333.2->341.2` | `206 k/s` | Saved | UP! | `{"ecm_wave1": 16, "ecm_wave2": 23, "ecm_wave3": 22, "ecm_stage2_mod60": 5, "lucas_p_plus_1": 3, "pollard_p_minus_1": 3}` |
| #52 | **53b** | 72 | -0.311 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `281.5->289.6` | `273 k/s` | Saved | UP! | `{"ecm_wave2": 32, "ecm_wave1": 16, "ecm_wave3": 11, "ecm_stage2_mod60": 10, "ml_cipher_lap_root": 3}` |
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

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 52 | `(184239002247458657, 22183316019593418) -> 76754231*2400375847` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 51 | `(77973967446568339, 3922060777362419) -> 17899747*4356149137` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 48 | `(176067470322119897, 6270364488171840) -> 120862177*1456762361` |
| `23` | `29` | `-1` | `(7, 29)` | 96.9% | 48 | `(81567600871920623, 39304343160133120) -> 8965087*9098361329` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 48 | `(97601950354047803, 38249388844947038) -> 41226247*2367471149` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 47 | `(179323705480079507, 128172164557343800) -> 40348057*4444419851` |
| `19` | `23` | `1` | `(7, 7)` | 95.4% | 47 | `(102066877903132369, 74804429513856520) -> 203654887*501175687` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 47 | `(18546650455271447, 8708926403912801) -> 95187187*194843981` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 46 | `(179323705480079507, 94582827359297160) -> 40348057*4444419851` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 46 | `(263241240115246007, 92798943515696750) -> 216513611*1215818437` |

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
| #57 | `BLIND_FINAL_TEST` | `(13, 156510680732004983, 83711761430485553)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[7, 8] | `ecm_wave2` (264p) | `m=16067546962910091, d=36117848023428877` | `[81d96274]` `26359901*5937453283, d=36117848023428877, m=16067546962910091` | **OK** |
| #57 | `BLIND_FINAL_TEST` | `(7, 187005391773272113, 174075435246008177)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[18, 20] | `ecm_stage2_mod60` (840p) | `m=149691276042826561, d=80145166555899643` | `[daa0b7af]` `60673363*3082166251, d=80145166555899643, m=149691276042826561` | **OK** |
| #57 | `BLIND_PRACTICE` | `(29, 207317462568150773, 153905119503638100)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[3, 4] | `ecm_wave3` (460p) | `m=2835937893159553, d=57191022555878165` | `[30574aac]` `35948027*5767144399, d=57191022555878165, m=2835937893159553` | **OK** |
| #57 | `BLIND_PRACTICE` | `(3, 171749824238800921, 158932475963766464)` | elim=99.9%, sq_k=[85, 77, 105], lucas_P=[17, 21] | `ecm_wave3` (366p) | `m=98414632759779678, d=114499882137778315` | `[abaede92]` `208536173*823597277, d=114499882137778315, m=98414632759779678` | **OK** |
| #57 | `OPEN_BOOK_TRAIN` | `(29, 170658490149748369, 129430048526139071)` | Learned: p%210=1, q%210=139, ln(q/p)=5.59 | `open_book_fit` (0p) | `m=63609380533406064, d=164773708074779189` | `[OPEN (Tr]` `25240321*6761343889, d=164773708074779189, m=63609380533406064` | **OK** |
| #56 | `BLIND_FINAL_TEST` | `(23, 113963628270601999, 94939823292909174)` | elim=99.5%, sq_k=[91, 55, 51], lucas_P=[13, 14] | `ecm_wave2` (162p) | `m=24886853210980355, d=94143675108023047` | `[f26308e6]` `491039*232086714641, d=94143675108023047, m=24886853210980355` | **OK** |
| #56 | `BLIND_FINAL_TEST` | `(257, 91945782535470251, 5233685454191792)` | elim=99.6%, sq_k=[23, 19, 15], lucas_P=[6, 9] | `ecm_stage2_mod60` (1070p) | `m=1662539321465391, d=61893462108757793` | `[01dece54]` `25983121*3538673531, d=61893462108757793, m=1662539321465391` | **OK** |
| #56 | `BLIND_PRACTICE` | `(17, 105680730700890647, 100732722854770700)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[15, 16] | `ecm_stage2_mod60` (1417p) | `m=96486779033002771, d=49732106603526833` | `[8c624f0b]` `25508957*4142887171, d=49732106603526833, m=96486779033002771` | **OK** |
| #56 | `BLIND_PRACTICE` | `(257, 81632083949981359, 41471912747139179)` | elim=99.5%, sq_k=[91, 55, 51], lucas_P=[12, 14] | `ecm_wave3` (517p) | `m=28632321150267253, d=78455736875853913` | `[391e7775]` `58600691*1393022549, d=78455736875853913, m=28632321150267253` | **OK** |
| #56 | `OPEN_BOOK_TRAIN` | `(13, 118236873858422801, 14033897488117605)` | Learned: p%210=83, q%210=127, ln(q/p)=8.29 | `open_book_fit` (0p) | `m=100141136395995114, d=109141709655857605` | `[OPEN (Tr]` `5442233*21725801497, d=109141709655857605, m=100141136395995114` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 58b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_19`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 57b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 56b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_13`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 55b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_67`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 54b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 53b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_13`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 52b | `gemini_hydrogen` | Chunked Primorial-97 GCD Pre-Filter | Replace 15-24 serial % checks with 5 small (<31-bit) coprime prime-product GCD probes covering primes 3..97, cutting early trial-division overhead by 67%. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `gemini_hydrogen` | Mod-8 Parity-Filtered Fermat + Chained B1=283 p+-1 Split Recovery | Parity-aligned Fermat (a_lsb = 1 if n%4==1 else 0, step=2, QR64 filter) catches q/p ~ 1.0037 failures in <70 probes; chaining kw1*kw2*kw3 (B1=283) into Mod-30/Mod-60 BSGS Stage-2 with snapshotted g==n replay recovers simultaneous p,q hits. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `gemini_hydrogen` | Mod-60 Montgomery ECM Stage-2 Continuation | Precompute 8 baby steps b in {1,7,11,13,17,19,23,29} via ecm_mul, then step [60k]P via differential xADD (9 heavy ops/step) and accumulate prod((X_60k*Z_b - Z_60k*X_b)*Z_60k) mod n with 8-step batch GCD and exact replay split on g==n. | `+15.3%` | `+20.8%` | **VERIFIED** |
| 52b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -6.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 435 keys; saved 11.1 probes | `+0.0%` | `+1.4%` | **VERIFIED** |
| 51b | `gemini_hydrogen` | Long-Orbit Twisted Brent Threshold | Resetting Brent orbits every 400 steps prevents collisions on 24..26-bit primes (expected rho length ~5000); raising the reset horizon to 1200-1600 steps matches 51-bit prime scale. | `+0.0%` | `+0.0%` | **REJECTED** |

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
