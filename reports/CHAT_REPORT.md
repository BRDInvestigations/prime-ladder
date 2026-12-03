# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`81-bit` RSA** (`n <= 2,417,851,639,229,258,349,412,351`, ~`25` digits) | **Interactive Decrypt Limit:** `14 char(s) (A-Z/0-9)` OR integer `<= 1,208,925,819,614,629,174,706,175`
- **Active Stage Blind Score:** `87.5%` accuracy | `1230.5` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `40` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.528, "b2": 0.5, "b3": 0.431, "b4": 0.5, "b5": 0.569, "b6": 0.5, "b7": 0.514, "b8": 0.5, "b9": 0.444, "b10": 0.5, "b11": 0.486, "b12": 0.486, "b13": 0.5}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `16` API calls vs `78` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `94` cycles | `8` user tests | `2232` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `18648` Mod-210 wheel rules (`29195` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#5` | arch=`L630x4 / E420` | order=`vanguard_first` | `b1_ch=32` | `lk=140` | `w3=8` | extra_b=`2` | `stall=2`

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
| #94 | **81b** | 72 | -0.127 | 99.7% | 81.9% | **87.5%** | `+5.6%` | `1356.6->1230.5` | `40 k/s` | Saved | - | `{"ecm6_mod420_stage2": 39, "ecm_wave3": 4, "ecm_s1_fused": 2, "lucas_mod630_stage2": 12, "budget_exhausted": 9, "ecm_wave1": 2, "lucas_b1": 1, "ecm_wave2": 2, "ml_cipher_lap_root": 1}` |
| #93 | **81b** | 72 | -0.087 | 99.6% | 84.7% | **86.1%** | `+1.4%` | `1205.7->1122.2` | `45 k/s` | Saved | - | `{"ecm6_mod420_stage2": 37, "lucas_mod630_stage2": 12, "budget_exhausted": 10, "ecm_wave2": 4, "lucas_b1": 3, "ecm_wave1": 2, "ecm_wave3": 2, "ml_cipher_lap_root": 2}` |
| #92 | **81b** | 72 | -0.294 | 99.6% | 83.3% | **86.1%** | `+2.8%` | `1258.1->1158.9` | `45 k/s` | Saved | - | `{"ecm6_mod420_stage2": 35, "lucas_mod630_stage2": 13, "ecm_s1_fused": 3, "ecm_wave3": 4, "budget_exhausted": 10, "lucas_b1": 3, "ecm_wave2": 3, "ecm_wave1": 1}` |
| #91 | **81b** | 72 | -0.210 | 99.6% | 84.7% | **80.6%** | `-4.2%` | `1199.9->1219.7` | `36 k/s` | Saved | - | `{"ecm5_mod210_stage2": 32, "budget_exhausted": 14, "parallel5_lucas_pm1_pp1": 14, "ecm_wave2": 1, "ecm_wave3": 4, "lucas5_b1": 5, "ecm_wave1": 1, "ml_cipher_lap_root": 1}` |
| #90 | **81b** | 72 | -0.576 | 99.6% | 81.9% | **88.9%** | `+6.9%` | `1214.1->1194.5` | `54 k/s` | Saved | - | `{"budget_exhausted": 8, "ecm_wave3": 5, "parallel5_lucas_pm1_pp1": 13, "lucas5_b1": 4, "ecm5_mod210_stage2": 38, "ecm_wave1": 3, "ecm_wave2": 1}` |
| #89 | **81b** | 72 | -0.031 | 99.6% | 70.8% | **77.8%** | `+6.9%` | `1413.3->1320.3` | `36 k/s` | Saved | - | `{"parallel5_lucas_pm1_pp1": 10, "budget_exhausted": 16, "ecm5_mod210_stage2": 36, "ecm_wave3": 3, "ecm_wave2": 2, "ml_cipher_lap_root": 1, "lucas5_b1": 2, "ecm_wave1": 2}` |
| #88 | **81b** | 72 | -0.348 | 99.6% | 84.7% | **80.6%** | `-4.2%` | `1199.9->1219.7` | `40 k/s` | Saved | - | `{"ecm5_mod210_stage2": 32, "budget_exhausted": 14, "parallel5_lucas_pm1_pp1": 14, "ecm_wave2": 1, "ecm_wave3": 4, "lucas5_b1": 5, "ecm_wave1": 1, "ml_cipher_lap_root": 1}` |
| #87 | **80b** | 72 | -0.095 | 99.6% | 80.6% | **90.3%** | `+9.7%` | `1253.6->1217.5` | `45 k/s` | Saved | UP! | `{"ecm5_mod210_stage2": 36, "parallel5_lucas_pm1_pp1": 15, "budget_exhausted": 7, "ecm_wave2": 1, "lucas5_b1": 5, "ecm_wave3": 6, "ecm_wave1": 1, "ml_cipher_lap_root": 1}` |
| #86 | **80b** | 72 | -0.301 | 99.6% | 77.8% | **86.1%** | `+8.3%` | `1263.3->1233.9` | `45 k/s` | Saved | - | `{"ecm5_mod210_stage2": 36, "parallel5_lucas_pm1_pp1": 13, "budget_exhausted": 10, "ecm_wave3": 5, "ecm_wave1": 1, "ecm_wave2": 4, "lucas5_b1": 3}` |
| #85 | **79b** | 72 | -0.078 | 99.6% | 88.9% | **90.3%** | `+1.4%` | `1124.1->1156.6` | `49 k/s` | Saved | UP! | `{"ecm5_mod210_stage2": 36, "parallel5_lucas_pm1_pp1": 15, "lucas5_b1": 6, "budget_exhausted": 7, "ecm_wave1": 2, "ecm_wave2": 1, "ecm_wave3": 4, "ml_cipher_lap_root": 1}` |
| #84 | **79b** | 72 | -0.078 | 99.6% | 88.9% | **88.9%** | `+0.0%` | `1094.0->1091.4` | `54 k/s` | Saved | - | `{"budget_exhausted": 8, "ecm5_mod210_stage2": 37, "parallel5_lucas_pm1_pp1": 12, "ecm_wave2": 6, "lucas5_b997": 4, "ecm_wave1": 2, "ecm_wave3": 2, "ml_cipher_lap_root": 1}` |
| #83 | **78b** | 72 | -0.180 | 99.6% | 88.9% | **90.3%** | `+1.4%` | `1043.5->1026.7` | `64 k/s` | Saved | UP! | `{"ecm_wave3": 4, "parallel5_lucas_pm1_pp1": 15, "budget_exhausted": 7, "ecm_wave2": 7, "ecm5_mod210_stage2": 33, "lucas5_b997": 3, "ecm_wave1": 2, "ml_cipher_lap_root": 1}` |
| #82 | **78b** | 72 | -0.702 | 99.6% | 87.5% | **86.1%** | `-1.4%` | `1371.0->1370.1` | `38 k/s` | Saved | - | `{"parallel4_lucas_pm1_pp1": 13, "ecm_wave3_b461": 6, "ecm4_mod210_stage2": 30, "ecm_wave1": 2, "lucas_p_plus_1": 1, "ml_cipher_lap_root": 2, "ecm_wave2": 2, "budget_exhausted": 10, "lucas4_b1223": 2, "ecm_wave3": 4}` |
| #81 | **77b** | 72 | -0.336 | 99.6% | 93.1% | **93.1%** | `+0.0%` | `1219.4->1215.2` | `40 k/s` | Saved | UP! | `{"ecm_wave3": 6, "ecm4_mod210_stage2": 33, "budget_exhausted": 5, "ml_cipher_lap_root": 3, "ecm_wave3_b461": 8, "ecm_wave2": 7, "parallel4_lucas_pm1_pp1": 5, "ecm_wave1": 2, "lucas4_b1223": 3}` |
| #80 | **76b** | 72 | -0.210 | 99.6% | 95.8% | **97.2%** | `+1.4%` | `1254.1->1245.3` | `43 k/s` | Saved | UP! | `{"ecm_wave3_b461": 5, "ecm4_mod210_stage2": 33, "ecm_wave3": 10, "parallel4_lucas_pm1_pp1": 13, "ecm_wave2": 7, "lucas4_b1223": 1, "budget_exhausted": 2, "ecm_wave1": 1}` |
| #79 | **76b** | 72 | -0.094 | 99.6% | 87.5% | **86.1%** | `-1.4%` | `1123.8->1139.8` | `56 k/s` | Yes | - | `{"budget_exhausted": 10, "ecm_wave2": 6, "ecm_wave3": 12, "ecm3_mod210_stage2": 28, "parallel3_lucas_pm1_pp1": 11, "ecm_wave1": 5}` |
| #78 | **76b** | 72 | -0.269 | 99.6% | 77.8% | **88.9%** | `+11.1%` | `1370.4->1266.4` | `41 k/s` | Yes | - | `{"parallel3_lucas_pm1_pp1": 12, "ecm_wave2": 2, "ecm_wave1": 5, "ecm_wave3": 7, "ecm3_mod210_stage2": 34, "budget_exhausted": 8, "lucas_p_plus_1_b997": 3, "lucas_p_plus_1": 1}` |
| #77 | **76b** | 72 | -0.400 | 99.6% | 79.2% | **79.2%** | `+0.0%` | `1327.0->1346.0` | `51 k/s` | Yes | - | `{"ecm_wave3": 9, "budget_exhausted": 15, "ecm_paired_mod120": 33, "ecm_wave2": 7, "parallel3_lucas_pm1_pp1": 6, "ml_cipher_lap_root": 2}` |
| #76 | **76b** | 72 | -0.275 | 99.6% | 84.7% | **84.7%** | `+0.0%` | `1146.7->1167.7` | `95 k/s` | Yes | - | `{"ecm_paired_mod120": 31, "parallel3_lucas_pm1_pp1": 6, "budget_exhausted": 11, "ecm_wave1": 5, "ecm_wave2": 9, "ecm_wave3": 9, "ml_cipher_lap_root": 1}` |
| #75 | **76b** | 72 | -0.498 | 99.6% | 79.2% | **79.2%** | `+0.0%` | `1327.0->1346.0` | `60 k/s` | Yes | - | `{"ecm_wave3": 9, "budget_exhausted": 15, "ecm_paired_mod120": 33, "ecm_wave2": 7, "parallel3_lucas_pm1_pp1": 6, "ml_cipher_lap_root": 2}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 79 | `(2411203512646063934628437, 1722933618719979502850511) -> 102962148281*23418348906877` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 79 | `(1414684686382579420307839, 863837889014116003903315) -> 43890004777*32232502447207` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 78 | `(2263000688286087872273387, 521630965673630607924106) -> 57581878447*39300570758021` |
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 76 | `(1684087892412974300947997, 249300989760430763485916) -> 87746165797*19192723432601` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 75 | `(1421577022805674227781429, 1200143538882883532125799) -> 203661043507*6980112633847` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 73 | `(1266122369148594615691699, 721031726233235938138854) -> 1063311669307*1190734951657` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 72 | `(1941684822769543624021577, 1886488736546906310058553) -> 208957456957*9292249489661` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 71 | `(2180882023016296998705617, 1955912633959908024325763) -> 668180537467*3263911324451` |
| `23` | `29` | `-1` | `(7, 29)` | 96.9% | 71 | `(2024278375571301029799293, 888988588226135832850791) -> 2259967*895711475243355779` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 71 | `(1339847731555309587272573, 128683445898457064041603) -> 31593373507*42409137829439` |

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
| #94 | `BLIND_FINAL_TEST` | `(11, 1265498623065070289264101, 423431102516526287191737)` | elim=99.7%, sq_k=[85, 13, 34], lucas_P=[5, 6] | `ecm_wave3` (211p) | `m=259706857451471603988553, d=460181287430422306034099` | `[33c4a2e4]` `15314983*82631408932355347, d=460181287430422306034099, m=259706857451471603988553` | **OK** |
| #94 | `BLIND_FINAL_TEST` | `(23, 1537026993885797287759349, 1331946900108469935771265)` | elim=99.6%, sq_k=[55, 15, 33], lucas_P=[4, 5] | `ecm6_mod420_stage2` (1492p) | `m=829553161739069775990445, d=334136303009287784110187` | `[2108b237]` `35713446271*43037767406219, d=334136303009287784110187, m=829553161739069775990445` | **OK** |
| #94 | `BLIND_PRACTICE` | `(11, 2358027448885197809981839, 193985282122678392165617)` | elim=99.6%, sq_k=[7, 23, 10], lucas_P=[4, 9] | `ecm6_mod420_stage2` (1458p) | `m=1202025538675789652966329, d=1071830658575300410213691` | `[24ed2909]` `121451043541*19415456468179, d=1071830658575300410213691, m=1202025538675789652966329` | **OK** |
| #94 | `BLIND_PRACTICE` | `(13, 2107056997739144434934669, 1747912668936585765843751)` | elim=99.6%, sq_k=[14, 41, 21], lucas_P=[4, 6] | `ecm6_mod420_stage2` (1933p) | `m=356930829266172719740327, d=1782894382698644125661317` | `[9c3fe9b5]` `549634379741*3833561137009, d=1782894382698644125661317, m=356930829266172719740327` | **OK** |
| #94 | `OPEN_BOOK_TRAIN` | `(29, 2138977550643605677458989, 1860843095658760497812773)` | Learned: p%210=19, q%210=131, ln(q/p)=7.84 | `open_book_fit` (0p) | `m=588099666583364676024352, d=221273539714131346352309` | `[OPEN (Tr]` `29046297229*73640283089441, d=221273539714131346352309, m=588099666583364676024352` | **OK** |
| #93 | `BLIND_FINAL_TEST` | `(23, 1347076316575671372519791, 371298020862329089059057)` | elim=99.6%, sq_k=[21, 91, 65], lucas_P=[5, 9] | `ecm6_mod420_stage2` (1458p) | `m=1158410280593476962057401, d=117137071006306523604215` | `[44776a88]` `511193921213*2635157150107, d=117137071006306523604215, m=1158410280593476962057401` | **OK** |
| #93 | `BLIND_FINAL_TEST` | `(7, 1495002329633262363659591, 904829251920188419968815)` | elim=99.7%, sq_k=[3, 13, 31], lucas_P=[27, 29] | `ecm6_mod420_stage2` (1110p) | `m=616134498734873028110027, d=854287045500680876957143` | `[479710e2]` `218163627091*6852665357501, d=854287045500680876957143, m=616134498734873028110027` | **OK** |
| #93 | `BLIND_PRACTICE` | `(29, 1461729665482876175645141, 550264721580589243239055)` | elim=99.6%, sq_k=[105, 41, 2], lucas_P=[4, 5] | `budget_exhausted` (1984p) | `m=None, d=None` | `[73067492]` `832215977591*1756430668051, d=1159302838139538385068569, m=384484349557211997836120` | **MISS** |
| #93 | `BLIND_PRACTICE` | `(13, 1288848036577975425552859, 698810220451507798347435)` | elim=99.6%, sq_k=[70, 85, 11], lucas_P=[4, 5] | `budget_exhausted` (1984p) | `m=None, d=None` | `[a8912d6b]` `56003017393*23013903474763, d=693995096606487587186533, m=802098412788421688235550` | **MISS** |
| #93 | `OPEN_BOOK_TRAIN` | `(17, 1997363916015921704931847, 1268098556552214996880667)` | Learned: p%210=131, q%210=137, ln(q/p)=3.00 | `open_book_fit` (0p) | `m=402845736464044126376836, d=1644887930831160372628353` | `[OPEN (Tr]` `315015665501*6340522503347, d=1644887930831160372628353, m=402845736464044126376836` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_53`) | Eliminated 99.7% Mod-210 pairs; trained 457 keys; saved 126.2 probes | `+4.2%` | `+5.6%` | **VERIFIED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_67`) | Eliminated 99.6% Mod-210 pairs; trained 452 keys; saved 83.4 probes | `+4.2%` | `+1.4%` | **VERIFIED** |
| 81b | `python_local_evo` | Auto-Genome Gen#5: FullW3_18ECM420_Balanced | HoF 80.0%->80.0% | L630x4/E420, b1=32, lk=140, w3=8 | `+5.6%` | `+2.8%` | **VERIFIED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 447 keys; saved 1.9 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_89`) | Eliminated 99.6% Mod-210 pairs; trained 442 keys; saved -19.7 probes | `+9.7%` | `-4.2%` | **REJECTED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_210`) | Eliminated 99.6% Mod-210 pairs; trained 442 keys; saved 19.5 probes | `-1.4%` | `+6.9%` | **VERIFIED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_37`) | Eliminated 99.6% Mod-210 pairs; trained 437 keys; saved 93.0 probes | `-6.9%` | `+6.9%` | **VERIFIED** |
| 81b | `python_local_evo` | Auto-Genome Gen#3: Wildcard(b1=26,w3=8) | phase=vanguard_first, b1_ch=26, lk=195, w3=8 | `+9.7%` | `-4.2%` | **VERIFIED** |
| 81b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_53`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -37.3 probes | `+5.6%` | `-5.6%` | **REJECTED** |
| 80b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_210`) | Eliminated 99.6% Mod-210 pairs; trained 437 keys; saved 36.1 probes | `+2.8%` | `+9.7%` | **VERIFIED** |
| 80b | `python_local_evo` | Auto-Genome Gen#2: UCB1_Sigma_Refresh | phase=vanguard_first, b1_ch=30, lk=215, w3=8 | `+4.2%` | `+8.3%` | **VERIFIED** |
| 80b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 11.5 probes | `+1.4%` | `+8.3%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #94 | 81b | `(7, 1227611112688831423040017, 1114499419985982633577737)` | `1.883` | `23.485` | 1984 | `budget_exhausted` |
| #94 | 81b | `(5, 1983622979565150318577547, 1431707774798820578818370)` | `10.100` | `4978.436` | 1984 | `budget_exhausted` |
| #94 | 81b | `(3, 1978458638326406722175143, 918065613885791667204405)` | `7.196` | `1259001.127` | 1984 | `budget_exhausted` |
| #94 | 81b | `(29, 1231176128104302856731019, 574386491574360189267974)` | `882.584` | `96.521` | 1984 | `budget_exhausted` |
| #94 | 81b | `(23, 1857509148277645594622453, 166110600640359630869039)` | `368.669` | `2241.545` | 1984 | `budget_exhausted` |
| #93 | 81b | `(257, 2200427265735995281712491, 2109321057693848036009097)` | `148.448` | `35.991` | 2048 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #16 [high] — KEPT CURRENT)
- **Rationale & Cost:** Guard caught: API request failed: Background long-decode timed out after 600s. (`0` tokens, `0` thinking, **`£0.0000`**)

## 8. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget

_SMALL_CHUNKS = (15015, 6678671, 162490421)
_SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
_W1_CHUNKS = (1024 * 729 * 625 * 343, 121 * 169 * 289 * 361, 23 * 29 * 31 * 37, 41 * 43 * 47)
_W2_CHUNKS = (53 * 59 * 61 * 67, 71 * 73 * 79 * 83, 89 * 97 * 101 * 103, 107 * 109 * 113 * 127, 131 * 137 * 139)
_W3_CHUNKS = (
    149 * 151 * 157 * 163, 167 * 173 * 179 * 181, 191 * 193 * 197 * 199, 211 * 223 * 227 * 229,
    233 * 239 * 241 * 251, 257 * 263 * 269 * 271, 277 * 281 * 283 * 293, 307 * 311 * 313,
)
_W4_EXT_CHUNKS = (
    317 * 331 * 337 * 347, 349 * 353 * 359 * 367, 373 * 379 * 383 * 389, 397 * 401 * 409 * 419,
    421 * 431 * 433 * 439, 443 * 449 * 457 * 461, 463 * 467 * 479 * 487, 491 * 499 * 503 * 509,
    521 * 523 * 541 * 547, 557 * 563 * 569 * 571, 577 * 587 * 593 * 599, 601 * 607 * 613 * 617,
    619 * 631 * 641 * 643, 647 * 653 * 659 * 661, 673 * 677 * 683 * 691, 701 * 709 * 719 * 727,
    733 * 739 * 743 * 751, 757 * 761 * 769 * 773, 787 * 797 * 809 * 811, 821 * 823 * 827 * 829,
    839 * 853 * 857 * 859, 863 * 877 * 881 * 883, 887 * 907 * 911 * 919, 929 * 937 * 941 * 947,
    953 * 967 * 971 * 977, 983 * 991 * 997 * 1009, 1013 * 1019 * 1021 * 1031, 1033 * 1039 * 1049 * 1051,
    1061 * 1063 * 1069 * 1087, 1091 * 1093 * 1097 * 1103, 1109 * 1117 * 1123 * 1129, 1151 * 1153 * 1163 * 1171,
    1181 * 1187 * 1193 * 1201, 1213 * 1217 * 1223 * 1229, 1231 * 1237 * 1249 * 1259, 1277 * 1279 * 1283 * 1289,
    1291 * 1297 * 1301 * 1303, 1307 * 1319 * 1321 * 1327, 1361 * 1367 * 1373 * 1381, 1399 * 1409 * 1423 * 1427,
    1429 * 1433 * 1439 * 1447, 1451 * 1453 * 1459 * 1471, 1481 * 1483 * 1487 * 1489, 1493 * 1499 * 1511 * 1523,
    1531 * 1543 * 1549 * 1553, 1559 * 1567 * 1571 * 1579, 1583 * 1597 * 1601 * 1607, 1609 * 1613 * 1619 * 1621,
    1627 * 1637 * 1657 * 1663,
)
_P_W1 = (1024, 729, 625, 343, 121, 169, 289, 361, 23, 29, 31, 37, 41, 43, 47)
_P_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
_P_W3 = (149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313)
_MOD210_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103)
_MOD420_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 121, 127, 131, 137, 139, 143, 149, 151, 157, 163, 167, 169, 173, 179, 181, 187, 191, 193, 197, 199, 209)
_MOD630_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 121, 127, 131, 137, 139, 143, 149, 151, 157, 163, 167, 169, 173, 179, 181, 187, 191, 193, 197, 199, 209, 211, 221, 223, 227, 229, 233, 239, 241, 247, 251, 253, 257, 263, 269, 271, 277, 281, 283, 289, 293, 299, 307, 311, 313)
_MOD30_OFFS = (1, 7, 11, 13, 17, 19, 23, 29)
_T16_CURVES = ((83521, 57600, 18, 1), (62742241, 38937600, 32, 9))
_DEF_VANGUARD = (6, 23, 11, 17)
_DEF_BATCH_B = (29, 37, 7, 13, 19, 31)
_DEF_BATCH_C = (41, 43, 47, 53, 59, 61)
_DEF_BATCH_D = (67, 71, 73, 79, 83, 89)


def _pxz24(x: int, z: int, b: list[tuple[int, int]], n: int) -> int:
    p0 = ((x * b[0][1] - z * b[0][0]) * (x * b[1][1] - z * b[1][0]) * (x * b[2][1] - z * b[2][0]) * (x * b[3][1] - z * b[3][0]) * (x * b[4][1] - z * b[4][0]) * (x * b[5][1] - z * b[5][0]) * (x * b[6][1] - z * b[6][0]) * (x * b[7][1] - z * b[7][0]) * (x * b[8][1] - z * b[8][0]) * (x * b[9][1] - z * b[9][0]) * (x * b[10][1] - z * b[10][0]) * (x * b[11][1] - z * b[11][0])) % n
    p1 = ((x * b[12][1] - z * b[12][0]) * (x * b[13][1] - z * b[13][0]) * (x * b[14][1] - z * b[14][0]) * (x * b[15][1] - z * b[15][0]) * (x * b[16][1] - z * b[16][0]) * (x * b[17][1] - z * b[17][0]) * (x * b[18][1] - z * b[18][0]) * (x * b[19][1] - z * b[19][0]) * (x * b[20][1] - z * b[20][0]) * (x * b[21][1] - z * b[21][0]) * (x * b[22][1] - z * b[22][0]) * (x * b[23][1] - z * b[23][0])) % n
    return (p0 * p1) % n


def _pxz48(x: int, z: int, b: list[tuple[int, int]], n: int) -> int:
    p0 = ((x * b[0][1] - z * b[0][0]) * (x * b[1][1] - z * b[1][0]) * (x * b[2][1] - z * b[2][0]) * (x * b[3][1] - z * b[3][0]) * (x * b[4][1] - z * b[4][0]) * (x * b[5][1] - z * b[5][0]) * (x * b[6][1] - z * b[6][0]) * (x * b[7][1] - z * b[7][0]) * (x * b[8][1] - z * b[8][0]) * (x * b[9][1] - z * b[9][0]) * (x * b[10][1] - z * b[10][0]) * (x * b[11][1] - z * b[11][0])) % n
    p1 = ((x * b[12][1] - z * b[12][0]) * (x * b[13][1] - z * b[13][0]) * (x * b[14][1] - z * b[14][0]) * (x * b[15][1] - z * b[15][0]) * (x * b[16][1] - z * b[16][0]) * (x * b[17][1] - z * b[17][0]) * (x * b[18][1] - z * b[18][0]) * (x * b[19][1] - z * b[19][0]) * (x * b[20][1] - z * b[20][0]) * (x * b[21][1] - z * b[21][0]) * (x * b[22][1] - z * b[22][0]) * (x * b[23][1] - z * b[23][0])) % n
    p2 = ((x * b[24][1] - z * b[24][0]) * (x * b[25][1] - z * b[25][0]) * (x * b[26][1] - z * b[26][0]) * (x * b[27][1] - z * b[27][0]) * (x * b[28][1] - z * b[28][0]) * (x * b[29][1] - z * b[29][0]) * (x * b[30][1] - z * b[30][0]) * (x * b[31][1] - z * b[31][0]) * (x * b[32][1] - z * b[32][0]) * (x * b[33][1] - z * b[33][0]) * (x * b[34][1] - z * b[34][0]) * (x * b[35][1] - z * b[35][0])) % n
    p3 = ((x * b[36][1] - z * b[36][0]) * (x * b[37][1] - z * b[37][0]) * (x * b[38][1] - z * b[38][0]) * (x * b[39][1] - z * b[39][0]) * (x * b[40][1] - z * b[40][0]) * (x * b[41][1] - z * b[41][0]) * (x * b[42][1] - z * b[42][0]) * (x * b[43][1] - z * b[43][0]) * (x * b[44][1] - z * b[44][0]) * (x * b[45][1] - z * b[45][0]) * (x * b[46][1] - z * b[46][0]) * (x * b[47][1] - z * b[47][0])) % n
    return (p0 * p1 * p2 * p3) % n


def _pv24(vc: int, b: list[int], n: int) -> int:
    p0 = ((vc - b[0]) * (vc - b[1]) * (vc - b[2]) * (vc - b[3]) * (vc - b[4]) * (vc - b[5]) * (vc - b[6]) * (vc - b[7]) * (vc - b[8]) * (vc - b[9]) * (vc - b[10]) * (vc - b[11]) * (vc - b[12]) * (vc - b[13]) * (vc - b[14]) * (vc - b[15]) * (vc - b[16]) * (vc - b[17]) * (vc - b[18]) * (vc - b[19]) * (vc - b[20]) * (vc - b[21]) * (vc - b[22]) * (vc - b[23])) % n
    return (p0) % n


def _pv72(vc: int, b: list[int], n: int) -> int:
    p0 = ((vc - b[0]) * (vc - b[1]) * (vc - b[2]) * (vc - b[3]) * (vc - b[4]) * (vc - b[5]) * (vc - b[6]) * (vc - b[7]) * (vc - b[8]) * (vc - b[9]) * (vc - b[10]) * (vc - b[11]) * (vc - b[12]) * (vc - b[13]) * (vc - b[14]) * (vc - b[15]) * (vc - b[16]) * (vc - b[17]) * (vc - b[18]) * (vc - b[19]) * (vc - b[20]) * (vc - b[21]) * (vc - b[22]) * (vc - b[23])) % n
    p1 = ((vc - b[24]) * (vc - b[25]) * (vc - b[26]) * (vc - b[27]) * (vc - b[28]) * (vc - b[29]) * (vc - b[30]) * (vc - b[31]) * (vc - b[32]) * (vc - b[33]) * (vc - b[34]) * (vc - b[35]) * (vc - b[36]) * (vc - b[37]) * (vc - b[38]) * (vc - b[39]) * (vc - b[40]) * (vc - b[41]) * (vc - b[42]) * (vc - b[43]) * (vc - b[44]) * (vc - b[45]) * (vc - b[46]) * (vc - b[47])) % n
    p2 = ((vc - b[48]) * (vc - b[49]) * (vc - b[50]) * (vc - b[51]) * (vc - b[52]) * (vc - b[53]) * (vc - b[54]) * (vc - b[55]) * (vc - b[56]) * (vc - b[57]) * (vc - b[58]) * (vc - b[59]) * (vc - b[60]) * (vc - b[61]) * (vc - b[62]) * (vc - b[63]) * (vc - b[64]) * (vc - b[65]) * (vc - b[66]) * (vc - b[67]) * (vc - b[68]) * (vc - b[69]) * (vc - b[70]) * (vc - b[71])) % n
    return (p0 * p1 * p2) % n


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
    rb = (val.bit_length() - 1) // e
    if rb <= 50 and val.bit_length() <= 500:
        budget.step()
        est = int(round(math.exp(math.log(val) / float(e))))
        if est > 1 and pow(est, e) == val:
            return est
        if est > 2 and pow(est - 1, e) == val:
            return est - 1
        if pow(est + 1, e) == val:
            return est + 1
        return None
    lo = 1 << rb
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


def _clean_sigmas(raw, fallback: tuple[int, ...], need: int) -> tuple[int, ...]:
    if not isinstance(raw, (list, tuple)):
        return fallback[:need]
    out = [int(s) for s in raw if isinstance(s, int) and 6 <= s <= 1000000]
    if len(out) < need:
        return fallback[:need]
    return tuple(out[:need])


def _split_s1_stream(seed: int, is_pollard: bool, exps: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cur = seed % n
    sub = 1 if is_pollard else 2
    for ek in exps:
        if budget.used + 4 >= budget.limit:
            break
        nxt = budget.powmod(cur, ek, n) if is_pollard else budget.lucas_v(cur, ek, n)
        g = budget.gcd((nxt - sub) % n, n)
        if 1 < g < n:
            return g
        if g == n:
            return 0
        cur = nxt
    return 0


def _split_ecm_wave(x: int, z: int, a24: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> int:
    cx, cz = x, z
    for q in primes:
        if budget.used + 2 >= budget.limit:
            break
        cx, cz = budget.ecm_mul(cx, cz, q, a24, n)
        g = budget.gcd(cz, n)
        if 1 < g < n:
            return g
    return 0


def _advance_ecm_wave(curves: list[tuple[int, int, int]], kw: int, primes: tuple[int, ...], n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    cost = (kw.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    for x, z, a24 in curves:
        if budget.used + cost + 2 > budget.limit:
            break
        x1, z1 = budget.ecm_mul(x, z, kw, a24, n)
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


def _init_curve_pool(sigmas: tuple[int, ...], use_t16: bool, kw1: int, n: int, budget: ProbeBudget) -> tuple[int, list[tuple[int, int, int]]]:
    c_w1 = (kw1.bit_length() + 11) // 12
    surv: list[tuple[int, int, int]] = []
    if use_t16:
        for an, ad, x0, z0 in _T16_CURVES:
            if budget.used + c_w1 + 3 > budget.limit:
                break
            g0 = budget.gcd(ad, n)
            if 1 < g0 < n:
                return g0, surv
            if g0 != 1:
                continue
            a24 = (an * pow(ad, -1, n)) % n
            x1, z1 = budget.ecm_mul(x0, z0, kw1, a24, n)
            g = budget.gcd(z1, n)
            if 1 < g < n:
                return g, surv
            if g == n:
                f = _split_ecm_wave(x0, z0, a24, _P_W1, n, budget)
                if 1 < f < n:
                    return f, surv
            elif g == 1:
                surv.append((x1, z1, a24))
    for sig in sigmas:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sig, n)
        if x == 0:
            if 1 < z < n:
                return z, surv
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, surv
        if g == n:
            f = _split_ecm_wave(x, z, a24, _P_W1, n, budget)
            if 1 < f < n:
                return f, surv
        elif g == 1:
            surv.append((x1, z1, a24))
    return 0, surv


def _run_ecm_batch_s1_staged(
    sigmas: tuple[int, ...], use_t16: bool,
    kw1: int, kw2: int, kw3_ecm: int, p_w3_ecm: tuple[int, ...],
    n: int, budget: ProbeBudget,
) -> tuple[int, str, list[tuple[int, int, int]]]:
    hit, pool = _init_curve_pool(sigmas, use_t16, kw1, n, budget)
    if hit:
        return hit, "ecm_wave1", pool
    hit, pool = _advance_ecm_wave(pool, kw2, _P_W2, n, budget)
    if hit:
        return hit, "ecm_wave2", pool
    if kw3_ecm > 1:
        hit, pool = _advance_ecm_wave(pool, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return hit, "ecm_wave3", pool
    return 0, "", pool


def _run_ecm_batch_s1_fused(
    sigmas: tuple[int, ...], k_s1: int, kw1: int, kw2: int, kw3_ecm: int,
    p_w3_ecm: tuple[int, ...], n: int, budget: ProbeBudget,
) -> tuple[int, str, list[tuple[int, int, int]]]:
    c_s1 = (k_s1.bit_length() + 11) // 12
    pool: list[tuple[int, int, int]] = []
    starts: list[tuple[int, int, int]] = []
    zprod = 1
    for sig in sigmas:
        if budget.used + c_s1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sig, n)
        if x == 0:
            if 1 < z < n:
                return z, "ecm_wave1", pool
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, k_s1, a24, n)
        starts.append((x, z, a24))
        pool.append((x1, z1, a24))
        zprod = (zprod * z1) % n
    if not pool or budget.used >= budget.limit:
        return 0, "", pool
    g = budget.gcd(zprod, n)
    if 1 < g < n:
        return g, "ecm_s1_fused", pool
    if g == n:
        clean_pool: list[tuple[int, int, int]] = []
        for idx_c in range(len(pool)):
            if budget.used + 4 >= budget.limit:
                break
            x1, z1, a24 = pool[idx_c]
            gc = budget.gcd(z1, n)
            if 1 < gc < n:
                return gc, "ecm_s1_fused", clean_pool
            if gc == 1:
                clean_pool.append((x1, z1, a24))
            else:
                sx, sz, sa = starts[idx_c]
                f = _split_ecm_wave(sx, sz, sa, _P_W1 + _P_W2 + p_w3_ecm, n, budget)
                if 1 < f < n:
                    return f, "ecm_s1_fused", clean_pool
        return 0, "", clean_pool
    return 0, "", pool


def _build_3curve_babies(
    c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int],
    m_end: int, res_set: tuple[int, ...], n: int, budget: ProbeBudget,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]], list[tuple[int, int]], int]:
    x0, z0, k0 = c0
    x1, z1, k1 = c1
    x2, z2, k2 = c2
    x5_0, z5_0 = budget.ecm_mul(x0, z0, 5, k0, n)
    x6_0, z6_0 = budget.ecm_mul(x0, z0, 6, k0, n)
    x7_0, z7_0 = budget.ecm_mul(x0, z0, 7, k0, n)
    x5_1, z5_1 = budget.ecm_mul(x1, z1, 5, k1, n)
    x6_1, z6_1 = budget.ecm_mul(x1, z1, 6, k1, n)
    x7_1, z7_1 = budget.ecm_mul(x1, z1, 7, k1, n)
    x5_2, z5_2 = budget.ecm_mul(x2, z2, 5, k2, n)
    x6_2, z6_2 = budget.ecm_mul(x2, z2, 6, k2, n)
    x7_2, z7_2 = budget.ecm_mul(x2, z2, 7, k2, n)
    xp6_0, xm6_0 = (x6_0 + z6_0) % n, (x6_0 - z6_0) % n
    xp6_1, xm6_1 = (x6_1 + z6_1) % n, (x6_1 - z6_1) % n
    xp6_2, xm6_2 = (x6_2 + z6_2) % n, (x6_2 - z6_2) % n
    b0, b1, b2 = [(x0, z0)], [(x1, z1)], [(x2, z2)]
    za = (z0 * z6_0 * z1 * z6_1 * z2 * z6_2) % n
    mxp0, mzp0, mxc0, mzc0 = x0, z0, x5_0, z5_0
    pxp0, pzp0, pxc0, pzc0 = x0, z0, x7_0, z7_0
    mxp1, mzp1, mxc1, mzc1 = x1, z1, x5_1, z5_1
    pxp1, pzp1, pxc1, pzc1 = x1, z1, x7_1, z7_1
    mxp2, mzp2, mxc2, mzc2 = x2, z2, x5_2, z5_2
    pxp2, pzp2, pxc2, pzc2 = x2, z2, x7_2, z7_2
    for m in range(2, m_end):
        if budget.used >= budget.limit:
            break
        budget.step()
        u0a, v0a = (mxc0 - mzc0) * xp6_0, (mxc0 + mzc0) * xm6_0
        mxp0, mzp0, mxc0, mzc0 = mxc0, mzc0, (mzp0 * (u0a + v0a) * (u0a + v0a)) % n, (mxp0 * (u0a - v0a) * (u0a - v0a)) % n
        u0b, v0b = (pxc0 - pzc0) * xp6_0, (pxc0 + pzc0) * xm6_0
        pxp0, pzp0, pxc0, pzc0 = pxc0, pzc0, (pzp0 * (u0b + v0b) * (u0b + v0b)) % n, (pxp0 * (u0b - v0b) * (u0b - v0b)) % n
        u1a, v1a = (mxc1 - mzc1) * xp6_1, (mxc1 + mzc1) * xm6_1
        mxp1, mzp1, mxc1, mzc1 = mxc1, mzc1, (mzp1 * (u1a + v1a) * (u1a + v1a)) % n, (mxp1 * (u1a - v1a) * (u1a - v1a)) % n
        u1b, v1b = (pxc1 - pzc1) * xp6_1, (pxc1 + pzc1) * xm6_1
        pxp1, pzp1, pxc1, pzc1 = pxc1, pzc1, (pzp1 * (u1b + v1b) * (u1b + v1b)) % n, (pxp1 * (u1b - v1b) * (u1b - v1b)) % n
        u2a, v2a = (mxc2 - mzc2) * xp6_2, (mxc2 + mzc2) * xm6_2
        mxp2, mzp2, mxc2, mzc2 = mxc2, mzc2, (mzp2 * (u2a + v2a) * (u2a + v2a)) % n, (mxp2 * (u2a - v2a) * (u2a - v2a)) % n
        u2b, v2b = (pxc2 - pzc2) * xp6_2, (pxc2 + pzc2) * xm6_2
        pxp2, pzp2, pxc2, pzc2 = pxc2, pzc2, (pzp2 * (u2b + v2b) * (u2b + v2b)) % n, (pxp2 * (u2b - v2b) * (u2b - v2b)) % n
        if (6 * m - 1) in res_set:
            b0.append((mxc0, mzc0))
            b1.append((mxc1, mzc1))
            b2.append((mxc2, mzc2))
            za = (za * mzc0 * mzc1 * mzc2) % n
        if (6 * m + 1) in res_set:
            b0.append((pxc0, pzc0))
            b1.append((pxc1, pzc1))
            b2.append((pxc2, pzc2))
            za = (za * pzc0 * pzc1 * pzc2) % n
    return b0, b1, b2, za


def _build_2curve_babies(
    cA: tuple[int, int, int], cB: tuple[int, int, int],
    m_end: int, res_set: tuple[int, ...], n: int, budget: ProbeBudget,
) -> tuple[list[tuple[int, int]], list[tuple[int, int]], int]:
    xA, zA, kA = cA
    xB, zB, kB = cB
    x5A, z5A = budget.ecm_mul(xA, zA, 5, kA, n)
    x6A, z6A = budget.ecm_mul(xA, zA, 6, kA, n)
    x7A, z7A = budget.ecm_mul(xA, zA, 7, kA, n)
    x5B, z5B = budget.ecm_mul(xB, zB, 5, kB, n)
    x6B, z6B = budget.ecm_mul(xB, zB, 6, kB, n)
    x7B, z7B = budget.ecm_mul(xB, zB, 7, kB, n)
    xp6A, xm6A = (x6A + z6A) % n, (x6A - z6A) % n
    xp6B, xm6B = (x6B + z6B) % n, (x6B - z6B) % n
    bA, bB = [(xA, zA)], [(xB, zB)]
    za = (zA * z6A * zB * z6B) % n
    mxpA, mzpA, mxcA, mzcA = xA, zA, x5A, z5A
    pxpA, pzpA, pxcA, pzcA = xA, zA, x7A, z7A
    mxpB, mzpB, mxcB, mzcB = xB, zB, x5B, z5B
    pxpB, pzpB, pxcB, pzcB = xB, zB, x7B, z7B
    for m in range(2, m_end):
        if budget.used >= budget.limit:
            break
        budget.step()
        u1A, v1A = (mxcA - mzcA) * xp6A, (mxcA + mzcA) * xm6A
        mxpA, mzpA, mxcA, mzcA = mxcA, mzcA, (mzpA * (u1A + v1A) * (u1A + v1A)) % n, (mxpA * (u1A - v1A) * (u1A - v1A)) % n
        u2A, v2A = (pxcA - pzcA) * xp6A, (pxcA + pzcA) * xm6A
        pxpA, pzpA, pxcA, pzcA = pxcA, pzcA, (pzpA * (u2A + v2A) * (u2A + v2A)) % n, (pxpA * (u2A - v2A) * (u2A - v2A)) % n
        u1B, v1B = (mxcB - mzcB) * xp6B, (mxcB + mzcB) * xm6B
        mxpB, mzpB, mxcB, mzcB = mxcB, mzcB, (mzpB * (u1B + v1B) * (u1B + v1B)) % n, (mxpB * (u1B - v1B) * (u1B - v1B)) % n
        u2B, v2B = (pxcB - pzcB) * xp6B, (pxcB + pzcB) * xm6B
        pxpB, pzpB, pxcB, pzcB = pxcB, pzcB, (pzpB * (u2B + v2B) * (u2B + v2B)) % n, (pxpB * (u2B - v2B) * (u2B - v2B)) % n
        if (6 * m - 1) in res_set:
            bA.append((mxcA, mzcA))
            bB.append((mxcB, mzcB))
            za = (za * mzcA * mzcB) % n
        if (6 * m + 1) in res_set:
            bA.append((pxcA, pzcA))
            bB.append((pxcB, pzcB))
            za = (za * pzcA * pzcB) % n
    return bA, bB, za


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
        u, v = (xc - zc) * xpS, (xc + zc) * xmS
        xp, zp, xc, zc = xc, zc, (zp * (u + v) * (u + v)) % n, (xp * (u - v) * (u - v)) % n
    return 0


def _ecm6_mod420_stage2(curves: list[tuple[int, int, int]], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(curves) < 6 or budget.used + 100 >= budget.limit:
        return 0
    c0, c1, c2, c3, c4, c5 = curves[0], curves[1], curves[2], curves[3], curves[4], curves[5]
    b0, b1, b2, za0 = _build_3curve_babies(c0, c1, c2, 36, _MOD420_RES, n, budget)
    b3, b4, b5, za1 = _build_3curve_babies(c3, c4, c5, 36, _MOD420_RES, n, budget)
    if len(b0) < 48 or len(b3) < 48 or budget.used + 20 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(c0[0], c0[1], 420, c0[2], n)
    xc0, zc0 = budget.ecm_mul(c0[0], c0[1], 840, c0[2], n)
    xS1, zS1 = budget.ecm_mul(c1[0], c1[1], 420, c1[2], n)
    xc1, zc1 = budget.ecm_mul(c1[0], c1[1], 840, c1[2], n)
    xS2, zS2 = budget.ecm_mul(c2[0], c2[1], 420, c2[2], n)
    xc2, zc2 = budget.ecm_mul(c2[0], c2[1], 840, c2[2], n)
    xS3, zS3 = budget.ecm_mul(c3[0], c3[1], 420, c3[2], n)
    xc3, zc3 = budget.ecm_mul(c3[0], c3[1], 840, c3[2], n)
    xS4, zS4 = budget.ecm_mul(c4[0], c4[1], 420, c4[2], n)
    xc4, zc4 = budget.ecm_mul(c4[0], c4[1], 840, c4[2], n)
    xS5, zS5 = budget.ecm_mul(c5[0], c5[1], 420, c5[2], n)
    xc5, zc5 = budget.ecm_mul(c5[0], c5[1], 840, c5[2], n)
    zchk = (za0 * za1 * zS0 * zc0 * zS1 * zc1 * zS2 * zc2 * zS3 * zc3 * zS4 * zc4 * zS5 * zc5) % n
    gb = budget.gcd(zchk, n)
    if 1 < gb < n:
        return gb
    if gb == n:
        for _, zb in b0 + b1 + b2 + b3 + b4 + b5:
            if budget.used >= budget.limit:
                break
            g2 = budget.gcd(zb, n)
            if 1 < g2 < n:
                return g2
    # Check k=1 (420 ± r covers 211..629) before stepping from k=2 (840 ± r)
    p_init = (_pxz48(xS0, zS0, b0, n) * _pxz48(xS1, zS1, b1, n) * _pxz48(xS2, zS2, b2, n) * _pxz48(xS3, zS3, b3, n) * _pxz48(xS4, zS4, b4, n) * _pxz48(xS5, zS5, b5, n)) % n
    g1 = budget.gcd(p_init, n)
    if 1 < g1 < n:
        return g1
    xp0, zp0, xp1, zp1, xp2, zp2 = xS0, zS0, xS1, zS1, xS2, zS2
    xp3, zp3, xp4, zp4, xp5, zp5 = xS3, zS3, xS4, zS4, xS5, zS5
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    xpS3, xmS3 = (xS3 + zS3) % n, (xS3 - zS3) % n
    xpS4, xmS4 = (xS4 + zS4) % n, (xS4 - zS4) % n
    xpS5, xmS5 = (xS5 + zS5) % n, (xS5 - zS5) % n
    prod, steps = 1, 0
    s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
    s3, s4, s5 = (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4), (xp5, zp5, xc5, zc5)
    for k in range(2, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        p012 = (_pxz48(xc0, zc0, b0, n) * _pxz48(xc1, zc1, b1, n) * _pxz48(xc2, zc2, b2, n)) % n
        p345 = (_pxz48(xc3, zc3, b3, n) * _pxz48(xc4, zc4, b4, n) * _pxz48(xc5, zc5, b5, n)) % n
        prod = (prod * p012 * p345 * zc0 * zc1 * zc2 * zc3 * zc4 * zc5) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in (
                    (s0, b0, xpS0, xmS0), (s1, b1, xpS1, xmS1), (s2, b2, xpS2, xmS2),
                    (s3, b3, xpS3, xmS3), (s4, b4, xpS4, xmS4), (s5, b5, xpS5, xmS5),
                ):
                    if budget.used >= budget.limit:
                        break
                    budget.step()
                    f = _ecm_s2_split(sx[0], sx[1], sx[2], sx[3], bx, xpSx, xmSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        u0, v0 = (xc0 - zc0) * xpS0, (xc0 + zc0) * xmS0
        xp0, zp0, xc0, zc0 = xc0, zc0, (zp0 * (u0 + v0) * (u0 + v0)) % n, (xp0 * (u0 - v0) * (u0 - v0)) % n
        u1, v1 = (xc1 - zc1) * xpS1, (xc1 + zc1) * xmS1
        xp1, zp1, xc1, zc1 = xc1, zc1, (zp1 * (u1 + v1) * (u1 + v1)) % n, (xp1 * (u1 - v1) * (u1 - v1)) % n
        u2, v2 = (xc2 - zc2) * xpS2, (xc2 + zc2) * xmS2
        xp2, zp2, xc2, zc2 = xc2, zc2, (zp2 * (u2 + v2) * (u2 + v2)) % n, (xp2 * (u2 - v2) * (u2 - v2)) % n
        u3, v3 = (xc3 - zc3) * xpS3, (xc3 + zc3) * xmS3
        xp3, zp3, xc3, zc3 = xc3, zc3, (zp3 * (u3 + v3) * (u3 + v3)) % n, (xp3 * (u3 - v3) * (u3 - v3)) % n
        u4, v4 = (xc4 - zc4) * xpS4, (xc4 + zc4) * xmS4
        xp4, zp4, xc4, zc4 = xc4, zc4, (zp4 * (u4 + v4) * (u4 + v4)) % n, (xp4 * (u4 - v4) * (u4 - v4)) % n
        u5, v5 = (xc5 - zc5) * xpS5, (xc5 + zc5) * xmS5
        xp5, zp5, xc5, zc5 = xc5, zc5, (zp5 * (u5 + v5) * (u5 + v5)) % n, (xp5 * (u5 - v5) * (u5 - v5)) % n
        if steps == 0:
            s0, s1, s2 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2)
            s3, s4, s5 = (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4), (xp5, zp5, xc5, zc5)
    return 0


def _ecm5_mod210_stage2(curves: list[tuple[int, int, int]], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(curves) < 5 or budget.used + 65 >= budget.limit:
        return 0
    c0, c1, c2, c3, c4 = curves[0], curves[1], curves[2], curves[3], curves[4]
    b0, b1, b2, za012 = _build_3curve_babies(c0, c1, c2, 18, _MOD210_RES, n, budget)
    b3, b4, za34 = _build_2curve_babies(c3, c4, 18, _MOD210_RES, n, budget)
    if len(b0) < 24 or len(b3) < 24 or budget.used + 16 >= budget.limit:
        return 0
    xS0, zS0 = budget.ecm_mul(c0[0], c0[1], 210, c0[2], n)
    xc0, zc0 = budget.ecm_mul(c0[0], c0[1], 420, c0[2], n)
    xS1, zS1 = budget.ecm_mul(c1[0], c1[1], 210, c1[2], n)
    xc1, zc1 = budget.ecm_mul(c1[0], c1[1], 420, c1[2], n)
    xS2, zS2 = budget.ecm_mul(c2[0], c2[1], 210, c2[2], n)
    xc2, zc2 = budget.ecm_mul(c2[0], c2[1], 420, c2[2], n)
    xS3, zS3 = budget.ecm_mul(c3[0], c3[1], 210, c3[2], n)
    xc3, zc3 = budget.ecm_mul(c3[0], c3[1], 420, c3[2], n)
    xS4, zS4 = budget.ecm_mul(c4[0], c4[1], 210, c4[2], n)
    xc4, zc4 = budget.ecm_mul(c4[0], c4[1], 420, c4[2], n)
    gb = budget.gcd((za012 * za34 * zS0 * zc0 * zS1 * zc1 * zS2 * zc2 * zS3 * zc3 * zS4 * zc4) % n, n)
    if 1 < gb < n:
        return gb
    if gb == n:
        for _, zb in b0 + b1 + b2 + b3 + b4:
            if budget.used >= budget.limit:
                break
            g2 = budget.gcd(zb, n)
            if 1 < g2 < n:
                return g2
    xp0, zp0, xp1, zp1, xp2, zp2, xp3, zp3, xp4, zp4 = xS0, zS0, xS1, zS1, xS2, zS2, xS3, zS3, xS4, zS4
    xpS0, xmS0 = (xS0 + zS0) % n, (xS0 - zS0) % n
    xpS1, xmS1 = (xS1 + zS1) % n, (xS1 - zS1) % n
    xpS2, xmS2 = (xS2 + zS2) % n, (xS2 - zS2) % n
    xpS3, xmS3 = (xS3 + zS3) % n, (xS3 - zS3) % n
    xpS4, xmS4 = (xS4 + zS4) % n, (xS4 - zS4) % n
    prod, steps = 1, 0
    s0, s1, s2, s3, s4 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4)
    for k in range(2, k_max + 1):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        p012 = (_pxz24(xc0, zc0, b0, n) * _pxz24(xc1, zc1, b1, n) * _pxz24(xc2, zc2, b2, n)) % n
        p34 = (_pxz24(xc3, zc3, b3, n) * _pxz24(xc4, zc4, b4, n)) % n
        prod = (prod * p012 * p34 * zc0 * zc1 * zc2 * zc3 * zc4) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for sx, bx, xpSx, xmSx in (
                    (s0, b0, xpS0, xmS0), (s1, b1, xpS1, xmS1), (s2, b2, xpS2, xmS2),
                    (s3, b3, xpS3, xmS3), (s4, b4, xpS4, xmS4),
                ):
                    if budget.used >= budget.limit:
                        break
                    budget.step()
                    f = _ecm_s2_split(sx[0], sx[1], sx[2], sx[3], bx, xpSx, xmSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        u0, v0 = (xc0 - zc0) * xpS0, (xc0 + zc0) * xmS0
        xp0, zp0, xc0, zc0 = xc0, zc0, (zp0 * (u0 + v0) * (u0 + v0)) % n, (xp0 * (u0 - v0) * (u0 - v0)) % n
        u1, v1 = (xc1 - zc1) * xpS1, (xc1 + zc1) * xmS1
        xp1, zp1, xc1, zc1 = xc1, zc1, (zp1 * (u1 + v1) * (u1 + v1)) % n, (xp1 * (u1 - v1) * (u1 - v1)) % n
        u2, v2 = (xc2 - zc2) * xpS2, (xc2 + zc2) * xmS2
        xp2, zp2, xc2, zc2 = xc2, zc2, (zp2 * (u2 + v2) * (u2 + v2)) % n, (xp2 * (u2 - v2) * (u2 - v2)) % n
        u3, v3 = (xc3 - zc3) * xpS3, (xc3 + zc3) * xmS3
        xp3, zp3, xc3, zc3 = xc3, zc3, (zp3 * (u3 + v3) * (u3 + v3)) % n, (xp3 * (u3 - v3) * (u3 - v3)) % n
        u4, v4 = (xc4 - zc4) * xpS4, (xc4 + zc4) * xmS4
        xp4, zp4, xc4, zc4 = xc4, zc4, (zp4 * (u4 + v4) * (u4 + v4)) % n, (xp4 * (u4 - v4) * (u4 - v4)) % n
        if steps == 0:
            s0, s1, s2, s3, s4 = (xp0, zp0, xc0, zc0), (xp1, zp1, xc1, zc1), (xp2, zp2, xc2, zc2), (xp3, zp3, xc3, zc3), (xp4, zp4, xc4, zc4)
    return 0


def _split_lucas_series(vp: int, vc: int, babies: list[int], vS: int, n: int, steps: int, budget: ProbeBudget) -> int:
    for _ in range(steps):
        if budget.used + 4 >= budget.limit:
            break
        budget.step()
        for vb in babies:
            if budget.used >= budget.limit:
                break
            g = budget.gcd((vc - vb) % n, n)
            if 1 < g < n:
                return g
        vp, vc = vc, (vc * vS - vp) % n
    return 0


def _init_mod30_seed(v: int, n: int, budget: ProbeBudget) -> tuple[int, list[int], list[int]]:
    budget.step()
    v2 = (v * v - 2) % n
    v3 = (v2 * v - v) % n
    v4 = (v2 * v2 - 2) % n
    v5 = (v3 * v2 - v) % n
    v6 = (v3 * v3 - 2) % n
    v7 = (v4 * v3 - v) % n
    v8 = (v4 * v4 - 2) % n
    v9 = (v5 * v4 - v) % n
    budget.step()
    v10 = (v5 * v5 - 2) % n
    v11 = (v6 * v5 - v) % n
    v13 = (v7 * v6 - v) % n
    v15 = (v8 * v7 - v) % n
    v17 = (v10 * v7 - v3) % n
    v19 = (v11 * v8 - v3) % n
    v23 = (v13 * v10 - v3) % n
    v29 = (v19 * v10 - v9) % n
    v30 = (v15 * v15 - 2) % n
    return v30, [v29, v23, v19, v17, v13, v11, v7, v], [v, v7, v11, v13, v17, v19, v23, v29]


def _build_2stream_mod630_babies(vA: int, vB: int, n: int, budget: ProbeBudget) -> tuple[list[int], list[int]]:
    v30A, pA, cA = _init_mod30_seed(vA, n, budget)
    v30B, pB, cB = _init_mod30_seed(vB, n, budget)
    bA = [cA[0], cA[2], cA[3], cA[4], cA[5], cA[6], cA[7]]
    bB = [cB[0], cB[2], cB[3], cB[4], cB[5], cB[6], cB[7]]
    for m in range(1, 11):
        if budget.used >= budget.limit:
            break
        budget.step()
        nA0, nA1, nA2, nA3 = (cA[0] * v30A - pA[0]) % n, (cA[1] * v30A - pA[1]) % n, (cA[2] * v30A - pA[2]) % n, (cA[3] * v30A - pA[3]) % n
        nA4, nA5, nA6, nA7 = (cA[4] * v30A - pA[4]) % n, (cA[5] * v30A - pA[5]) % n, (cA[6] * v30A - pA[6]) % n, (cA[7] * v30A - pA[7]) % n
        nB0, nB1, nB2, nB3 = (cB[0] * v30B - pB[0]) % n, (cB[1] * v30B - pB[1]) % n, (cB[2] * v30B - pB[2]) % n, (cB[3] * v30B - pB[3]) % n
        nB4, nB5, nB6, nB7 = (cB[4] * v30B - pB[4]) % n, (cB[5] * v30B - pB[5]) % n, (cB[6] * v30B - pB[6]) % n, (cB[7] * v30B - pB[7]) % n
        pA, cA = cA, [nA0, nA1, nA2, nA3, nA4, nA5, nA6, nA7]
        pB, cB = cB, [nB0, nB1, nB2, nB3, nB4, nB5, nB6, nB7]
        base = 30 * m
        if (base + 1) in _MOD630_RES:
            bA.append(nA0); bB.append(nB0)
        if (base + 7) in _MOD630_RES:
            bA.append(nA1); bB.append(nB1)
        if (base + 11) in _MOD630_RES:
            bA.append(nA2); bB.append(nB2)
        if (base + 13) in _MOD630_RES:
            bA.append(nA3); bB.append(nB3)
        if (base + 17) in _MOD630_RES:
            bA.append(nA4); bB.append(nB4)
        if (base + 19) in _MOD630_RES:
            bA.append(nA5); bB.append(nB5)
        if (base + 23) in _MOD630_RES:
            bA.append(nA6); bB.append(nB6)
        if (base + 29) in _MOD630_RES:
            bA.append(nA7); bB.append(nB7)
    return bA, bB


def _build_1stream_mod630_babies(vA: int, n: int, budget: ProbeBudget) -> list[int]:
    v30A, pA, cA = _init_mod30_seed(vA, n, budget)
    bA = [cA[0], cA[2], cA[3], cA[4], cA[5], cA[6], cA[7]]
    for m in range(1, 11):
        if budget.used >= budget.limit:
            break
        budget.step()
        nA0, nA1, nA2, nA3 = (cA[0] * v30A - pA[0]) % n, (cA[1] * v30A - pA[1]) % n, (cA[2] * v30A - pA[2]) % n, (cA[3] * v30A - pA[3]) % n
        nA4, nA5, nA6, nA7 = (cA[4] * v30A - pA[4]) % n, (cA[5] * v30A - pA[5]) % n, (cA[6] * v30A - pA[6]) % n, (cA[7] * v30A - pA[7]) % n
        pA, cA = cA, [nA0, nA1, nA2, nA3, nA4, nA5, nA6, nA7]
        base = 30 * m
        if (base + 1) in _MOD630_RES:
            bA.append(nA0)
        if (base + 7) in _MOD630_RES:
            bA.append(nA1)
        if (base + 11) in _MOD630_RES:
            bA.append(nA2)
        if (base + 13) in _MOD630_RES:
            bA.append(nA3)
        if (base + 17) in _MOD630_RES:
            bA.append(nA4)
        if (base + 19) in _MOD630_RES:
            bA.append(nA5)
        if (base + 23) in _MOD630_RES:
            bA.append(nA6)
        if (base + 29) in _MOD630_RES:
            bA.append(nA7)
    return bA


def _lucas_mod630_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    ns = len(v_list)
    if ns < 4 or budget.used + 60 >= budget.limit:
        return 0
    b0, b1 = _build_2stream_mod630_babies(v_list[0], v_list[1], n, budget)
    b2, b3 = _build_2stream_mod630_babies(v_list[2], v_list[3], n, budget)
    use5 = ns >= 5
    b4 = _build_1stream_mod630_babies(v_list[4], n, budget) if use5 else []
    if len(b0) < 72 or len(b2) < 72 or (use5 and len(b4) < 72) or budget.used + 16 >= budget.limit:
        return 0
    vS0, vc0 = budget.lucas_v(v_list[0], 630, n), budget.lucas_v(v_list[0], 1260, n)
    vS1, vc1 = budget.lucas_v(v_list[1], 630, n), budget.lucas_v(v_list[1], 1260, n)
    vS2, vc2 = budget.lucas_v(v_list[2], 630, n), budget.lucas_v(v_list[2], 1260, n)
    vS3, vc3 = budget.lucas_v(v_list[3], 630, n), budget.lucas_v(v_list[3], 1260, n)
    vS4, vc4 = (budget.lucas_v(v_list[4], 630, n), budget.lucas_v(v_list[4], 1260, n)) if use5 else (2, 2)
    vp0, vp1, vp2, vp3, vp4 = vS0, vS1, vS2, vS3, vS4
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        p01 = (_pv72(vc0, b0, n) * _pv72(vc1, b1, n)) % n
        p23 = (_pv72(vc2, b2, n) * _pv72(vc3, b3, n)) % n
        if use5:
            prod = (prod * p01 * p23 * _pv72(vc4, b4, n)) % n
        else:
            prod = (prod * p01 * p23) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                streams = [(sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2), (sp3, sc3, b3, vS3)]
                if use5:
                    streams.append((sp4, sc4, b4, vS4))
                for spx, scx, bx, vSx in streams:
                    if budget.used >= budget.limit:
                        break
                    budget.step()
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        vp3, vc3 = vc3, (vc3 * vS3 - vp3) % n
        if use5:
            vp4, vc4 = vc4, (vc4 * vS4 - vp4) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    return 0


def _lucas_mod210_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    ns = len(v_list)
    if ns < 4 or budget.used + 45 >= budget.limit:
        return 0
    use5 = ns >= 5
    v0, v1, v2, v3 = v_list[0], v_list[1], v_list[2], v_list[3]
    v4 = v_list[4] if use5 else 2
    b0, b1, b2, b3, b4 = [v0], [v1], [v2], [v3], [v4]
    budget.step()
    v2_0, v2_1, v2_2, v2_3, v2_4 = (v0 * v0 - 2) % n, (v1 * v1 - 2) % n, (v2 * v2 - 2) % n, (v3 * v3 - 2) % n, (v4 * v4 - 2) % n
    v3_0, v3_1, v3_2, v3_3, v3_4 = (v2_0 * v0 - v0) % n, (v2_1 * v1 - v1) % n, (v2_2 * v2 - v2) % n, (v2_3 * v3 - v3) % n, (v2_4 * v4 - v4) % n
    budget.step()
    v5_0, v5_1, v5_2, v5_3, v5_4 = (v3_0 * v2_0 - v0) % n, (v3_1 * v2_1 - v1) % n, (v3_2 * v2_2 - v2) % n, (v3_3 * v2_3 - v3) % n, (v3_4 * v2_4 - v4) % n
    v6_0, v6_1, v6_2, v6_3, v6_4 = (v3_0 * v3_0 - 2) % n, (v3_1 * v3_1 - 2) % n, (v3_2 * v3_2 - 2) % n, (v3_3 * v3_3 - 2) % n, (v3_4 * v3_4 - 2) % n
    v7_0, v7_1, v7_2, v7_3, v7_4 = (v6_0 * v0 - v5_0) % n, (v6_1 * v1 - v5_1) % n, (v6_2 * v2 - v5_2) % n, (v6_3 * v3 - v5_3) % n, (v6_4 * v4 - v5_4) % n
    mp0, mc0, pp0, pc0 = v0, v5_0, v0, v7_0
    mp1, mc1, pp1, pc1 = v1, v5_1, v1, v7_1
    mp2, mc2, pp2, pc2 = v2, v5_2, v2, v7_2
    mp3, mc3, pp3, pc3 = v3, v5_3, v3, v7_3
    mp4, mc4, pp4, pc4 = v4, v5_4, v4, v7_4
    for m in range(2, 18):
        if budget.used >= budget.limit:
            break
        budget.step()
        mp0, mc0 = mc0, (mc0 * v6_0 - mp0) % n
        pp0, pc0 = pc0, (pc0 * v6_0 - pp0) % n
        mp1, mc1 = mc1, (mc1 * v6_1 - mp1) % n
        pp1, pc1 = pc1, (pc1 * v6_1 - pp1) % n
        mp2, mc2 = mc2, (mc2 * v6_2 - mp2) % n
        pp2, pc2 = pc2, (pc2 * v6_2 - pp2) % n
        mp3, mc3 = mc3, (mc3 * v6_3 - mp3) % n
        pp3, pc3 = pc3, (pc3 * v6_3 - pp3) % n
        if use5:
            mp4, mc4 = mc4, (mc4 * v6_4 - mp4) % n
            pp4, pc4 = pc4, (pc4 * v6_4 - pp4) % n
        if (6 * m - 1) in _MOD210_RES:
            b0.append(mc0); b1.append(mc1); b2.append(mc2); b3.append(mc3); b4.append(mc4)
        if (6 * m + 1) in _MOD210_RES:
            b0.append(pc0); b1.append(pc1); b2.append(pc2); b3.append(pc3); b4.append(pc4)
    if len(b0) < 24 or budget.used + 12 >= budget.limit:
        return 0
    vS0, vc0 = budget.lucas_v(v0, 210, n), budget.lucas_v(v0, 420, n)
    vS1, vc1 = budget.lucas_v(v1, 210, n), budget.lucas_v(v1, 420, n)
    vS2, vc2 = budget.lucas_v(v2, 210, n), budget.lucas_v(v2, 420, n)
    vS3, vc3 = budget.lucas_v(v3, 210, n), budget.lucas_v(v3, 420, n)
    vS4, vc4 = (budget.lucas_v(v4, 210, n), budget.lucas_v(v4, 420, n)) if use5 else (2, 2)
    vp0, vp1, vp2, vp3, vp4 = vS0, vS1, vS2, vS3, vS4
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        p01 = (_pv24(vc0, b0, n) * _pv24(vc1, b1, n)) % n
        p23 = (_pv24(vc2, b2, n) * _pv24(vc3, b3, n)) % n
        if use5:
            prod = (prod * p01 * p23 * _pv24(vc4, b4, n)) % n
        else:
            prod = (prod * p01 * p23) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                streams = [(sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2), (sp3, sc3, b3, vS3)]
                if use5:
                    streams.append((sp4, sc4, b4, vS4))
                for spx, scx, bx, vSx in streams:
                    if budget.used >= budget.limit:
                        break
                    budget.step()
                    f = _split_lucas_series(spx, scx, bx, vSx, n, steps, budget)
                    if 1 < f < n:
                        return f
                return 0
            prod, steps = 1, 0
        vp0, vc0 = vc0, (vc0 * vS0 - vp0) % n
        vp1, vc1 = vc1, (vc1 * vS1 - vp1) % n
        vp2, vc2 = vc2, (vc2 * vS2 - vp2) % n
        vp3, vc3 = vc3, (vc3 * vS3 - vp3) % n
        if use5:
            vp4, vc4 = vc4, (vc4 * vS4 - vp4) % n
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3, sp4, sc4 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3, vp4, vc4
    return 0


def _run_lucas_phase(
    kw1: int, kw2: int, kw3_full: int, kw4: int,
    seeds: tuple[int, ...], lucas_wheel: int, lucas_k_max: int, n: int, budget: ProbeBudget,
) -> tuple[int, str]:
    k_b1 = kw1 * kw2 * kw3_full * kw4 * (19 * 23 * 29 * 31)
    k_cost = (k_b1.bit_length() + 15) // 16
    need_streams = len(seeds) + 1
    if budget.used + k_cost * need_streams + 14 > budget.limit:
        return 0, ""
    v_list: list[int] = []
    for ps in seeds:
        v = budget.lucas_v(ps % n, k_b1, n)
        g = budget.gcd((v - 2) % n, n)
        if 1 < g < n:
            return g, "lucas_b1"
        if g == n:
            f = _split_s1_stream(ps, False, (kw1, kw2, kw3_full, kw4), n, budget)
            if 1 < f < n:
                return f, "lucas_b1"
        elif g == 1:
            v_list.append(v)
    b = budget.powmod(2, k_b1, n)
    g = budget.gcd((b - 1) % n, n)
    if 1 < g < n:
        return g, "pollard_p_minus_1"
    if g == n:
        f = _split_s1_stream(2, True, (kw1, kw2, kw3_full, kw4), n, budget)
        if 1 < f < n:
            return f, "pollard_p_minus_1"
    elif g == 1 and b > 1 and budget.gcd(b, n) == 1:
        v_list.append((b + pow(b, -1, n)) % n)
    if len(v_list) >= 4:
        if lucas_wheel == 630:
            hit = _lucas_mod630_stage2(v_list, n, lucas_k_max, budget)
            if 1 < hit < n:
                return hit, "lucas_mod630_stage2"
        else:
            hit = _lucas_mod210_stage2(v_list, n, lucas_k_max, budget)
            if 1 < hit < n:
                return hit, "lucas_mod210_stage2"
    return 0, ""


def crack_public_key(e: int, n: int, c: int, ml_hints: dict | None, budget: ProbeBudget) -> tuple[int | None, int | None, str]:
    hints = ml_hints or {}
    gmap = hints.get("genome") if isinstance(hints.get("genome"), dict) else {}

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

    n_bits = n.bit_length()
    chunks = _SMALL_CHUNKS if n_bits <= 48 else (_SMALL_CHUNKS[0],)
    for ch in chunks:
        if budget.used >= budget.limit:
            break
        g = budget.gcd(n, ch)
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

    if n_bits <= 36:
        for p_cand in hints.get("p_beam_candidates", [])[:6]:
            if budget.used >= budget.limit:
                break
            if isinstance(p_cand, int) and 1 < p_cand < n:
                res = _solve(budget.gcd(p_cand, n), "ml_bit_beam")
                if res:
                    return res

    if e <= 7:
        for k in hints.get("cand_laps", [0])[:2]:
            if budget.used >= budget.limit:
                break
            budget.step()
            if isinstance(k, int) and k >= 0:
                m_cand = _exact_eth_root(c + k * n, e, budget)
                if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                    return m_cand, None, "ml_cipher_lap_root"

    # Dual-wheel architectural genome parameters (v8.3 default: Mod-630 Lucas + 6-Curve Mod-420 ECM)
    phase_order = str(gmap.get("phase_order") or "vanguard_first")
    lucas_wheel = 210 if int(gmap.get("lucas_wheel", 630)) == 210 else 630
    lucas_streams = 4 if int(gmap.get("lucas_streams", 5)) <= 4 else 5
    ecm_wheel = 210 if int(gmap.get("ecm_wheel", 420)) == 210 else 420
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 34))))
    lucas_k_max = max(60, min(320, int(gmap.get("lucas_k_max", 155))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 6))))
    ecm_k_van = max(35, min(180, int(gmap.get("ecm_k_vanguard", 72))))
    ecm_k_bat = max(35, min(180, int(gmap.get("ecm_k_batch", 72))))
    max_extra = max(1, min(3, int(gmap.get("ecm_max_extra_batches", 2))))

    b_sz = 6 if ecm_wheel == 420 else 5
    v_need = b_sz - 2
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, v_need)
    b_sigs = _clean_sigmas(gmap.get("batch_b_sigmas"), _DEF_BATCH_B, b_sz)
    c_sigs = _clean_sigmas(gmap.get("batch_c_sigmas"), _DEF_BATCH_C, b_sz)
    d_sigs = _clean_sigmas(gmap.get("batch_d_sigmas"), _DEF_BATCH_D, b_sz)

    kw1 = _build_exp(_W1_CHUNKS, budget)
    kw2 = _build_exp(_W2_CHUNKS, budget)
    kw3_ecm = _build_exp(_W3_CHUNKS[:ecm_w3_n], budget)
    p_w3_ecm = _P_W3[:ecm_w3_n * 4]
    kw3_tail = _build_exp(_W3_CHUNKS[ecm_w3_n:], budget) if ecm_w3_n < len(_W3_CHUNKS) else 1
    kw3_full = kw3_ecm * kw3_tail
    kw4 = _build_exp(_W4_EXT_CHUNKS[:lucas_b1_n], budget)

    n_lseeds = lucas_streams - 1
    raw_seeds = hints.get("lucas_seeds") or (3, 4, 5, 6)
    seeds = tuple(raw_seeds)[:n_lseeds] if len(raw_seeds) >= n_lseeds else (3, 4, 5, 6)[:n_lseeds]

    vanguard: list[tuple[int, int, int]] = []
    if phase_order == "lucas_first":
        hit, tag = _run_lucas_phase(kw1, kw2, kw3_full, kw4, seeds, lucas_wheel, lucas_k_max, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        hit, tag, vanguard = _run_ecm_batch_s1_staged(v_sigs, True, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
    else:
        hit, tag, vanguard = _run_ecm_batch_s1_staged(v_sigs, True, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        hit, tag = _run_lucas_phase(kw1, kw2, kw3_full, kw4, seeds, lucas_wheel, lucas_k_max, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    s2_setup = 100 if ecm_wheel == 420 else 64
    if len(vanguard) >= b_sz and budget.limit - budget.used >= s2_setup + 15:
        k_ecm = min(ecm_k_van, ((budget.limit - budget.used - s2_setup) * 16) // 17)
        if k_ecm >= 10:
            if ecm_wheel == 420:
                res = _solve(_ecm6_mod420_stage2(vanguard, n, k_ecm, budget), "ecm6_mod420_stage2")
            else:
                res = _solve(_ecm5_mod210_stage2(vanguard, n, k_ecm, budget), "ecm5_mod210_stage2")
            if res:
                return res

    k_s1 = kw1 * kw2 * kw3_ecm
    s1_fused_est = b_sz * (((k_s1.bit_length() + 11) // 12) + 1) + s2_setup + 18
    extra_pools = (b_sigs, c_sigs, d_sigs)[:max_extra]
    for b_idx, batch_sigmas in enumerate(extra_pools):
        if budget.limit - budget.used < s1_fused_est:
            break
        budget.step()
        hit, tag, pool = _run_ecm_batch_s1_fused(batch_sigmas, k_s1, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")
        rem = budget.limit - budget.used
        if len(pool) >= b_sz and rem >= s2_setup + 15:
            cap_k = ecm_k_bat + 25 if b_idx == len(extra_pools) - 1 else ecm_k_bat
            k_ecm = min(cap_k, ((rem - s2_setup) * 16) // 17)
            if k_ecm >= 10:
                if ecm_wheel == 420:
                    res = _solve(_ecm6_mod420_stage2(pool, n, k_ecm, budget), "ecm6_mod420_stage2")
                else:
                    res = _solve(_ecm5_mod210_stage2(pool, n, k_ecm, budget), "ecm5_mod210_stage2")
                if res:
                    return res

    return None, None, "budget_exhausted"
```
