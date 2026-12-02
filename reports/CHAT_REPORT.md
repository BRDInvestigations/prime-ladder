# Prime Ladder v7 (Path B) — Autonomous Compression, ECM & Theorist Report
- **Unlocked AI Stage:** **`51-bit` RSA** (`n <= 2,251,799,813,685,247`, ~`16` digits) | **Interactive Decrypt Limit:** `9 char(s) (A-Z/0-9)` OR integer `<= 1,125,899,906,842,623`
- **Active Stage Blind Score:** `90.6%` accuracy | `403.6` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `332` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.556, "b2": 0.569, "b3": 0.542, "b4": 0.458, "b5": 0.403, "b6": 0.556, "b7": 0.458, "b8": 0.431, "b9": 0.542, "b10": 0.5, "b11": 0.583, "b12": 0.5, "b13": 0.444}`
- **Open Cost & Budget Ledger:** This run: **`£0.3137`** (cap `£1.50`, rem `£1.19`) | Lifetime: **`£1.6033` / `$2.0663`** (cap `£15.00`, rem `£13.40`) | `9` API calls vs `40` £0.00 local cycles | Tokens: `349457` (`174127` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `49` cycles | `8` user tests | `8060` Mod-210 wheel rules (`9602` hits) | `1261` Mod-30 rules | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(fixed_P5_P7)`: `9.7%` | `pollard_p_minus_1_best(base_2)`: `11.1%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `2.8%` | `empirical_lehman_top_k`: `[28, 3, 20, 30, 35, 45]` | `empirical_lehman_peak_rate`: `2.8%` | `ecm_suyama_4curve`: `12.5%`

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
| #31 | **34b** | 71 | 0.896 | 99.7% | 98.6% | **100.0%** | `+1.4%` | `49.8->26.6` | `9543 k/s` | Yes | UP! | `{"primorial_gcd": 25, "pollard_rho": 44, "ml_residue_fermat": 1, "ml_lehman_warp": 1}` |
| #30 | **33b** | 71 | 0.852 | 99.7% | 98.6% | **93.0%** | `-5.6%` | `46.9->67.5` | `11587 k/s` | Saved | UP! | `{"pollard_rho": 43, "primorial_gcd": 16, "budget_exhausted": 5, "ml_lehman_warp": 4, "ml_prime_atlas_window": 1, "ml_cipher_lap_root": 2}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 48 | `(1040360126586797, 119270621931536) -> 11447591*90880267` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 48 | `(24308263681519, 2528215095716) -> 2306977*10536847` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 45 | `(1866653847587153, 500022275620482) -> 7348207*254028479` |
| `23` | `29` | `-1` | `(7, 29)` | 96.9% | 44 | `(691803107205083, 602217528398592) -> 16271767*42515549` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 44 | `(259053780571639, 149695547514659) -> 801217*323325367` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 42 | `(755393780971607, 666735283170704) -> 15970567*47299121` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 42 | `(270964192431617, 261625357372359) -> 1270747*213232211` |
| `7` | `13` | `1` | `(11, 17)` | 97.2% | 41 | `(1568477875878217, 1119517582287214) -> 4599071*341042327` |
| `29` | `257` | `-1` | `(7, 17)` | 96.7% | 41 | `(905939140523369, 764568079700406) -> 4927567*183851207` |
| `19` | `23` | `1` | `(7, 7)` | 95.4% | 41 | `(1103371770354499, 311465683825125) -> 5482207*201264157` |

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
| #49 | `BLIND_FINAL_TEST` | `(17, 1718111040220739, 564193779861551)` | elim=99.6%, sq_k=[23, 19, 35], lucas_P=[11, 19] | `ecm_wave2` (232p) | `m=1085538893148455, d=808522165318193` | `[2c8b6ff5]` `1195021*1437724559, d=808522165318193, m=1085538893148455` | **OK** |
| #49 | `BLIND_FINAL_TEST` | `(257, 1888078346567981, 393678306898703)` | elim=99.6%, sq_k=[33, 57, 29], lucas_P=[14, 15] | `ecm_wave2` (256p) | `m=1655436376942992, d=925671059729993` | `[0cf8a14c]` `581311*3247965971, d=925671059729993, m=1655436376942992` | **OK** |
| #49 | `BLIND_PRACTICE` | `(257, 1240360714382963, 778111834351070)` | elim=99.6%, sq_k=[39, 35, 43], lucas_P=[3, 6] | `ecm_wave3` (333p) | `m=196762104537235, d=279925726418033` | `[08978be9]` `7738981*160274423, d=279925726418033, m=196762104537235` | **OK** |
| #49 | `BLIND_PRACTICE` | `(11, 1892583589182037, 464981447256783)` | elim=99.7%, sq_k=[65, 57, 77], lucas_P=[3, 5] | `ecm_wave2` (232p) | `m=1234270809666699, d=172052944267171` | `[60a7b2b5]` `1576277*1200666881, d=172052944267171, m=1234270809666699` | **OK** |
| #49 | `OPEN_BOOK_TRAIN` | `(29, 1177735039905421, 518158130444101)` | Learned: p%210=163, q%210=37, ln(q/p)=3.73 | `open_book_fit` (0p) | `m=1002225426572464, d=1055900177361077` | `[OPEN (Tr]` `5320093*221374897, d=1055900177361077, m=1002225426572464` | **OK** |
| #48 | `BLIND_FINAL_TEST` | `(17, 661601157482987, 368584817126483)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[19, 23] | `ecm_wave2` (256p) | `m=407580161958142, d=505930252518233` | `[96a0b3ab]` `15585047*42451021, d=505930252518233, m=407580161958142` | **OK** |
| #48 | `BLIND_FINAL_TEST` | `(13, 781965037440617, 679369772954026)` | elim=99.6%, sq_k=[33, 29, 57], lucas_P=[14, 15] | `ecm_wave2` (172p) | `m=539862450599564, d=300755613582277` | `[e3967fff]` `1775777*440350921, d=300755613582277, m=539862450599564` | **OK** |
| #48 | `BLIND_PRACTICE` | `(5, 593276102269423, 497281848167684)` | elim=99.8%, sq_k=[35, 39, 43], lucas_P=[18, 19] | `ecm_wave1` (85p) | `m=558859932326910, d=355965076235405` | `[8e5aeca6]` `608737*974601679, d=355965076235405, m=558859932326910` | **OK** |
| #48 | `BLIND_PRACTICE` | `(11, 1056855494356313, 271188303089946)` | elim=99.7%, sq_k=[5, 1, 13], lucas_P=[10, 11] | `budget_exhausted` (2048p) | `m=None, d=None` | `[248ceb6f]` `15724451*67210963, d=672544352722391, m=838786090223076` | **MISS** |
| #48 | `OPEN_BOOK_TRAIN` | `(17, 1010979510497357, 754777128479268)` | Learned: p%210=13, q%210=89, ln(q/p)=4.12 | `open_book_fit` (0p) | `m=773681862286301, d=535224312512045` | `[OPEN (Tr]` `4052383*249477779, d=535224312512045, m=773681862286301` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 51b | `gemini_hydrogen` | Long-Orbit Twisted Brent Threshold | Resetting Brent orbits every 400 steps prevents collisions on 24..26-bit primes (expected rho length ~5000); raising the reset horizon to 1200-1600 steps matches 51-bit prime scale. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `gemini_hydrogen` | Two-Batch Front-Loaded ECM Curve Schedule | Running top 6 Suyama sigmas through W1+W2 before initializing curves 7..12 avoids paying W1 on curves 7..12 for ~45% of keys solved in W2, reducing average probes while preserving full W3/W4 depth on hard keys. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `gemini_hydrogen` | Chained B1=283 Stage-1 Dual Smoothness + g==n Split Recovery | Failure n=1539830524608083 had p-1 = 2*3^2*11*149*283, escaping B1=139 Stage-2 because two primes (149, 283) exceeded B1. Chaining kw1*kw2 -> kw3 (B1=283) costs +14 probes and splits g==n by replaying _ECM_W3. | `+0.0%` | `+0.0%` | **REJECTED** |
| 51b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -6.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 50b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_71`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.1 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 49b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 11.7 probes | `+0.0%` | `+1.4%` | **VERIFIED** |
| 48b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved -7.5 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 47b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_17`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 46b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -20.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 45b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_31`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.7 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 44b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 43b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #49 | 51b | `(5, 2104682719797859, 1557994520024114)` | `1.912` | `24.242` | 2048 | `budget_exhausted` |
| #49 | 51b | `(5, 2085065503095833, 1300841168544978)` | `662.638` | `125.146` | 2048 | `budget_exhausted` |
| #49 | 51b | `(257, 1595533640442377, 826395231771005)` | `183.049` | `105.347` | 2048 | `budget_exhausted` |
| #48 | 50b | `(257, 1103523530324977, 719418098757844)` | `8.076` | `21.039` | 2048 | `budget_exhausted` |
| #48 | 50b | `(257, 1065187562213647, 981336799428207)` | `134.196` | `25.159` | 2048 | `budget_exhausted` |
| #48 | 50b | `(23, 676444732134791, 618093212636412)` | `2.028` | `64.760` | 2048 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #9 [high] — KEPT CURRENT)
- **Rationale & Cost:** AST Rejected (Variant-A(Optimizer): Loop unrolling blocked at line 398: 12 heavy ops per step (max 10; k) | Variant A (Proven Optimizer) fixes the two bottlenecks revealed by the 51-bit diagnostics and failure trace (97.22% -> targeting 100% and lower avg probes): (1) chunks tiny-prime trial division 3..101 into 5 GCD probes instead of 15 step probes; (2) front-loads 6 top Suyama curves (6,11,17,23,29,37) through Wave 1 -> Wave 2 before expanding to 12 curves and Wave 3, cutting avg probes on W2 hits; (3) upgrades Pollard p-1 and Williams p+1 Stage-1 from B1=139 to chained B1=283 (kw1*kw2 -> kw3 with g==n split-recovery, which directly rescues failure n=1539830524608083 where p-1=2*3^2*11*149*283) and extends mod-30 BSGS Stage-2 to B2=1800 with a complementary Jacobi=+1 Lucas seed; (4) deepens adaptive SQUFOF (2 concurrent states, 220 steps, 450-probe cap, expanded trivial-factor filter); (5) adds ECM Wave 4 (293..547) and reserve curves before a 1200-step-orbit Twisted Brent. (`66213` tokens, `36567` thinking, **`£0.3137`**)

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (
    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
)
_ECM_SIGMAS = (6, 23, 11, 17, 29, 37, 7, 13, 19, 31)
_CAND_SQUFOF_K = (1, 3, 5, 7, 11, 15, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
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
        if p_val < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _jacobi(a: int, n: int, budget: ProbeBudget) -> int:
    if n <= 0 or (n & 1) == 0:
        return 0
    a %= n
    result = 1
    while a != 0 and budget.used < budget.limit:
        budget.step()
        tz = (a & -a).bit_length() - 1
        if tz:
            a >>= tz
            if (tz & 1) == 1 and (n & 7) in (3, 5):
                result = -result
        a, n = n, a
        if (a & 3) == 3 and (n & 3) == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for q in powers:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= q
    return k


def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, max_rev: int, budget: ProbeBudget) -> int:
    if r <= 1 or budget.used >= budget.limit:
        return 0
    g = budget.gcd(r, n)
    if 1 < g < n:
        return g
    b0 = (S - P_sq) // r
    P_prev = b0 * r + P_sq
    Q_prev = r
    Q_cur = (D - P_prev * P_prev) // Q_prev
    limit_rev = min(max_rev, budget.limit - budget.used)
    for _ in range(limit_rev):
        budget.step()
        if Q_cur <= 0:
            return 0
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        if P_cur == P_prev:
            if budget.used < budget.limit:
                f = budget.gcd(Q_cur, n)
                return f if 1 < f < n else 0
            return 0
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
    return 0


def _init_squfof_state(k: int, n: int, max_steps: int, budget: ProbeBudget) -> tuple[list | None, int]:
    if k <= 0 or budget.used >= budget.limit:
        return None, 0
    g = budget.gcd(k, n)
    if 1 < g < n:
        return None, g
    if g != 1:
        return None, 0
    D = k * n
    S = math.isqrt(D)
    if S * S == D:
        f = budget.gcd(S, n) if budget.used < budget.limit else 0
        return None, (f if 1 < f < n else 0)
    L = 2 * math.isqrt(2 * S)
    return [D, S, 1, S, D - S * S, 0, k, set(), L, max_steps], 0


def _adaptive_squfof(n: int, hints: dict, end_limit: int, max_steps: int, budget: ProbeBudget) -> int:
    scored: list[tuple[int, int]] = []
    seen: set[int] = set()
    ml_ks = hints.get("squfof_multipliers", [])[:6]
    for k in ml_ks:
        if budget.used >= budget.limit:
            break
        budget.step()
        if isinstance(k, int) and k > 0 and k not in seen:
            seen.add(k)
            kn = k * n
            sc = 6 if (kn & 7) == 1 else (4 if (kn & 3) == 1 else 2)
            scored.append((sc, k))
    for k in _CAND_SQUFOF_K:
        if budget.used >= budget.limit:
            break
        budget.step()
        if k not in seen:
            seen.add(k)
            kn = k * n
            sc = 4 if (kn & 7) == 1 else (2 if (kn & 3) == 1 else 0)
            if (kn % 3) == 1:
                sc += 2
            if (kn % 5) in (1, 4):
                sc += 1
            scored.append((sc, k))
    scored.sort(reverse=True)
    states: list[list] = []
    k_idx = 0
    idx = 0
    n_ks = len(scored)
    while (states or k_idx < n_ks) and budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        if len(states) < 3 and k_idx < n_ks:
            st_new, hit = _init_squfof_state(scored[k_idx][1], n, max_steps, budget)
            k_idx += 1
            if hit:
                return hit
            if st_new is not None:
                states.append(st_new)
            if not states:
                continue
        if idx >= len(states):
            idx = 0
        st = states[idx]
        D, S, Q_prev, P_prev, Q_cur, step_i, k, bad, L, max_st = st
        if Q_cur <= 0:
            states.pop(idx)
            continue
        step_i += 1
        q_step = (S + P_prev) // Q_cur
        P_cur = q_step * Q_cur - P_prev
        Q_next = Q_prev + q_step * (P_prev - P_cur)
        if Q_cur <= L and len(bad) < 24:
            bad.add(Q_cur >> 1 if (Q_cur & 1) == 0 else Q_cur)
        if P_cur == P_prev:
            if budget.used < budget.limit:
                f = budget.gcd(Q_cur, n)
                if 1 < f < n:
                    return f
            states.pop(idx)
            continue
        if Q_next == 1 or step_i >= max_st:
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


def _mod30_bsgs_stage2(v1: int, n: int, max_k: int, budget: ProbeBudget) -> int:
    if budget.used + 10 >= budget.limit:
        return 0
    v7 = budget.lucas_v(v1, 7, n)
    v11 = budget.lucas_v(v1, 11, n)
    v13 = budget.lucas_v(v1, 13, n)
    v30 = budget.lucas_v(v1, 30, n)
    v_prev = budget.lucas_v(v1, 90, n)
    v_cur = budget.lucas_v(v1, 120, n)
    prod = 1
    steps = 0
    for k_step in range(4, max_k + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d_prod = (v_cur - v1) * (v_cur - v7) * (v_cur - v11) * (v_cur - v13)
        prod = (prod * d_prod) % n
        steps += 1
        if (steps & 7) == 0 or k_step == max_k:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                return 0
            prod = 1
        v_next = (v_cur * v30 - v_prev) % n
        v_prev, v_cur = v_cur, v_next
    return 0


def _twisted_brent(n: int, c: int, end_limit: int, budget: ProbeBudget) -> int:
    shifts = ((c % 29) + 1, (c % 89) + 3, (n % 53) + 5, 1, 7, 11, 17, 23)
    s_idx = 0
    shift = shifts[0]
    if shift % n in (0, n - 2):
        shift += 1
    y = x = ys = 2
    r_pow = 1
    q_prod = 1
    step_in_r = 0
    total_steps = 0
    while budget.used < end_limit and budget.used < budget.limit:
        budget.step()
        y = (y * y + shift) % n
        diff = x - y if x >= y else y - x
        q_prod = (q_prod * diff) % n
        step_in_r += 1
        total_steps += 1
        if (step_in_r & 15) == 0 or step_in_r == r_pow:
            if budget.used >= budget.limit:
                break
            g_orb = budget.gcd(q_prod, n)
            if 1 < g_orb < n:
                return g_orb
            if g_orb == n or total_steps >= 400:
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
                s_idx = (s_idx + 1) % len(shifts)
                shift = shifts[s_idx]
                if shift % n in (0, n - 2):
                    shift += 1
                y = x = ys = 2
                r_pow = 1
                q_prod = 1
                step_in_r = 0
                total_steps = 0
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
    if root * root == n:
        m, d = _derive_private_and_decrypt(root, n, e, c)
        if m is not None:
            return m, d, "square_root"
    if (n & 1) == 0:
        m, d = _derive_private_and_decrypt(2, n, e, c)
        if m is not None:
            return m, d, "small_prime_trial"
    if budget.used < budget.limit:
        g = budget.gcd(c, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "gcd_shared"
    for sp in _TINY_PRIMES:
        if budget.used >= budget.limit:
            break
        budget.step()
        if sp <= root and n % sp == 0:
            m, d = _derive_private_and_decrypt(sp, n, e, c)
            if m is not None:
                return m, d, "small_prime_trial"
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
            m, d = _derive_private_and_decrypt(p_cand, n, e, c)
            if m is not None:
                return m, d, "ml_bit_beam"
    kw1 = _build_exp(_ECM_W1, budget)
    c_w1 = (kw1.bit_length() + 11) // 12
    curves: list[tuple[int, int, int]] = []
    for sigma in _ECM_SIGMAS:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sigma, n)
        if x == 0:
            if 1 < z < n:
                m, d = _derive_private_and_decrypt(z, n, e, c)
                if m is not None:
                    return m, d, "ecm_wave1"
            continue
        if z == 0:
            continue
        x, z = budget.ecm_mul(x, z, kw1, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "ecm_wave1"
        if g == 1:
            curves.append((x, z, a24))
    kw2 = _build_exp(_ECM_W2, budget)
    c_w2 = (kw2.bit_length() + 11) // 12
    surv2: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + c_w2 + 2 > budget.limit:
            break
        x, z = budget.ecm_mul(x, z, kw2, a24, n)
        if budget.used >= budget.limit:
            break
        g = budget.gcd(z, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "ecm_wave2"
        if g == 1:
            surv2.append((x, z, a24))
    if surv2 and budget.used + 45 < budget.limit:
        kw3 = _build_exp(_ECM_W3, budget)
        c_w3 = (kw3.bit_length() + 11) // 12
        for x, z, a24 in surv2[:6]:
            if budget.used + c_w3 + 2 > budget.limit:
                break
            x, z = budget.ecm_mul(x, z, kw3, a24, n)
            if budget.used >= budget.limit:
                break
            g = budget.gcd(z, n)
            if 1 < g < n:
                m, d = _derive_private_and_decrypt(g, n, e, c)
                if m is not None:
                    return m, d, "ecm_wave3"
    found_p = _adaptive_squfof(n, hints, min(budget.limit, budget.used + 360), 160, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "adaptive_mod8_squfof"
    k_s1 = kw1 * kw2
    k_s1_cost = (k_s1.bit_length() + 15) // 16
    p_seed = 5
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19):
        if budget.used + 20 >= budget.limit:
            break
        budget.step()
        if _jacobi(cand_s * cand_s - 4, n, budget) == -1:
            p_seed = cand_s
            break
    if budget.used + k_s1_cost + 2 <= budget.limit:
        v = budget.lucas_v(p_seed % n, k_s1, n)
        g = budget.gcd((v - 2) % n, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "lucas_p_plus_1"
        if g == 1:
            f_bsgs = _mod30_bsgs_stage2(v, n, 46, budget)
            if 1 < f_bsgs < n:
                m, d = _derive_private_and_decrypt(f_bsgs, n, e, c)
                if m is not None:
                    return m, d, "lucas_p_plus_1"
    if budget.used + k_s1_cost + 4 <= budget.limit:
        base = (c + 2) % n
        if base < 2 or base >= n - 1:
            base = 3
        b = budget.powmod(base, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        if 1 < g < n:
            m, d = _derive_private_and_decrypt(g, n, e, c)
            if m is not None:
                return m, d, "pollard_p_minus_1"
        if g == 1 and b > 1:
            gb = budget.gcd(b, n)
            if 1 < gb < n:
                m, d = _derive_private_and_decrypt(gb, n, e, c)
                if m is not None:
                    return m, d, "pollard_p_minus_1"
            if gb == 1:
                s1 = (b + pow(b, -1, n)) % n
                f_bsgs = _mod30_bsgs_stage2(s1, n, 46, budget)
                if 1 < f_bsgs < n:
                    m, d = _derive_private_and_decrypt(f_bsgs, n, e, c)
                    if m is not None:
                        return m, d, "pollard_p_minus_1"
    found_p = _twisted_brent(n, c, budget.limit, budget)
    if found_p:
        m, d = _derive_private_and_decrypt(found_p, n, e, c)
        if m is not None:
            return m, d, "fair_brent_orbit"
    return None, None, "budget_exhausted"
```
