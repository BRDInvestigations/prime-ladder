# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`74-bit` RSA** (`n <= 18,889,465,931,478,580,854,783`, ~`23` digits) | **Interactive Decrypt Limit:** `13 char(s) (A-Z/0-9)` OR integer `<= 9,444,732,965,739,290,427,391`
- **Active Stage Blind Score:** `78.1%` accuracy | `1223.8` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `53` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.556, "b2": 0.5, "b3": 0.486, "b4": 0.375, "b5": 0.472, "b6": 0.514, "b7": 0.361, "b8": 0.556, "b9": 0.389, "b10": 0.458, "b11": 0.556, "b12": 0.514, "b13": 0.486}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£1.50`, rem `£1.50`) | Lifetime: **`£2.2795` / `$2.9445`** (cap `£15.00`, rem `£12.72`) | `11` API calls vs `61` £0.00 local cycles | Tokens: `493826` (`249510` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `72` cycles | `8` user tests | `648` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `14473` Mod-210 wheel rules (`19541` hits) | Full archive: `reports/FULL_HISTORY.md`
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
| #58 | **59b** | 72 | -0.421 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `458.5->466.1` | `196 k/s` | Saved | UP! | `{"ecm_wave1": 12, "ecm_stage2_mod60": 19, "ecm_wave3": 15, "ecm_wave2": 18, "lucas_p_plus_1": 2, "pollard_p_minus_1": 3, "ml_cipher_lap_root": 3}` |
| #57 | **58b** | 72 | -0.071 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `424.7->432.4` | `188 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 17, "ecm_wave2": 19, "ecm_wave1": 14, "ecm_wave3": 14, "ml_cipher_lap_root": 2, "lucas_p_plus_1": 5, "pollard_p_minus_1": 1}` |
| #56 | **57b** | 72 | -0.154 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `355.2->363.1` | `212 k/s` | Saved | UP! | `{"ecm_stage2_mod60": 9, "ecm_wave2": 24, "lucas_p_plus_1": 3, "ecm_wave3": 20, "ecm_wave1": 14, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #55 | **56b** | 72 | -0.657 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `425.9->433.9` | `174 k/s` | Saved | UP! | `{"ecm_wave3": 20, "ecm_wave1": 8, "ecm_stage2_mod60": 16, "ecm_wave2": 24, "lucas_p_plus_1": 3, "pollard_p_minus_1": 1}` |
| #54 | **55b** | 72 | -0.222 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `307.2->315.2` | `246 k/s` | Saved | UP! | `{"ecm_wave3": 12, "ecm_wave2": 35, "lucas_p_plus_1": 5, "ecm_stage2_mod60": 8, "ecm_wave1": 12}` |
| #53 | **54b** | 72 | -0.078 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `333.2->341.2` | `206 k/s` | Saved | UP! | `{"ecm_wave1": 16, "ecm_wave2": 23, "ecm_wave3": 22, "ecm_stage2_mod60": 5, "lucas_p_plus_1": 3, "pollard_p_minus_1": 3}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 65 | `(5420986654692508464347, 1386300693347288947669) -> 9603361087*564488474981` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 64 | `(3225387388508528817949, 2096059636786506517597) -> 9194527*350794270168387` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 63 | `(7102567872579916055177, 5821145063364882847466) -> 20042378651*354377491627` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 62 | `(5791418193354147645617, 1898714658127949833943) -> 32659028167*177329777351` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 61 | `(1904727725075122434559, 1236373715337709852456) -> 31453093717*60557722627` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 60 | `(5191508581435794764507, 4390613375425548882808) -> 13095517207*396434023901` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 60 | `(1944765648303745898783, 519012204547823608892) -> 88327*22017793520709929` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 57 | `(2466874673876531056007, 492499852628021328011) -> 4568654347*539956513781` |
| `23` | `29` | `-1` | `(7, 29)` | 96.9% | 56 | `(6306423779770583439683, 5347923037791684316643) -> 5061085087*1246061599709` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 56 | `(9400384574109517346297, 6034948183791048074926) -> 2488205441*3777977661817` |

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
| #72 | `BLIND_FINAL_TEST` | `(23, 6894791756165300265149, 5190026543875745849403)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[23, 28] | `parallel3_lucas_pm1_pp1` (1118p) | `m=5709566353870710863647, d=299773554607871583719` | `[3caf9328]` `52219807697*132034031917, d=299773554607871583719, m=5709566353870710863647` | **OK** |
| #72 | `BLIND_FINAL_TEST` | `(5, 8432464893266450699059, 6537242401303223473453)` | elim=99.8%, sq_k=[91, 55, 51], lucas_P=[11, 14] | `budget_exhausted` (2044p) | `m=None, d=None` | `[07692a3f]` `26214033047*321677510597, d=6745971914334847324333, m=6473670783035602013434` | **MISS** |
| #72 | `BLIND_PRACTICE` | `(3, 8344321893918012457261, 6226808371604431686756)` | elim=99.9%, sq_k=[85, 77, 105], lucas_P=[10, 21] | `ecm_wave1` (152p) | `m=6987409985082711553586, d=5562880409944627415595` | `[4ae0ebaa]` `6524093*1279001064809777, d=5562880409944627415595, m=6987409985082711553586` | **OK** |
| #72 | `BLIND_PRACTICE` | `(11, 8524898980577383848733, 5182867856172465361456)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[10, 12] | `ecm_paired_mod120` (1450p) | `m=973923067799133095048, d=3099963265512925342243` | `[bc373904]` `21567172217*395271985349, d=3099963265512925342243, m=973923067799133095048` | **OK** |
| #72 | `OPEN_BOOK_TRAIN` | `(29, 9328896274382982710389, 1453303461984811874739)` | Learned: p%210=121, q%210=79, ln(q/p)=4.39 | `open_book_fit` (0p) | `m=3199885522984151259525, d=4503605097554364940349` | `[OPEN (Tr]` `10763083711*866749393099, d=4503605097554364940349, m=3199885522984151259525` | **OK** |
| #71 | `BLIND_FINAL_TEST` | `(17, 2410884667574744146909, 2254064261492879248183)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[6, 9] | `parallel3_lucas_pm1_pp1` (1149p) | `m=2059361875975203245482, d=2127251176066550639573` | `[9e33e5e4]` `1767226327*1364219529067, d=2127251176066550639573, m=2059361875975203245482` | **OK** |
| #71 | `BLIND_FINAL_TEST` | `(5, 2965135401584626340773, 1366974217658000086985)` | elim=99.8%, sq_k=[5, 13, 17], lucas_P=[16, 18] | `parallel3_lucas_pm1_pp1` (1161p) | `m=2686775548525251068016, d=1779081240633922043201` | `[1cd99d74]` `5675837047*522413765059, d=1779081240633922043201, m=2686775548525251068016` | **OK** |
| #71 | `BLIND_PRACTICE` | `(7, 3766510086444822102983, 1841033990616329126165)` | elim=99.7%, sq_k=[91, 55, 51], lucas_P=[19, 20] | `ecm_paired_mod120` (1261p) | `m=2755646537155203279150, d=2690364345740403336463` | `[03fbeeb1]` `1565015147*2406692416789, d=2690364345740403336463, m=2755646537155203279150` | **OK** |
| #71 | `BLIND_PRACTICE` | `(23, 3286952587997730958703, 1872623054050530467245)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[18, 19] | `ecm_paired_mod120` (1212p) | `m=2819545097637682254171, d=1857842767048956667295` | `[210cd2f3]` `29158860629*112725686707, d=1857842767048956667295, m=2819545097637682254171` | **OK** |
| #71 | `OPEN_BOOK_TRAIN` | `(17, 3191195673331446183703, 2532893712701085184868)` | Learned: p%210=73, q%210=121, ln(q/p)=5.53 | `open_book_fit` (0p) | `m=1940854150513555341254, d=1314021747470975946233` | `[OPEN (Tr]` `3552162883*898381008541, d=1314021747470975946233, m=1940854150513555341254` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 73b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -21.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 72b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_89`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -23.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 71b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_29`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -23.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 70b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -22.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 69b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_67`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -23.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 68b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved -23.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 67b | `gemini_hydrogen` | High-Power Stage-1 Coverage for Balanced 67-bit Semiprimes | Including (512, 729, 625, 343, 121, 169, 289) in W1 adds only +2 ECM probes/curve while closing Stage-2 wheel blind spots at powers of 2, 3, 5, 7, 11, 13, 17. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `gemini_hydrogen` | Dual-Curve Mod-120 & 3-Way Mod-210 Parallel Giant-Stepping | Packing two Montgomery Mod-120 curves (13 % ops/step) or three Lucas V_k sequences (p-1, p+1 non-res, p+1 res; 10 % ops/step) into one metered loop halves Stage-2 probe overhead and resolves Jacobi-sign blind spots in p+1. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `gemini_hydrogen` | Mod-210 Montgomery & Lucas Stage 2 Wheel Compression | Grouping the 24 half-residues coprime to 210 (1 and primes 11..103) into 6 quartic % n products keeps giant-step loop cost at 11 % ops (ECM) and 8 % ops (Lucas), reaching B2=9,343 in ~74 probes vs Mod-60's B2=3,900 in ~80 probes. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_19`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.0 probes | `+0.0%` | `-1.4%` | **REJECTED** |
| 66b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 65b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #72 | 73b | `(11, 9399781559791155564007, 7478788332132655948587)` | `353.295` | `272.314` | 2037 | `budget_exhausted` |
| #72 | 73b | `(11, 5664997775852391279647, 2975413237323699293670)` | `7.701` | `154.259` | 2038 | `budget_exhausted` |
| #72 | 73b | `(7, 6334036726163617488467, 804554861304708424967)` | `1.553` | `10738.865` | 2039 | `budget_exhausted` |
| #72 | 73b | `(17, 4836444304944042462041, 1055358935901203744803)` | `3.700` | `288.545` | 2043 | `budget_exhausted` |
| #72 | 73b | `(5, 8432464893266450699059, 6537242401303223473453)` | `12.271` | `190.735` | 2044 | `budget_exhausted` |
| #71 | 72b | `(17, 2630098226315134634509, 847438994516674511688)` | `12.539` | `279.394` | 2040 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #11 [high] — PROMOTED)
- **Rationale & Cost:** [Variant-B(Theorist)] Variant B (Out-of-the-Box Wildcard Theorist) introduces two parallel compression architectures: (1) Paired Dual-Curve Mod-120 ECM Stage 2 that advances two independent Montgomery curves per metered budget.step() (13 % ops/iter, ~55 probes per curve to B2=8,459), enabling 18+ full Stage-2 ECM curves within 2,048 probes; and (2) 3-Way Simultaneous Mod-210 Lucas Stage 2 that advances Pollard p-1 and complementary-seed Williams p+1 (Jacobi -1 and +1) together in a single giant-step loop (10 % ops/iter, B2=10,603), paired with an ML-guided Lehman Farey-multiplier micro-scan. (`71482` tokens, `34429` thinking, **`£0.3270`**)
```diff
--- a/src/active_solver.py
+++ b/src/active_solver.py
@@ -3,16 +3,14 @@
 
 _SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
 _SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
-_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
+_ECM_W1 = (512, 729, 625, 343, 121, 169, 289, 19, 23, 29, 31, 37, 41, 43, 47)
 _ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
-_ECM_W3 = (
-    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
-    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
-)
-_SIGMAS_A = (6, 23, 11, 17, 29, 37)
-_SIGMAS_B = (7, 13, 19, 31, 41, 43)
-_SIGMAS_C = (47, 53, 59, 61)
-_CAND_SQUFOF_K = (15, 5, 1, 3, 7, 11, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
+_ECM_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
+_MOD120_BABIES = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59)
+_MOD210_BABIES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
+_SIGMAS_1 = (6, 23, 11, 17, 29, 37, 7, 13, 19)
+_SIGMAS_2 = (31, 41, 43, 47, 53, 59, 61, 67, 71)
+_SIGMAS_3 = (73, 79, 83, 89)
 _QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)
 
 
@@ -73,21 +71,28 @@
     return k
 
 
-def _fermat_mod8(n: int, max_steps: int, budget: ProbeBudget) -> int:
-    a = math.isqrt(n) + 1
-    if (a & 1) != (1 if (n & 3) == 1 else 0):
-        a += 1
-    b2 = a * a - n
-    for _ in range(max_steps):
-        if budget.used >= budget.limit:
-            break
-        budget.step()
-        if (b2 & 63) in _QR64:
-            b = math.isqrt(b2)
-            if b * b == b2 and 1 < a - b < n:
-                return a - b
-        b2 += (a << 2) + 4
-        a += 2
+def _lehman_farey_scan(n: int, hints: dict, budget: ProbeBudget) -> int:
+    mults = tuple(hints.get("lehman_multipliers", [])[:8]) + (1, 2, 3, 6)
+    for k in mults[:10]:
+        if budget.used + 3 >= budget.limit:
+            break
+        budget.step()
+        if not isinstance(k, int) or k <= 0:
+            continue
+        kn4 = (k * n) << 2
+        a = math.isqrt(kn4) + 1
+        for _ in range(3):
+            if budget.used >= budget.limit:
+                break
+            budget.step()
+            b2 = a * a - kn4
+            if (b2 & 63) in _QR64:
+                b = math.isqrt(b2)
+                if b * b == b2:
+                    g = budget.gcd(a - b, n)
+                    if 1 < g < n:
+                        return g
+            a += 1
     return 0
 
 
@@ -152,7 +157,7 @@
     return 0, surv
 
 
-def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xp60: int, xm60: int, n: int, steps: int, budget: ProbeBudget) -> int:
+def _ecm_s2_split(xp: int, zp: int, xc: int, zc: int, babies: list[tuple[int, int]], xpS: int, xmS: int, n: int, steps: int, budget: ProbeBudget) -> int:
     for _ in range(steps):
         if budget.used + 2 >= budget.limit:
             break
@@ -165,235 +170,141 @@
             g = budget.gcd((xc * zb - zc * xb) % n, n)
             if 1 < g < n:
                 return g
-        u = ((xc - zc) * xp60) % n
-        v = ((xc + zc) * xm60) % n
+        u = ((xc - zc) * xpS) % n
+        v = ((xc + zc) * xmS) % n
         xn = (zp * (u + v) * (u + v)) % n
         zn = (xp * (u - v) * (u - v)) % n
         xp, zp, xc, zc = xc, zc, xn, zn
     return 0
 
 
-def _ecm_mod60_stage2(x: int, z: int, a24: int, n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
-    babies: list[tuple[int, int]] = [(x, z)]
-    z_acc = z
-    for b in (7, 11, 13, 17, 19, 23, 29):
-        if budget.used + 4 >= budget.limit:
+def _paired_ecm_mod120_stage2(cA: tuple[int, int, int], cB: tuple[int, int, int], n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
+    xA, zA,
```

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421, 1249792339, 56606581)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_ECM_W1 = (512, 729, 625, 343, 121, 169, 289, 19, 23, 29, 31, 37, 41, 43, 47)
_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_ECM_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD120_BABIES = (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 49, 53, 59)
_MOD210_BABIES = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_SIGMAS_1 = (6, 23, 11, 17, 29, 37, 7, 13, 19)
_SIGMAS_2 = (31, 41, 43, 47, 53, 59, 61, 67, 71)
_SIGMAS_3 = (73, 79, 83, 89)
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


def _lehman_farey_scan(n: int, hints: dict, budget: ProbeBudget) -> int:
    mults = tuple(hints.get("lehman_multipliers", [])[:8]) + (1, 2, 3, 6)
    for k in mults[:10]:
        if budget.used + 3 >= budget.limit:
            break
        budget.step()
        if not isinstance(k, int) or k <= 0:
            continue
        kn4 = (k * n) << 2
        a = math.isqrt(kn4) + 1
        for _ in range(3):
            if budget.used >= budget.limit:
                break
            budget.step()
            b2 = a * a - kn4
            if (b2 & 63) in _QR64:
                b = math.isqrt(b2)
                if b * b == b2:
                    g = budget.gcd(a - b, n)
                    if 1 < g < n:
                        return g
            a += 1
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
        u = ((xc - zc) * xpS) % n
        v = ((xc + zc) * xmS) % n
        xn = (zp * (u + v) * (u + v)) % n
        zn = (xp * (u - v) * (u - v)) % n
        xp, zp, xc, zc = xc, zc, xn, zn
    return 0


def _paired_ecm_mod120_stage2(cA: tuple[int, int, int], cB: tuple[int, int, int], n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
    xA, zA, a24A = cA
    xB, zB, a24B = cB
    babA: list[tuple[int, int]] = [(xA, zA)]
    babB: list[tuple[int, int]] = [(xB, zB)]
    zaccA, zaccB = zA, zB
    for b in _MOD120_BABIES:
        if budget.used + 6 >= budget.limit:
            return 0
        xa, za = budget.ecm_mul(xA, zA, b, a24A, n)
        xb, zb = budget.ecm_mul(xB, zB, b, a24B, n)
        babA.append((xa, za))
        babB.append((xb, zb))
        zaccA = (zaccA * za) % n
        zaccB = (zaccB * zb) % n
    if budget.used + 10 >= budget.limit:
        return 0
    xSA, zSA = budget.ecm_mul(xA, zA, 120, a24A, n)
    xpA, zpA = budget.ecm_mul(xA, zA, (k_start - 1) * 120, a24A, n)
    xcA, zcA = budget.ecm_mul(xA, zA, k_start * 120, a24A, n)
    xSB, zSB = budget.ecm_mul(xB, zB, 120, a24B, n)
    xpB, zpB = budget.ecm_mul(xB, zB, (k_start - 1) * 120, a24B, n)
    xcB, zcB = budget.ecm_mul(xB, zB, k_start * 120, a24B, n)
    for za_chk, c_orig in ((zaccA * zSA * zpA, cA), (zaccB * zSB * zpB, cB)):
        gb = budget.gcd(za_chk % n, n)
        if 1 < gb < n:
            return gb
        if gb == n:
            f = _split_ecm_wave(c_orig[0], c_orig[1], c_orig[2], _MOD120_BABIES + (120,), n, budget)
            if 1 < f < n:
                return f
    xpSA, xmSA = (xSA + zSA) % n, (xSA - zSA) % n
    xpSB, xmSB = (xSB + zSB) % n, (xSB - zSB) % n
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15 = babA
    b0, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15 = babB
    prod, steps = 1, 0
    sA = (xpA, zpA, xcA, zcA)
    sB = (xpB, zpB, xcB, zcB)
    for k in range(k_start, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        dA1 = ((xcA * a0[1] - zcA * a0[0]) * (xcA * a1[1] - zcA * a1[0]) * (xcA * a2[1] - zcA * a2[0]) * (xcA * a3[1] - zcA * a3[0]) * (xcA * a4[1] - zcA * a4[0]) * (xcA * a5[1] - zcA * a5[0]) * (xcA * a6[1] - zcA * a6[0]) * (xcA * a7[1] - zcA * a7[0])) % n
        dA2 = ((xcA * a8[1] - zcA * a8[0]) * (xcA * a9[1] - zcA * a9[0]) * (xcA * a10[1] - zcA * a10[0]) * (xcA * a11[1] - zcA * a11[0]) * (xcA * a12[1] - zcA * a12[0]) * (xcA * a13[1] - zcA * a13[0]) * (xcA * a14[1] - zcA * a14[0]) * (xcA * a15[1] - zcA * a15[0])) % n
        dB1 = ((xcB * b0[1] - zcB * b0[0]) * (xcB * b1[1] - zcB * b1[0]) * (xcB * b2[1] - zcB * b2[0]) * (xcB * b3[1] - zcB * b3[0]) * (xcB * b4[1] - zcB * b4[0]) * (xcB * b5[1] - zcB * b5[0]) * (xcB * b6[1] - zcB * b6[0]) * (xcB * b7[1] - zcB * b7[0])) % n
        dB2 = ((xcB * b8[1] - zcB * b8[0]) * (xcB * b9[1] - zcB * b9[0]) * (xcB * b10[1] - zcB * b10[0]) * (xcB * b11[1] - zcB * b11[0]) * (xcB * b12[1] - zcB * b12[0]) * (xcB * b13[1] - zcB * b13[0]) * (xcB * b14[1] - zcB * b14[0]) * (xcB * b15[1] - zcB * b15[0])) % n
        prod = (prod * dA1 * dA2 * dB1 * dB2 * zcA * zcB) % n
        steps += 1
        if (steps & 7) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                fA = _ecm_s2_split(sA[0], sA[1], sA[2], sA[3], babA, xpSA, xmSA, n, steps, budget)
                if 1 < fA < n:
                    return fA
                return _ecm_s2_split(sB[0], sB[1], sB[2], sB[3], babB, xpSB, xmSB, n, steps, budget)
            prod, steps = 1, 0
        uA, vA = ((xcA - zcA) * xpSA) % n, ((xcA + zcA) * xmSA) % n
        xnA, znA = (zpA * (uA + vA) * (uA + vA)) % n, (xpA * (uA - vA) * (uA - vA)) % n
        xpA, zpA, xcA, zcA = xcA, zcA, xnA, znA
        uB, vB = ((xcB - zcB) * xpSB) % n, ((xcB + zcB) * xmSB) % n
        xnB, znB = (zpB * (uB + vB) * (uB + vB)) % n, (xpB * (uB - vB) * (uB - vB)) % n
        xpB, zpB, xcB, zcB = xcB, zcB, xnB, znB
        if steps == 0:
            sA = (xpA, zpA, xcA, zcA)
            sB = (xpB, zpB, xcB, zcB)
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


def _parallel3_mod210_lucas_stage2(v_list: list[int], n: int, k_start: int, k_max: int, budget: ProbeBudget) -> int:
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
    vS0, vp0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, (k_start - 1) * 210, n), budget.lucas_v(v0, k_start * 210, n)
    vS1, vp1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, (k_start - 1) * 210, n), budget.lucas_v(v1, k_start * 210, n)
    vS2, vp2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, (k_start - 1) * 210, n), budget.lucas_v(v2, k_start * 210, n)
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2 = vp0, vc0, vp1, vc1, vp2, vc2
    for k in range(k_start, k_max + 1):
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
    if e <= 11:
        for k in hints.get("cand_laps", [0])[:3]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"
    res = _solve(_lehman_farey_scan(n, hints, budget), "ml_lehman_farey")
    if res:
        return res
    kw1 = _build_exp(_ECM_W1, budget)
    hit, s1_a = _run_ecm_init(_SIGMAS_1, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    kw2 = _build_exp(_ECM_W2, budget)
    hit, s2_a = _advance_ecm_wave(s1_a, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, s1_b = _run_ecm_init(_SIGMAS_2, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, s2_b = _advance_ecm_wave(s1_b, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    kw3 = _build_exp(_ECM_W3, budget)
    hit, s3_all = _advance_ecm_wave(s2_a + s2_b, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    k_s1 = kw1 * kw2 * kw3
    k_cost = (k_s1.bit_length() + 15) // 16
    s_neg, s_pos = 0, 0
    for cand_s in ((c % 97) + 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if budget.used + 20 >= budget.limit or (s_neg and s_pos):
            break
        budget.step()
        d_jac = cand_s * cand_s - 4
        j = _jacobi(d_jac, n, budget)
        if j == 0:
            res = _solve(budget.gcd(d_jac, n), "lucas_p_plus_1")
            if res:
                return res
        elif j == -1 and s_neg == 0:
            s_neg = cand_s
        elif j == 1 and s_pos == 0:
            s_pos = cand_s
    v_list: list[int] = []
    if budget.used + k_cost * 3 + 10 <= budget.limit:
        for p_seed in (s_neg or 5, s_pos or 7):
            v = budget.lucas_v(p_seed % n, k_s1, n)
            g = budget.gcd((v - 2) % n, n)
            res = _solve(g, "lucas_p_plus_1")
            if res:
                return res
            if g == 1:
                v_list.append(v)
        b = budget.powmod(2, k_s1, n)
        g = budget.gcd((b - 1) % n, n)
        res = _solve(g, "pollard_p_minus_1")
        if res:
            return res
        if g == 1 and b > 1 and budget.gcd(b, n) == 1:
            v_list.append((b + pow(b, -1, n)) % n)
    if len(v_list) == 3:
        res = _solve(_parallel3_mod210_lucas_stage2(v_list, n, 2, 50, budget), "parallel3_lucas_pm1_pp1")
        if res:
            return res
    for idx in range(0, len(s3_all) - 1, 2):
        if budget.used + 112 >= budget.limit:
            break
        res = _solve(_paired_ecm_mod120_stage2(s3_all[idx], s3_all[idx + 1], n, 3, 70, budget), "ecm_paired_mod120")
        if res:
            return res
    hit, s1_c = _run_ecm_init(_SIGMAS_3, kw1, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave1")
        if res:
            return res
    hit, s2_c = _advance_ecm_wave(s1_c, kw2, _ECM_W2, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave2")
        if res:
            return res
    hit, s3_c = _advance_ecm_wave(s2_c, kw3, _ECM_W3, n, budget)
    if hit:
        res = _solve(hit, "ecm_wave3")
        if res:
            return res
    for idx in range(0, len(s3_c) - 1, 2):
        if budget.used + 95 >= budget.limit:
            break
        res = _solve(_paired_ecm_mod120_stage2(s3_c[idx], s3_c[idx + 1], n, 3, 55, budget), "ecm_paired_mod120")
        if res:
            return res
    return None, None, "budget_exhausted"
```
