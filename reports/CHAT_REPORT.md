# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`68-bit` RSA** (`n <= 295,147,905,179,352,825,855`, ~`21` digits) | **Interactive Decrypt Limit:** `12 char(s) (A-Z/0-9)` OR integer `<= 147,573,952,589,676,412,927`
- **Active Stage Blind Score:** `100.0%` accuracy | `707.9` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `112` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.444, "b2": 0.5, "b3": 0.5, "b4": 0.361, "b5": 0.569, "b6": 0.444, "b7": 0.444, "b8": 0.514, "b9": 0.431, "b10": 0.347, "b11": 0.583, "b12": 0.403, "b13": 0.569}`
- **Open Cost & Budget Ledger:** This run: **`£0.3270`** (cap `£1.50`, rem `£1.17`) | Lifetime: **`£2.2795` / `$2.9445`** (cap `£15.00`, rem `£12.72`) | `11` API calls vs `55` £0.00 local cycles | Tokens: `493826` (`249510` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `66` cycles | `8` user tests | `216` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `12955` Mod-210 wheel rules (`16949` hits) | Full archive: `reports/FULL_HISTORY.md`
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
| #52 | **53b** | 72 | -0.311 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `281.5->289.6` | `273 k/s` | Saved | UP! | `{"ecm_wave2": 32, "ecm_wave1": 16, "ecm_wave3": 11, "ecm_stage2_mod60": 10, "ml_cipher_lap_root": 3}` |
| #51 | **52b** | 72 | -0.202 | 99.6% | 79.2% | **100.0%** | `+20.8%` | `575.2->263.2` | `292 k/s` | Yes | UP! | `{"ecm_wave1": 24, "ecm_wave2": 27, "ecm_wave3": 13, "ecm_stage2_mod60": 6, "lucas_p_plus_1": 1, "ml_cipher_lap_root": 1}` |
| #50 | **51b** | 72 | -0.460 | 99.6% | 90.3% | **91.7%** | `+1.4%` | `404.7->393.6` | `291 k/s` | Saved | UP! | `{"ecm_wave3": 14, "ecm_wave2": 32, "budget_exhausted": 6, "ecm_wave1": 15, "adaptive_mod8_squfof": 1, "lucas_p_plus_1": 3, "ml_cipher_lap_root": 1}` |
| #49 | **51b** | 72 | -0.217 | 99.6% | 87.5% | **87.5%** | `+0.0%` | `431.1->438.0` | `358 k/s` | Yes | - | `{"ecm_wave2": 29, "ecm_wave1": 23, "budget_exhausted": 9, "ecm_wave3": 6, "lucas_p_plus_1": 3, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #48 | **50b** | 72 | -0.385 | 99.6% | 90.3% | **90.3%** | `+0.0%` | `396.0->403.1` | `320 k/s` | Saved | UP! | `{"ecm_wave2": 36, "ecm_wave3": 13, "budget_exhausted": 7, "ecm_wave1": 13, "ml_cipher_lap_root": 1, "lucas_p_plus_1": 2}` |
| #47 | **49b** | 72 | -0.288 | 99.7% | 93.1% | **94.4%** | `+1.4%` | `346.5->334.8` | `313 k/s` | Saved | UP! | `{"ecm_wave2": 27, "ecm_wave1": 22, "ecm_wave3": 12, "adaptive_mod8_squfof": 3, "budget_exhausted": 4, "pollard_p_minus_1": 1, "lucas_p_plus_1": 2, "ml_cipher_lap_root": 1}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 60 | `(92880804868062751607, 19045404907974856259) -> 5554729927*16721029841` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 59 | `(94314147134525714839, 38427343646311955998) -> 393853777*239464879207` |
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 57 | `(52108475393364851687, 2101432064880115841) -> 193447*269368226921921` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 56 | `(84722882705831666419, 52893072890492483741) -> 260451397*325292487127` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 56 | `(37634192002682888267, 35468314867570163753) -> 59497*632539321355411` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 56 | `(41394279476055703907, 31803619809417981452) -> 1468079801*28196205307` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 54 | `(1.00857168500019e+19, 2782323522606676734) -> 120864967*83446155659` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 52 | `(116884377604158595787, 101795642601793818980) -> 1023155051*114239163937` |
| `23` | `13` | `1` | `(7, 29)` | 97.2% | 52 | `(34275441271121361023, 7375292520911169406) -> 934387*36682275407429` |
| `19` | `23` | `1` | `(7, 7)` | 95.4% | 51 | `(143757655313189157169, 52621190567216788157) -> 2405264347*59767923427` |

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
| #66 | `BLIND_FINAL_TEST` | `(29, 134629020879817789379, 10485814098808920156)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[15, 17] | `ecm_wave3` (767p) | `m=122161117502814297364, d=125344260736824348509` | `[dcbef714]` `1549883239*86863976261, d=125344260736824348509, m=122161117502814297364` | **OK** |
| #66 | `BLIND_FINAL_TEST` | `(3, 75062692537461635521, 61558672824500447620)` | elim=99.9%, sq_k=[17, 13, 21], lucas_P=[21, 24] | `ecm_paired_mod120` (1226p) | `m=66637102167168300266, d=50041794898016094667` | `[4a306347]` `394978421*190042515101, d=50041794898016094667, m=66637102167168300266` | **OK** |
| #66 | `BLIND_PRACTICE` | `(11, 75822494413382671313, 75076409322069695525)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[7, 9] | `ecm_wave3` (884p) | `m=38178949904134579554, d=13785908048012106491` | `[0230a03e]` `509537351*148806548263, d=13785908048012106491, m=38178949904134579554` | **OK** |
| #66 | `BLIND_PRACTICE` | `(7, 75281430314014612981, 24767223816996573320)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[19, 20] | `parallel3_lucas_pm1_pp1` (1130p) | `m=56365690248555699646, d=43017960152193985543` | `[6d9275bc]` `1635130711*46040007571, d=43017960152193985543, m=56365690248555699646` | **OK** |
| #66 | `OPEN_BOOK_TRAIN` | `(7, 133413681860905026541, 124221660121430763253)` | Learned: p%210=17, q%210=143, ln(q/p)=4.92 | `open_book_fit` (0p) | `m=113034512575668634759, d=95295486946024367223` | `[OPEN (Tr]` `984703037*135486209393, d=95295486946024367223, m=113034512575668634759` | **OK** |
| #65 | `BLIND_FINAL_TEST` | `(7, 61684443677377269071, 47296442935855096775)` | elim=99.7%, sq_k=[35, 39, 23], lucas_P=[11, 12] | `ecm_wave3` (527p) | `m=52226014963503195561, d=17624126758563371143` | `[3af87f68]` `3214191451*19191278621, d=17624126758563371143, m=52226014963503195561` | **OK** |
| #65 | `BLIND_FINAL_TEST` | `(7, 48221803464223050197, 27147647782719468715)` | elim=99.7%, sq_k=[65, 57, 77], lucas_P=[3, 4] | `ecm_stage2_mod60` (826p) | `m=24161932315915165063, d=13777658113911575863` | `[ee8e6e55]` `744298757*64788235921, d=13777658113911575863, m=24161932315915165063` | **OK** |
| #65 | `BLIND_PRACTICE` | `(257, 44368446994572155993, 29984266742905895026)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[10, 11] | `ecm_wave2` (174p) | `m=9332258974488120482, d=40915647002947843793` | `[a267cdf4]` `15981893*2776169693701, d=40915647002947843793, m=9332258974488120482` | **OK** |
| #65 | `BLIND_PRACTICE` | `(11, 67634532432279493357, 23394868954200555477)` | elim=99.7%, sq_k=[85, 77, 105], lucas_P=[5, 6] | `ecm_stage2_mod60` (892p) | `m=35295442058619830424, d=61485938557936942051` | `[dc9ab815]` `4987180889*13561676213, d=61485938557936942051, m=35295442058619830424` | **OK** |
| #65 | `OPEN_BOOK_TRAIN` | `(29, 59574223653680872783, 52504822640052078838)` | Learned: p%210=193, q%210=181, ln(q/p)=5.96 | `open_book_fit` (0p) | `m=11653982292612521440, d=14379984983006842109` | `[OPEN (Tr]` `391263163*152261263741, d=14379984983006842109, m=11653982292612521440` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 67b | `gemini_hydrogen` | High-Power Stage-1 Coverage for Balanced 67-bit Semiprimes | Including (512, 729, 625, 343, 121, 169, 289) in W1 adds only +2 ECM probes/curve while closing Stage-2 wheel blind spots at powers of 2, 3, 5, 7, 11, 13, 17. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `gemini_hydrogen` | Dual-Curve Mod-120 & 3-Way Mod-210 Parallel Giant-Stepping | Packing two Montgomery Mod-120 curves (13 % ops/step) or three Lucas V_k sequences (p-1, p+1 non-res, p+1 res; 10 % ops/step) into one metered loop halves Stage-2 probe overhead and resolves Jacobi-sign blind spots in p+1. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `gemini_hydrogen` | Mod-210 Montgomery & Lucas Stage 2 Wheel Compression | Grouping the 24 half-residues coprime to 210 (1 and primes 11..103) into 6 quartic % n products keeps giant-step loop cost at 11 % ops (ECM) and 8 % ops (Lucas), reaching B2=9,343 in ~74 probes vs Mod-60's B2=3,900 in ~80 probes. | `+12.5%` | `+9.7%` | **VERIFIED** |
| 67b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_19`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.0 probes | `+0.0%` | `-1.4%` | **REJECTED** |
| 66b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 65b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 64b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.7 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 63b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 62b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 61b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -8.1 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 60b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_79`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.7 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 59b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -7.7 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #66 | 67b | `(29, 95807801712058439737, 85375922169418207691)` | `2.768` | `7309.222` | 2046 | `budget_exhausted` |
| #65 | 66b | `(17, 54256042071973353971, 45077297008545989368)` | `47.349` | `4633.236` | 2048 | `budget_exhausted` |
| #65 | 66b | `(11, 50706830830706634193, 25902873550967077950)` | `1.759` | `7881.357` | 2048 | `budget_exhausted` |
| #65 | 66b | `(29, 49211451710268709811, 22481967560755924658)` | `1347.662` | `132.060` | 2048 | `budget_exhausted` |
| #65 | 66b | `(11, 71694480142244836453, 3315963492933622260)` | `3.310` | `42.123` | 2048 | `budget_exhausted` |
| #64 | 65b | `(17, 35440281275330954549, 29399609243741118926)` | `17.952` | `21.873` | 2048 | `budget_exhausted` |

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
