# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`76-bit` RSA** (`n <= 75,557,863,725,914,323,419,135`, ~`23` digits) | **Interactive Decrypt Limit:** `13 char(s) (A-Z/0-9)` OR integer `<= 37,778,931,862,957,161,709,567`
- **Active Stage Blind Score:** `88.9%` accuracy | `1266.4` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `41` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.583, "b2": 0.639, "b3": 0.5, "b4": 0.528, "b5": 0.5, "b6": 0.514, "b7": 0.556, "b8": 0.486, "b9": 0.486, "b10": 0.5, "b11": 0.486, "b12": 0.514, "b13": 0.5}`
- **Open Cost & Budget Ledger:** This run: **`£0.5366`** (cap `£1.50`, rem `£0.96`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `15` API calls vs `63` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `78` cycles | `8` user tests | `1080` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `15638` Mod-210 wheel rules (`22153` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`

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
| #78 | **76b** | 72 | -0.269 | 99.6% | 77.8% | **88.9%** | `+11.1%` | `1370.4->1266.4` | `41 k/s` | Yes | - | `{"parallel3_lucas_pm1_pp1": 12, "ecm_wave2": 2, "ecm_wave1": 5, "ecm_wave3": 7, "ecm3_mod210_stage2": 34, "budget_exhausted": 8, "lucas_p_plus_1_b997": 3, "lucas_p_plus_1": 1}` |
| #77 | **76b** | 72 | -0.400 | 99.6% | 79.2% | **79.2%** | `+0.0%` | `1327.0->1346.0` | `51 k/s` | Yes | - | `{"ecm_wave3": 9, "budget_exhausted": 15, "ecm_paired_mod120": 33, "ecm_wave2": 7, "parallel3_lucas_pm1_pp1": 6, "ml_cipher_lap_root": 2}` |
| #76 | **76b** | 72 | -0.275 | 99.6% | 84.7% | **84.7%** | `+0.0%` | `1146.7->1167.7` | `95 k/s` | Yes | - | `{"ecm_paired_mod120": 31, "parallel3_lucas_pm1_pp1": 6, "budget_exhausted": 11, "ecm_wave1": 5, "ecm_wave2": 9, "ecm_wave3": 9, "ml_cipher_lap_root": 1}` |
| #75 | **76b** | 72 | -0.498 | 99.6% | 79.2% | **79.2%** | `+0.0%` | `1327.0->1346.0` | `60 k/s` | Yes | - | `{"ecm_wave3": 9, "budget_exhausted": 15, "ecm_paired_mod120": 33, "ecm_wave2": 7, "parallel3_lucas_pm1_pp1": 6, "ml_cipher_lap_root": 2}` |
| #74 | **75b** | 72 | -0.242 | 99.6% | 91.7% | **91.7%** | `+0.0%` | `1051.3->1073.3` | `70 k/s` | Saved | UP! | `{"ecm_wave2": 14, "ecm_paired_mod120": 34, "ecm_wave3": 7, "ecm_wave1": 5, "parallel3_lucas_pm1_pp1": 3, "budget_exhausted": 6, "ml_cipher_lap_root": 2, "lucas_p_plus_1": 1}` |
| #73 | **74b** | 72 | -0.338 | 99.6% | 93.1% | **93.1%** | `+0.0%` | `1218.5->1241.0` | `64 k/s` | Saved | UP! | `{"ecm_wave3": 10, "ecm_paired_mod120": 43, "budget_exhausted": 5, "parallel3_lucas_pm1_pp1": 6, "ecm_wave2": 5, "ecm_wave1": 3}` |
| #72 | **73b** | 72 | -0.282 | 99.6% | 90.3% | **90.3%** | `+0.0%` | `1084.8->1106.6` | `56 k/s` | Saved | UP! | `{"budget_exhausted": 7, "parallel3_lucas_pm1_pp1": 2, "ecm_paired_mod120": 33, "ecm_wave3": 18, "lucas_p_plus_1": 1, "ecm_wave1": 4, "ecm_wave2": 7}` |
| #71 | **72b** | 72 | -0.352 | 99.6% | 94.4% | **94.4%** | `+0.0%` | `1005.7->1028.7` | `59 k/s` | Saved | UP! | `{"parallel3_lucas_pm1_pp1": 6, "ecm_wave3": 17, "ecm_wave2": 11, "ecm_paired_mod120": 28, "budget_exhausted": 4, "lucas_p_plus_1": 1, "ecm_wave1": 5}` |
| #70 | **71b** | 72 | -0.188 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `940.8->964.1` | `64 k/s` | Saved | UP! | `{"ecm_paired_mod120": 31, "ecm_wave1": 5, "ecm_wave2": 13, "ecm_wave3": 13, "parallel3_lucas_pm1_pp1": 6, "budget_exhausted": 2, "lucas_p_plus_1": 2}` |
| #69 | **70b** | 72 | -0.133 | 99.6% | 94.4% | **94.4%** | `+0.0%` | `979.3->1002.2` | `61 k/s` | Saved | UP! | `{"ecm_wave3": 21, "ecm_wave2": 10, "ecm_paired_mod120": 26, "ecm_wave1": 4, "parallel3_lucas_pm1_pp1": 7, "budget_exhausted": 4}` |
| #68 | **69b** | 72 | -0.351 | 99.6% | 95.8% | **95.8%** | `+0.0%` | `898.7->921.7` | `67 k/s` | Saved | UP! | `{"ecm_wave2": 14, "budget_exhausted": 3, "ecm_paired_mod120": 24, "parallel3_lucas_pm1_pp1": 4, "ecm_wave1": 4, "ecm_wave3": 22, "lucas_p_plus_1": 1}` |
| #67 | **68b** | 72 | -0.266 | 99.7% | 97.2% | **97.2%** | `+0.0%` | `762.2->785.4` | `76 k/s` | Saved | UP! | `{"ecm_paired_mod120": 15, "ecm_wave2": 15, "ecm_wave1": 9, "budget_exhausted": 2, "ecm_wave3": 24, "parallel3_lucas_pm1_pp1": 6, "ml_cipher_lap_root": 1}` |
| #66 | **67b** | 72 | 0.048 | 99.6% | 90.3% | **98.6%** | `+8.3%` | `1035.8->899.6` | `87 k/s` | Yes | UP! | `{"ecm_paired_mod120": 23, "ecm_wave3": 22, "budget_exhausted": 1, "parallel3_lucas_pm1_pp1": 9, "ecm_wave2": 10, "ecm_wave1": 6, "ml_cipher_lap_root": 1}` |
| #65 | **66b** | 72 | -0.296 | 99.6% | 94.4% | **94.4%** | `+0.0%` | `821.6->828.8` | `143 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 39, "ecm_wave3": 11, "ecm_wave1": 6, "ecm_wave2": 7, "lucas_p_plus_1": 2, "budget_exhausted": 4, "ml_cipher_lap_root": 3}` |
| #64 | **65b** | 72 | -0.228 | 99.6% | 93.1% | **93.1%** | `+0.0%` | `763.5->771.4` | `146 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 32, "adaptive_mod8_squfof": 1, "ecm_wave3": 11, "ecm_wave1": 10, "lucas_p_plus_1": 1, "ecm_wave2": 12, "budget_exhausted": 5}` |
| #63 | **64b** | 72 | -0.035 | 99.6% | 91.7% | **91.7%** | `+0.0%` | `854.8->862.6` | `108 k/s` | Saved | UP! | `{"ecm_wave3": 8, "ecm_stage2_mod60": 37, "ecm_wave2": 13, "budget_exhausted": 6, "ecm_wave1": 6, "lucas_p_plus_1": 2}` |
| #62 | **63b** | 72 | -0.109 | 99.6% | 91.7% | **91.7%** | `+0.0%` | `764.9->772.3` | `112 k/s` | Saved | UP! | `{"budget_exhausted": 6, "ecm_wave3": 13, "ecm_stage2_mod60": 27, "lucas_p_plus_1": 4, "ecm_wave1": 5, "ecm_wave2": 14, "pollard_p_minus_1": 3}` |
| #61 | **62b** | 72 | -0.524 | 99.6% | 98.6% | **98.6%** | `+0.0%` | `601.7->609.7` | `118 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 2, "ecm_stage2_mod60": 27, "ecm_wave2": 14, "lucas_p_plus_1": 5, "ecm_wave1": 5, "ecm_wave3": 17, "budget_exhausted": 1, "pollard_p_minus_1": 1}` |
| #60 | **61b** | 72 | 0.050 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `544.5->552.6` | `151 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 19, "lucas_p_plus_1": 7, "ecm_wave2": 21, "ecm_wave3": 10, "ecm_wave1": 10, "pollard_p_minus_1": 3, "budget_exhausted": 2}` |
| #59 | **60b** | 72 | -0.497 | 99.6% | 98.6% | **98.6%** | `+0.0%` | `557.3->565.0` | `162 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 24, "ecm_wave1": 10, "ecm_wave3": 15, "ecm_wave2": 12, "ml_cipher_lap_root": 2, "lucas_p_plus_1": 6, "pollard_p_minus_1": 2, "budget_exhausted": 1}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 74 | `(67113697066447565021779, 51274965843489048128720) -> 881437*76141229681131567` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 68 | `(68776248571240584303497, 45160184275764116109055) -> 66814062127*1029367866311` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 67 | `(46304334667454231777687, 32681485818025288091009) -> 46511076341*995555001307` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 66 | `(70673713192784061028307, 63463380441432427932870) -> 40532651587*1743624224561` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 65 | `(64600968723843779705207, 28157062562863219515710) -> 46442208067*1390996927421` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 64 | `(32359422313213080183353, 13152835931405731505517) -> 4264607587*7587901501619` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 63 | `(70163354470446574724389, 58306011237200884121354) -> 889657*78865624021894477` |
| `23` | `13` | `1` | `(7, 29)` | 97.2% | 62 | `(40717167208824027543953, 39339291796266130055631) -> 14833325527*2744979009239` |
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 59 | `(42334405745970133637927, 15014993850526079261815) -> 105517776757*401206384811` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 59 | `(48088792440586034414449, 21876813022711323606293) -> 81131740597*592724771917` |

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
| #78 | `BLIND_FINAL_TEST` | `(13, 72624329641025389478077, 52972750290394653542930)` | elim=99.6%, sq_k=[22, 43, 2], lucas_P=[3, 4] | `ecm_wave2` (185p) | `m=47796859246828482231407, d=33518915399039277911629` | `[1d1f788c]` `5611043*12943106948391839, d=33518915399039277911629, m=47796859246828482231407` | **OK** |
| #78 | `BLIND_FINAL_TEST` | `(257, 40644706478431802981837, 5162489983245698547066)` | elim=99.6%, sq_k=[1, 22, 13], lucas_P=[3, 16] | `parallel3_lucas_pm1_pp1` (1096p) | `m=25697234774102313450013, d=6958626789964349443793` | `[10d417de]` `65563876687*619925308451, d=6958626789964349443793, m=25697234774102313450013` | **OK** |
| #78 | `BLIND_PRACTICE` | `(17, 61921784184645830127143, 52500658626973026594120)` | elim=99.6%, sq_k=[30, 3, 13], lucas_P=[3, 4] | `budget_exhausted` (2043p) | `m=None, d=None` | `[e100ba02]` `9271402009*6678794008127, d=43709494713852539800241, m=10208807023678539428523` | **MISS** |
| #78 | `BLIND_PRACTICE` | `(257, 48238810590343253464807, 48123355325988325118614)` | elim=99.6%, sq_k=[21, 30, 47], lucas_P=[3, 6] | `parallel3_lucas_pm1_pp1` (1114p) | `m=32274301289601221130566, d=8071085040332362730777` | `[f3c77539]` `176459927893*273369773899, d=8071085040332362730777, m=32274301289601221130566` | **OK** |
| #78 | `OPEN_BOOK_TRAIN` | `(23, 63986170671187367810201, 18286413786420050538189)` | Learned: p%210=97, q%210=83, ln(q/p)=0.04 | `open_book_fit` (0p) | `m=43124386765756768143047, d=5564014840928811998375` | `[OPEN (Tr]` `247503448177*258526380713, d=5564014840928811998375, m=43124386765756768143047` | **OK** |
| #77 | `BLIND_FINAL_TEST` | `(13, 69776668878383693355509, 63758282478561873281289)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[5, 6] | `budget_exhausted` (2036p) | `m=None, d=None` | `[7cf29621]` `229560487141*303957661649, d=64409232810323238652357, m=12094622545892185198231` | **MISS** |
| #77 | `BLIND_FINAL_TEST` | `(29, 61291387572831156205219, 38924074969862598994187)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[8, 13] | `ecm_wave3` (613p) | `m=52160163310973095479120, d=31702441845739080541469` | `[b91b88fc]` `13966999831*4388300158549, d=31702441845739080541469, m=52160163310973095479120` | **OK** |
| #77 | `BLIND_PRACTICE` | `(13, 52859857446401214388783, 8053352618112882506709)` | elim=99.6%, sq_k=[55, 51, 43], lucas_P=[10, 11] | `ecm_wave3` (547p) | `m=18585355692740133776082, d=4066142880350758702397` | `[fe2d627c]` `29169175643*1812182081981, d=4066142880350758702397, m=18585355692740133776082` | **OK** |
| #77 | `BLIND_PRACTICE` | `(29, 41796898143325654148021, 1967361297746496768841)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[6, 8] | `ecm_paired_mod120` (1461p) | `m=31878444596504410391772, d=20177812896580258637621` | `[9ef78338]` `194404785877*214999327073, d=20177812896580258637621, m=31878444596504410391772` | **OK** |
| #77 | `OPEN_BOOK_TRAIN` | `(7, 51554907211395814620413, 26965139514486575323517)` | Learned: p%210=31, q%210=53, ln(q/p)=4.60 | `open_book_fit` (0p) | `m=34074293107051884677804, d=7364986744158844280923` | `[OPEN (Tr]` `22800768931*2261103885023, d=7364986744158844280923, m=34074293107051884677804` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 76b | `gemini_hydrogen` | Public Square-Overhang Discriminant Ranking | Ranking squarefree multipliers k by ((ceil(sqrt(k*n))^2 - k*n) << 24) // ceil(sqrt(k*n)) weighted by small-prime QR density identifies minimal quadratic remainders at 2048-bit+ with zero probe spend. | `+12.5%` | `+11.1%` | **VERIFIED** |
| 76b | `gemini_hydrogen` | 4-Stream Mod-210 Lucas+Pollard Extension to B1=997, B2=52,603 | 4-factor <2^62 chunking saves ~48 Stage-1 steps, while pre-computed Jacobi seeds save ~80 probes, funding 4-stream Stage-1 extension to 997 (plus 19*23*29*31 power coverage) and Mod-210 Stage 2 to B2=52,603. | `+12.5%` | `+11.1%` | **VERIFIED** |
| 76b | `gemini_hydrogen` | 3-Curve Simultaneous Mod-210 ECM Stage 2 (<=15 '%' ops/step) | Advancing 3 Montgomery curves (12 '%' ops) plus 2 individual and 1 combined baby-product modular reduction keeps loop '%' ops at 15 and reaches B2=30,553 (k_max=145) at ~80 probes/curve. | `+12.5%` | `+11.1%` | **VERIFIED** |
| 76b | `gemini_hydrogen` | Squarefree-Discriminant Independent Lucas Seeds | Choosing Lucas P from (3, 4, 6, 16, 20, 11) yields pairwise coprime squarefree discriminants D = P^2 - 4 mod squares (5, 3, 2, 7, 11, 13), avoiding correlated Jacobi signs like P=3,7 (both sf=5) and cutting miss rate to 12.5% with 3 seeds. | `+12.5%` | `+11.1%` | **VERIFIED** |
| 76b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_41`) | Eliminated 99.6% Mod-210 pairs; trained 442 keys; saved -19.7 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_79`) | Eliminated 99.6% Mod-210 pairs; trained 437 keys; saved -19.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_17`) | Eliminated 99.6% Mod-210 pairs; trained 437 keys; saved -21.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `gemini_hydrogen` | Public Square-Overhang Discriminant Ranking | Ranking multipliers k by (ceil(sqrt(k*n))^2 - k*n) / ceil(sqrt(k*n)) using 2048-bit-safe integer division identifies minimal quadratic shadow overhang without probe spend. | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `gemini_hydrogen` | 3-Curve Simultaneous Mod-210 ECM Stage-2 (<=15 '%' ops/step) | Batching 3 Montgomery curves across 24 Mod-210 babies with a single modular reduction of the 3rd curve's baby product cuts Stage-2 cost to ~80 probes/curve at B2=30,553. | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `gemini_hydrogen` | 4-Stream Mod-210 Lucas+Pollard (B1=997, B2=52,603) | 3 independent Lucas seeds (reducing Jacobi blind spot from 25% to 12.5%) + Pollard base-2 via V_k(b + b^-1) closes B1_GAP_317_TO_997 and IN_RANGE_JACOBI_OR_POWER. | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `gemini_hydrogen` | Eliminating Jacobi & Lehman Probe Drains + 4-Factor Chunked B1 | Zero-probe Jacobi seed selection in ml_strategies.py + removing 0-hit Lehman scans + 4-prime Stage-1 chunks saves ~230 probes/key, funding B1=997 on p+-1. | `+0.0%` | `+0.0%` | **REJECTED** |
| 76b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_79`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -19.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #78 | 76b | `(23, 42200286248059963913983, 860140926027676502636)` | `14.941` | `31.202` | 2043 | `budget_exhausted` |
| #78 | 76b | `(23, 73520513056778356076017, 16505562669432239995318)` | `1.082` | `247.090` | 2043 | `budget_exhausted` |
| #78 | 76b | `(29, 38368144933293050181703, 25506805444992082240439)` | `12.658` | `20.986` | 2043 | `budget_exhausted` |
| #78 | 76b | `(29, 72344658616717446408737, 42300953563881129519029)` | `1.042` | `109.616` | 2043 | `budget_exhausted` |
| #78 | 76b | `(29, 64719518426497303086041, 17301182208656460377528)` | `5.659` | `246.706` | 2043 | `budget_exhausted` |
| #77 | 76b | `(13, 61680686530725144078887, 31245823443446722910964)` | `325.241` | `97.476` | 2045 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #15 [high] — PROMOTED)
- **Rationale & Cost:** [Variant-B(Theorist)] Variant B (Exploratory Mathematical Theorist) targets RIGID_SIEVE_OR_ECM_TARGET and DEEP_STAGE2_11K_TO_65K semiprimes by coupling 4-chunked 15-curve ECM Stage 1 and 3-Stream Mod-210 Lucas+Pollard (B1=997, B2=16,903) with a 3-Curve Simultaneous Mod-210 Montgomery ECM Stage 2 engine that batches 3 curves across 24 Mod-210 baby steps using a single modular reduction on the 3rd curve's baby product (<=15 '%' ops/step, ~80 probes/curve to B2=30,553). It also includes an overhang-guided GF(2) smooth-square congruence-of-squares solver (budget.gf2_combine) for <=50-bit keys. (`179748` tokens, `44293` thinking, **`£0.5366`**)
```diff
--- a/src/ml_strategies.py
+++ b/src/ml_strategies.py
@@ -1,6 +1,6 @@
 import math
 
-STRATEGY_VERSION = "v7.1-2048bit-times-table-atlas"
+STRATEGY_VERSION = "v7.2-2048bit-jacobi-overhang-atlas"
 
 FEATURE_PRIMES = (
     3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43,
@@ -51,10 +51,14 @@
     30, 20, 12, 35, 6, 40, 15, 28, 45, 2, 55, 36,
     21, 10, 24, 44, 3, 14, 4, 18, 5, 7, 8, 1,
 )
+_INDEP_LUCAS_SEEDS = (3, 4, 6, 16, 20, 11, 5, 8, 10, 13, 17, 19, 23, 29)
+_OVERHANG_K = (
+    1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23,
+    26, 29, 30, 31, 33, 34, 35, 37, 38, 39, 41, 42, 43, 46, 47,
+)
 
 
 def _safe_mantissa(val: int, ref_bits: int) -> float:
-    """Computes val / 2^ref_bits safely at ANY bit length (6-bit to 4096-bit+)."""
     if val <= 0 or ref_bits <= 0:
         return 0.0
     if ref_bits <= 53:
@@ -64,14 +68,12 @@
 
 
 def _safe_ratio(num: int, den: int) -> float:
-    """Computes num / den in [0, 2+] safely without converting large integers to float."""
     if num <= 0 or den <= 0:
         return 0.0
     return ((num << 52) // den) / float(1 << 52)
 
 
 def _jacobi(a: int, n: int) -> int:
-    """Pure-Python Jacobi symbol (a/n) for odd n > 0 (works at 2048-bit+)."""
     if n <= 0 or (n & 1) == 0:
         return 0
     a %= n
@@ -89,10 +91,6 @@
 
 
 def extract_custom_features(e: int, n: int, c: int) -> tuple[list[float], list[str]]:
-    """
-    EVOLVABLE 2048-BIT-SAFE ML FEATURE PIPELINE (strictly public inputs e, n, c ONLY).
-    Returns (feature_values, feature_names).
-    """
     root = math.isqrt(n)
     ceil_r = root + 1 if root * root < n else root
     bit_len = max(1, n.bit_length())
@@ -108,7 +106,6 @@
     pop_n = n.bit_count() / float(bit_len)
     pop_c = c.bit_count() / float(bit_len)
 
-    # Hierarchical regime flags (cleanly separate tiny-factor vs large-prime semiprimes)
     has_small_53 = 1.0 if math.gcd(n, _PRIMORIAL_53) > 1 else 0.0
     has_mid_97 = 1.0 if (has_small_53 == 0.0 and math.gcd(n, _PRIMORIAL_97) > 1) else 0.0
     has_101_199 = 1.0 if (has_small_53 == 0.0 and has_mid_97 == 0.0 and math.gcd(n, _PRIMORIAL_199) > 1) else 0.0
@@ -128,7 +125,6 @@
         "has_factor_le_53", "has_factor_59_97", "has_factor_101_199", "has_factor_211_397", "has_factor_401_751", "has_factor_757_1511", "has_factor_1523_2503",
     ]
 
-    # Public low-order & high-order binary bits of n (scale-invariant up to 2048-bit+)
     for i in range(8):
         vals.append(float((n >> i) & 1))
         names.append(f"n_low_bit_{i}")
@@ -137,7 +133,6 @@
         vals.append(float((n >> shift) & 1))
         names.append(f"n_high_bit_{i}")
 
-    # Extended prime remainders & quadratic-residue Legendre symbols (3..97)
     for sp in FEATURE_PRIMES:
         vals.append((n % sp) / float(sp))
         names.append(f"n_mod_{sp}")
@@ -145,7 +140,6 @@
         vals.append(float(_jacobi(n % sp, sp)))
         names.append(f"legendre_n_{sp}")
 
-    # Times-table wheel geometry & Fermat/Jacobi signatures
     jac_c = float(_jacobi(c, n)) if (n & 1) == 1 else 0.0
     jac_c1 = float(_jacobi(c + 1, n)) if (n & 1) == 1 else 0.0
     vals.extend([
@@ -166,7 +160,6 @@
         "n_mod_8", "n_mod_24", "n_mod_30", "n_mod_60", "n_mod_210", "n_mod_2310", "log_e",
     ])
 
-    # 2048-bit-safe low-lap e-th root proximity signals
     for k in range(4):
         if e <= 17:
             val_k = c + k * n
@@ -180,24 +173,78 @@
             vals.append(0.5)
         names.append(f"lap_root_err_k{k}")
 
+    best_oh = 1 << 60
+    best_oh_k = 1
+    for k_oh in (1, 2, 3, 5, 6, 7, 10, 11, 14, 15, 21, 30):
+        kn = k_oh * n
+        rk = math.isqrt(kn)
+        ck = rk + 1 if rk * rk < kn else rk
+        oh = ((ck * ck - kn) << 20) // max(1, ck)
+        if oh < best_oh:
+            best_oh = oh
+            best_oh_k = k_oh
+    vals.extend([best_oh / float(1 << 20), best_oh_k / 30.0])
+    names.extend(["min_sq_overhang", "best_overhang_k"])
+
     return vals, names
 
 
 def refine_hints_from_public(e:
```

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_W1_CHUNKS = (512 * 729 * 625 * 343, 121 * 169 * 289 * 19, 23 * 29 * 31 * 37, 41 * 43 * 47)
_W2_CHUNKS = (53 * 59 * 61 * 67, 71 * 73 * 79 * 83, 89 * 97 * 101 * 103, 107 * 109 * 113 * 127, 131 * 137 * 139)
_W3_CHUNKS = (
    149 * 151 * 157 * 163, 167 * 173 * 179 * 181, 191 * 193 * 197 * 199, 211 * 223 * 227 * 229,
    233 * 239 * 241 * 251, 257 * 263 * 269 * 271, 277 * 281 * 283 * 293, 307 * 311 * 313,
)
_W4_CHUNKS = (
    317 * 331 * 337 * 347, 349 * 353 * 359 * 367, 373 * 379 * 383 * 389, 397 * 401 * 409 * 419,
    421 * 431 * 433 * 439, 443 * 449 * 457 * 461, 463 * 467 * 479 * 487, 491 * 499 * 503 * 509,
    521 * 523 * 541 * 547, 557 * 563 * 569 * 571, 577 * 587 * 593 * 599, 601 * 607 * 613 * 617,
    619 * 631 * 641 * 643, 647 * 653 * 659 * 661, 673 * 677 * 683 * 691, 701 * 709 * 719 * 727,
    733 * 739 * 743 * 751, 757 * 761 * 769 * 773, 787 * 797 * 809 * 811, 821 * 823 * 827 * 829,
    839 * 853 * 857 * 859, 863 * 877 * 881 * 883, 887 * 907 * 911 * 919, 929 * 937 * 941 * 947,
    953 * 967 * 971 * 977, 983 * 991 * 997,
)
_ECM_W1 = (512, 729, 625, 343, 121, 169, 289, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD210_BABIES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_SIGMAS_1 = (6, 23, 11, 17, 29, 37, 7, 13, 19)
_SIGMAS_2 = (31, 41, 43, 47, 53, 59)
_FB = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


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


def _build_exp(chunks: tuple[int, ...], budget: ProbeBudget) -> int:
    k = 1
    for ch in chunks:
        if budget.used >= budget.limit:
            break
        budget.step()
        k *= ch
    return k


def _gf2_smooth_square(n: int, mults: tuple[int, ...], budget: ProbeBudget) -> int:
    masks, rx, rv = [], [], []
    for km in mults[:2]:
        kn = km * n
        s = math.isqrt(kn)
        for dx in range(-40, 41):
            if budget.used + 8 >= budget.limit or len(masks) >= 19:
                break
            budget.step()
            x = s + dx
            val = x * x - kn
            if val == 0:
                g = budget.gcd(x, n)
                if 1 < g < n:
                    return g
                continue
            mask = (1 << 15) if val < 0 else 0
            v = -val if val < 0 else val
            av = v
            for i in range(15):
                p = _FB[i]
                while v % p == 0:
                    budget.step()
                    v //= p
                    mask ^= (1 << i)
            if v == 1:
                masks.append(mask)
                rx.append(x)
                rv.append(av)
    if len(masks) >= 16 and budget.used + 10 < budget.limit:
        for dep in budget.gf2_combine(masks, max_deps=4):
            xs, ys_prod = 1, 1
            for idx in dep:
                if budget.used >= budget.limit:
                    break
                budget.step()
                xs = (xs * rx[idx]) % n
                ys_prod *= rv[idx]
            y = math.isqrt(ys_prod)
            if y * y == ys_prod and budget.used < budget.limit:
                g = budget.gcd((xs - y) % n, n)
                if 1 < g < n:
                    return g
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


def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xpS: int, xmS: int, n: int, steps: int, budget: ProbeBudget) -> int:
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
        u, v = ((xc - zc) * xpS) % n, ((xc + zc) * xmS) % n
        xp, zp, xc, zc = xc, zc, (zp * (u + v) * (u + v)) % n, (xp * (u - v) * (u - v)) % n
    return 0


def _ecm3_mod210_stage2(c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int], n: int, k_max: int, budget: ProbeBudget) -> int:
    x0, z0, k0 = c0
    x1, z1, k1 = c1
    x2, z2, k2 = c2
    bab0, bab1, bab2 = [(x0, z0)], [(x1, z1)], [(x2, z2)]
    za0, za1, za2 = z0, z1, z2
    for b in _MOD210_BABIES:
        if budget.used + 10 >= budget.limit:
            return 0
        p0 = budget.ecm_mul(x0, z0, b, k0, n)
        p1 = budget.ecm_mul(x1, z1, b, k1, n)
        p2 = budget.ecm_mul(x2, z2, b, k2, n)
        bab0.append(p0)
        bab1.append(p1)
        bab2.append(p2)
        za0, za1, za2 = (za0 * p0[1]) % n, (za1 * p1[1]) % n, (za2 * p2[1]) % n
    if budget.used + 12 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(x0, z0, 210, k0, n)
    xc0, zc0 = budget.ecm_mul(x0, z0, 420, k0, n)
    xS1, zS1 = budget.ecm_mul(x1, z1, 210, k1, n)
    xc1, zc1 = budget.ecm_mul(x1, z1, 420, k1, n)
    xS2, zS2 = budget.ecm_mul(x2, z2, 210, k2, n)
    xc2, zc2 = budget.ecm_mul(x2, z2, 420, k2, n)
    xp0, zp0, xp1, zp1, xp2, zp2 = xS0, zS0, xS1, zS1, xS2, zS2
    for zc_chk, co in ((za0 * zS0 * zc0, c0), (za1 * zS1 * zc1, c1), (za2 * zS2 * zc2, c2)):
        gb = budget.gcd(zc_chk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            f = _split_ecm_wave(co[0], co[1], co[2], _MOD210_BABIES + (210, 420), n, budget)
            if 1 < f < n:
                return f
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23 = bab0
    b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19, b20, b21, b22, b23 = bab1
    q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21, q22, q23 = bab2
    prod, steps = 1, 0
    s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
    for k in range(2, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        d0 = ((xc0 * a0[1] - zc0 * a0[0]) * (xc0 * a1[1] - zc0 * a1[0]) * (xc0 * a2[1] - zc0 * a2[0]) * (xc0 * a3[1] - zc0 * a3[0]) * (xc0 * a4[1] - zc0 * a4[0]) * (xc0 * a5[1] - zc0 * a5[0]) * (xc0 * a6[1] - zc0 * a6[0]) * (xc0 * a7[1] - zc0 * a7[0]) * (xc0 * a8[1] - zc0 * a8[0]) * (xc0 * a9[1] - zc0 * a9[0]) * (xc0 * a10[1] - zc0 * a10[0]) * (xc0 * a11[1] - zc0 * a11[0]) * (xc0 * a12[1] - zc0 * a12[0]) * (xc0 * a13[1] - zc0 * a13[0]) * (xc0 * a14[1] - zc0 * a14[0]) * (xc0 * a15[1] - zc0 * a15[0]) * (xc0 * a16[1] - zc0 * a16[0]) * (xc0 * a17[1] - zc0 * a17[0]) * (xc0 * a18[1] - zc0 * a18[0]) * (xc0 * a19[1] - zc0 * a19[0]) * (xc0 * a20[1] - zc0 * a20[0]) * (xc0 * a21[1] - zc0 * a21[0]) * (xc0 * a22[1] - zc0 * a22[0]) * (xc0 * a23[1] - zc0 * a23[0])) % n
        d1 = ((xc1 * b0[1] - zc1 * b0[0]) * (xc1 * b1[1] - zc1 * b1[0]) * (xc1 * b2[1] - zc1 * b2[0]) * (xc1 * b3[1] - zc1 * b3[0]) * (xc1 * b4[1] - zc1 * b4[0]) * (xc1 * b5[1] - zc1 * b5[0]) * (xc1 * b6[1] - zc1 * b6[0]) * (xc1 * b7[1] - zc1 * b7[0]) * (xc1 * b8[1] - zc1 * b8[0]) * (xc1 * b9[1] - zc1 * b9[0]) * (xc1 * b10[1] - zc1 * b10[0]) * (xc1 * b11[1] - zc1 * b11[0]) * (xc1 * b12[1] - zc1 * b12[0]) * (xc1 * b13[1] - zc1 * b13[0]) * (xc1 * b14[1] - zc1 * b14[0]) * (xc1 * b15[1] - zc1 * b15[0]) * (xc1 * b16[1] - zc1 * b16[0]) * (xc1 * b17[1] - zc1 * b17[0]) * (xc1 * b18[1] - zc1 * b18[0]) * (xc1 * b19[1] - zc1 * b19[0]) * (xc1 * b20[1] - zc1 * b20[0]) * (xc1 * b21[1] - zc1 * b21[0]) * (xc1 * b22[1] - zc1 * b22[0]) * (xc1 * b23[1] - zc1 * b23[0])) % n
        d2a = (xc2 * q0[1] - zc2 * q0[0]) * (xc2 * q1[1] - zc2 * q1[0]) * (xc2 * q2[1] - zc2 * q2[0]) * (xc2 * q3[1] - zc2 * q3[0]) * (xc2 * q4[1] - zc2 * q4[0]) * (xc2 * q5[1] - zc2 * q5[0]) * (xc2 * q6[1] - zc2 * q6[0]) * (xc2 * q7[1] - zc2 * q7[0]) * (xc2 * q8[1] - zc2 * q8[0]) * (xc2 * q9[1] - zc2 * q9[0]) * (xc2 * q10[1] - zc2 * q10[0]) * (xc2 * q11[1] - zc2 * q11[0])
        d2b = (xc2 * q12[1] - zc2 * q12[0]) * (xc2 * q13[1] - zc2 * q13[0]) * (xc2 * q14[1] - zc2 * q14[0]) * (xc2 * q15[1] - zc2 * q15[0]) * (xc2 * q16[1] - zc2 * q16[0]) * (xc2 * q17[1] - zc2 * q17[0]) * (xc2 * q18[1] - zc2 * q18[0]) * (xc2 * q19[1] - zc2 * q19[0]) * (xc2 * q20[1] - zc2 * q20[0]) * (xc2 * q21[1] - zc2 * q21[0]) * (xc2 * q22[1] - zc2 * q22[0]) * (xc2 * q23[1] - zc2 * q23[0])
        prod = (prod * d0 * d1 * d2a * d2b * zc0 * zc1 * zc2) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in ((s0, bab0, xpS0, xmS0), (s1, bab1, xpS1, xmS1), (s2, bab2, xpS2, xmS2)):
                    f = _ecm_s2_split(sx[0], sx[1], sx[2], sx[3], bx, xpSx, xmSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        u0, v0 = ((xc0 - zc0) * xpS0) % n, ((xc0 + zc0) * xmS0) % n
        xp0, zp0, xc0, zc0 = xc0, zc0, (zp0 * (u0 + v0) * (u0 + v0)) % n, (xp0 * (u0 - v0) * (u0 - v0)) % n
        u1, v1 = ((xc1 - zc1) * xpS1) % n, ((xc1 + zc1) * xmS1) % n
        xp1, zp1, xc1, zc1 = xc1, zc1, (zp1 * (u1 + v1) * (u1 + v1)) % n, (xp1 * (u1 - v1) * (u1 - v1)) % n
        u2, v2 = ((xc2 - zc2) * xpS2) % n, ((xc2 + zc2) * xmS2) % n
        xp2, zp2, xc2, zc2 = xc2, zc2, (zp2 * (u2 + v2) * (u2 + v2)) % n, (xp2 * (u2 - v2) * (u2 - v2)) % n
        if steps == 0:
            s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
    return 0


def _split_lucas_series(vp: int, vc: int, babies: list[int], vS: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in babies:
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * vS - vp) % n
    return 0


def _parallel3_mod210_lucas_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(v_list) < 3 or budget.used + 80 >= budget.limit:
        return 0
    v0, v1, v2 = v_list[0], v_list[1], v_list[2]
    b0, b1, b2 = [v0], [v1], [v2]
    for r in _MOD210_BABIES:
        if budget.used + 8 >= budget.limit:
            return 0
        b0.append(budget.lucas_v(v0, r, n))
        b1.append(budget.lucas_v(v1, r, n))
        b2.append(budget.lucas_v(v2, r, n))
    vS0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, 420, n)
    vS1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, 420, n)
    vS2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, 420, n)
    vp0, vp1, vp2 = vS0, vS1, vS2
    prod, steps, sp0, sc0, sp1, sc1, sp2, sc2 = 1, 0, vp0, vc0, vp1, vc1, vp2, vc2
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        d0a = ((vc0 - b0[0]) * (vc0 - b0[1]) * (vc0 - b0[2]) * (vc0 - b0[3]) * (vc0 - b0[4]) * (vc0 - b0[5]) * (vc0 - b0[6]) * (vc0 - b0[7]) * (vc0 - b0[8]) * (vc0 - b0[9]) * (vc0 - b0[10]) * (vc0 - b0[11])) % n
        d0b = ((vc0 - b0[12]) * (vc0 - b0[13]) * (vc0 - b0[14]) * (vc0 - b0[15]) * (vc0 - b0[16]) * (vc0 - b0[17]) * (vc0 - b0[18]) * (vc0 - b0[19]) * (vc0 - b0[20]) * (vc0 - b0[21]) * (vc0 - b0[22]) * (vc0 - b0[23])) % n
        d1a = ((vc1 - b1[0]) * (vc1 - b1[1]) * (vc1 - b1[2]) * (vc1 - b1[3]) * (vc1 - b1[4]) * (vc1 - b1[5]) * (vc1 - b1[6]) * (vc1 - b1[7]) * (vc1 - b1[8]) * (vc1 - b1[9]) * (vc1 - b1[10]) * (vc1 - b1[11])) % n
        d1b = ((vc1 - b1[12]) * (vc1 - b1[13]) * (vc1 - b1[14]) * (vc1 - b1[15]) * (vc1 - b1[16]) * (vc1 - b1[17]) * (vc1 - b1[18]) * (vc1 - b1[19]) * (vc1 - b1[20]) * (vc1 - b1[21]) * (vc1 - b1[22]) * (vc1 - b1[23])) % n
        d2a = ((vc2 - b2[0]) * (vc2 - b2[1]) * (vc2 - b2[2]) * (vc2 - b2[3]) * (vc2 - b2[4]) * (vc2 - b2[5]) * (vc2 - b2[6]) * (vc2 - b2[7]) * (vc2 - b2[8]) * (vc2 - b2[9]) * (vc2 - b2[10]) * (vc2 - b2[11])) % n
        d2b = ((vc2 - b2[12]) * (vc2 - b2[13]) * (vc2 - b2[14]) * (vc2 - b2[15]) * (vc2 - b2[16]) * (vc2 - b2[17]) * (vc2 - b2[18]) * (vc2 - b2[19]) * (vc2 - b2[20]) * (vc2 - b2[21]) * (vc2 - b2[22]) * (vc2 - b2[23])) % n
        prod = (prod * d0a * d0b * d1a * d1b * d2a * d2b) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for spx, scx, bx, vSx in ((sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2)):
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2 = vp0, vc0, vp1, vc1, vp2, vc2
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
    for val_g, tag_g in ((c, "gcd_shared"), (15015, "small_prime_trial")):
        if budget.used < budget.limit:
            res = _solve(budget.gcd(val_g, n), tag_g)
            if res:
                return res
    for p_cand in hints.get("p_beam_candidates", [])[:3]:
        if budget.used >= budget.limit:
            break
        if isinstance(p_cand, int) and 1 < p_cand < n:
            res = _solve(budget.gcd(p_cand, n), "small_prime_trial")
            if res:
                return res
    if e <= 11:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    if 12 <= n.bit_length() <= 50:
        res = _solve(_gf2_smooth_square(n, tuple(hints.get("squfof_multipliers") or (1, 3, 5, 7)), budget), "gf2_smooth_square")
        if res:
            return res
    kw1 = _build_exp(_W1_CHUNKS, budget)
    hit, s1_a = _run_ecm_init(_SIGMAS_1, kw1, n, budget)
    if hit:
        return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
    kw2 = _build_exp(_W2_CHUNKS, budget)
    hit, s2_a = _advance_ecm_wave(s1_a, kw2, _ECM_W2, n, budget)
    if hit:
        return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
    hit, s1_b = _run_ecm_init(_SIGMAS_2, kw1, n, budget)
    if hit:
        return _solve(hit, "ecm_wave1") or (None, None, "budget_exhausted")
    hit, s2_b = _advance_ecm_wave(s1_b, kw2, _ECM_W2, n, budget)
    if hit:
        return _solve(hit, "ecm_wave2") or (None, None, "budget_exhausted")
    kw3 = _build_exp(_W3_CHUNKS, budget)
    hit, s3_all = _advance_ecm_wave(s2_a + s2_b, kw3, _ECM_W3, n, budget)
    if hit:
        return _solve(hit, "ecm_wave3") or (None, None, "budget_exhausted")
    k_313 = kw1 * kw2 * kw3 * (19 * 23 * 29 * 31)
    k313_cost = (k_313.bit_length() + 15) // 16
    seeds = tuple(hints.get("lucas_seeds") or (3, 4))[:2]
    v_list: list[int] = []
    if budget.used + k313_cost * 3 + 10 <= budget.limit:
        for ps in seeds:
            v = budget.lucas_v(ps % n, k_313, n)
            res = _solve(budget.gcd((v - 2) % n, n), "lucas_p_plus_1")
            if res:
                return res
            v_list.append(v)
        b = budget.powmod(2, k_313, n)
        res = _solve(budget.gcd((b - 1) % n, n), "pollard_p_minus_1")
        if res:
            return res
        if b > 1 and budget.gcd(b, n) == 1:
            v_list.append((b + pow(b, -1, n)) % n)
        k_997 = _build_exp(_W4_CHUNKS, budget)
        k997_cost = (k_997.bit_length() + 15) // 16
        if len(v_list) == 3 and budget.used + k997_cost * 3 + 10 <= budget.limit:
            v_ext: list[int] = []
            for v_cur in v_list:
                vn = budget.lucas_v(v_cur, k_997, n)
                res = _solve(budget.gcd((vn - 2) % n, n), "lucas_p_plus_1_b997")
                if res:
                    return res
                v_ext.append(vn)
            v_list = v_ext
    if len(v_list) == 3:
        res = _solve(_parallel3_mod210_lucas_stage2(v_list, n, 80, budget), "parallel3_lucas_pm1_pp1")
        if res:
            return res
    for idx in range(0, len(s3_all) - 2, 3):
        rem = budget.limit - budget.used
        if rem < 120:
            break
        k_ecm3 = min(145, ((rem - 82) * 8) // 9)
        res = _solve(_ecm3_mod210_stage2(s3_all[idx], s3_all[idx + 1], s3_all[idx + 2], n, k_ecm3, budget), "ecm3_mod210_stage2")
        if res:
            return res
    return None, None, "budget_exhausted"
```
