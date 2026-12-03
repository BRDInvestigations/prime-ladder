# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`117-bit` RSA** (`n <= 166,153,499,473,114,484,112,975,882,535,043,071`, ~`36` digits) | **Interactive Decrypt Limit:** `14 UTF-8 char(s) (or 21 B42)` OR integer `<= 83,076,749,736,557,242,056,487,941,267,521,535`
- **Active Stage Blind Score:** `100.0%` accuracy | `570.2` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `3` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.458, "b2": 0.417, "b3": 0.472, "b4": 0.5, "b5": 0.292, "b6": 0.472, "b7": 0.528, "b8": 0.597, "b9": 0.403, "b10": 0.556, "b11": 0.5, "b12": 0.486, "b13": 0.583}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `18` API calls vs `117` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `135` cycles | `9` user tests | `5184` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `24842` Mod-210 wheel rules (`47320` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#9` | arch=`L630x4 / E420` | order=`siqs_adaptive` | `b1_ch=30` | `lk=120` | `w3=4` | extra_b=`2` | `stall=0`

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
| #9 | `DECRYPT_PUBLIC_KEY` | key=(65537,176015158972009787971991), c=60269060862314256017016 | `(65537, 176015158972009787971991, 60269060862314256017016)` | `ecm6_mod420_stage2` (1051p) | 1833250015800909259116 (`' Q7T9VFGWZAWQW'`) | `151395006045509387013473` | External (pow(m,e,n)==c) | **PASS** |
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
| #135 | **116b** | 72 | -0.424 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `467.7->461.2` | `3 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 70, "ml_cipher_lap_root": 2}` |
| #134 | **115b** | 72 | -0.085 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `492.3->486.6` | `3 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 71, "ml_cipher_lap_root": 1}` |
| #133 | **114b** | 72 | -0.246 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `500.0->499.6` | `3 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 72}` |
| #132 | **113b** | 72 | -0.129 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `394.5->394.0` | `4 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 70, "ml_cipher_lap_root": 2}` |
| #131 | **112b** | 72 | -0.211 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `364.2->357.9` | `8 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 69, "ml_cipher_lap_root": 3}` |
| #130 | **111b** | 72 | -0.075 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `352.9->352.7` | `8 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 72}` |
| #129 | **110b** | 72 | -0.296 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `323.9->320.1` | `8 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 70, "ml_cipher_lap_root": 2}` |
| #128 | **109b** | 72 | -0.249 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `300.9->292.1` | `10 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 68, "ml_cipher_lap_root": 4}` |
| #127 | **108b** | 72 | -0.123 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `296.3->286.0` | `11 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 69, "ml_cipher_lap_root": 3}` |
| #126 | **107b** | 72 | -0.114 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `281.4->278.0` | `11 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 70, "ml_cipher_lap_root": 2}` |
| #125 | **106b** | 72 | -0.266 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `246.3->246.0` | `12 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 72}` |
| #124 | **105b** | 72 | -0.310 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `237.2->236.8` | `14 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 72}` |
| #123 | **104b** | 72 | -0.215 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `207.9->207.4` | `15 k/s` | Saved | UP! | `{"siqs_entangle_gf2": 71, "ml_cipher_lap_root": 1}` |
| #122 | **104b** | 72 | -0.029 | 99.6% | 19.4% | **87.5%** | `+68.1%` | `1908.5->1379.7` | `13 k/s` | Saved | - | `{"qs_entangle_gf2": 62, "budget_exhausted": 9, "ml_cipher_lap_root": 1}` |
| #121 | **104b** | 72 | -0.265 | 99.6% | 13.9% | **83.3%** | `+69.4%` | `1852.9->1501.4` | `13 k/s` | Saved | - | `{"qs_entangle_gf2": 58, "budget_exhausted": 12, "ml_cipher_lap_root": 2}` |
| #120 | **103b** | 72 | -0.229 | 99.6% | 25.0% | **90.3%** | `+65.3%` | `1748.9->1245.6` | `15 k/s` | Saved | UP! | `{"qs_entangle_gf2": 59, "budget_exhausted": 7, "ml_cipher_lap_root": 4, "ecm_wave2": 1, "ecm_wave3": 1}` |
| #119 | **103b** | 72 | -0.284 | 99.6% | 36.1% | **86.1%** | `+50.0%` | `1711.1->1339.0` | `14 k/s` | Saved | - | `{"qs_entangle_gf2": 60, "budget_exhausted": 10, "ml_cipher_lap_root": 1, "ecm_wave3": 1}` |
| #118 | **102b** | 72 | -0.354 | 99.6% | 26.4% | **91.7%** | `+65.3%` | `1816.7->1271.2` | `14 k/s` | Saved | UP! | `{"qs_entangle_gf2": 65, "budget_exhausted": 6, "ml_cipher_lap_root": 1}` |
| #117 | **101b** | 72 | -0.511 | 99.6% | 41.7% | **93.1%** | `+51.4%` | `1750.0->1201.1` | `17 k/s` | Saved | UP! | `{"qs_entangle_gf2": 64, "ecm_wave3": 1, "budget_exhausted": 5, "ml_cipher_lap_root": 2}` |
| #116 | **100b** | 72 | -0.218 | 99.6% | 47.2% | **98.6%** | `+51.4%` | `1781.4->1088.3` | `14 k/s` | Saved | UP! | `{"qs_entangle_gf2": 70, "ecm_wave2": 1, "budget_exhausted": 1}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `17` | `-1` | `(7, 11)` | 97.1% | 103 | `(73205175517134135297178387454820557, 31168230480092637591180885036759561) -> 96502874725868617*758580257065758821` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 102 | `(68700638084856181949057457162617057, 67403374420160363032870942766067408) -> 56359575049721*1218970122188603595817` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 102 | `(26646128247789711095134309356209747, 9309696989723097806163139684253559) -> 16053746197*1659807494201517498622151` |
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 102 | `(11102775702075106646408744267941247, 181794706524958183149090706803064) -> 28808779610960467*385395558298866341` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 100 | `(23804421588200973793417375438396999, 8595923882507019301082239916511991) -> 10174407187551487*2339637204349947577` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 98 | `(21021526095004509022936658169127159, 6252587997104415870399491584500835) -> 19144841977*1098025573690244987021167` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 98 | `(11743843884110285907254703163952719, 8027855895715028944748813065195523) -> 42073637258637487*279125947963991137` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 97 | `(43376280482883281212831358172606587, 41406161948742090972182432676812938) -> 9097448679998797*4767960997488036071` |
| `23` | `257` | `1` | `(11, 13)` | 96.7% | 95 | `(37671683984749999187260681083793703, 3023514066023402949652523836355284) -> 40460273732237501*931078327202081203` |
| `17` | `23` | `1` | `(11, 7)` | 97.0% | 93 | `(65895154802501759137400407233206387, 11711574628000598995359195044051401) -> 10990805088133631*5995480246815252877` |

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
| #135 | `BLIND_FINAL_TEST` | `(23, 52414423497901691781060134126130553, 47339586921347795975887317720206081)` | elim=99.6%, sq_k=[30, 70, 39], lucas_P=[3, 9] | `siqs_entangle_gf2` (450p) | `m=25416161330398578818047001254054659, d=15952215847113122417305983562078199` | `[e42d5b46]` `214558596157*244289552768830720706029, d=15952215847113122417305983562078199, m=25416161330398578818047001254054659` | **OK** |
| #135 | `BLIND_FINAL_TEST` | `(13, 54366264919567781997891306220748699, 26695985440409883619279626210393520)` | elim=99.6%, sq_k=[37, 11, 14], lucas_P=[5, 6] | `siqs_entangle_gf2` (418p) | `m=52035055328484020768973003550862239, d=41820203784282908821468887547115797` | `[f4637279]` `139078606936846237*390903145472651927, d=41820203784282908821468887547115797, m=52035055328484020768973003550862239` | **OK** |
| #135 | `BLIND_PRACTICE` | `(257, 45731245258829787652719362274459037, 37661765986652716922874556815117344)` | elim=99.6%, sq_k=[85, 23, 14], lucas_P=[3, 6] | `siqs_entangle_gf2` (439p) | `m=44906866506517061180030359602090188, d=2669138828336368902922397194557413` | `[74fbde9f]` `155810973415634599*293504650258740763, d=2669138828336368902922397194557413, m=44906866506517061180030359602090188` | **OK** |
| #135 | `BLIND_PRACTICE` | `(257, 47427328872335422275741061621090487, 31572187020589414044171846382912305)` | elim=99.6%, sq_k=[6, 21, 105], lucas_P=[3, 9] | `siqs_entangle_gf2` (466p) | `m=2409982566164971562846893341801517, d=31003078795923543555859213653257537` | `[ca822677]` `32794776355103429*1446185464379753803, d=31003078795923543555859213653257537, m=2409982566164971562846893341801517` | **OK** |
| #135 | `OPEN_BOOK_TRAIN` | `(257, 48862276303691583491939506662882233, 11883450939020761587169137982038888)` | Learned: p%210=61, q%210=83, ln(q/p)=0.57 | `open_book_fit` (0p) | `m=45480282172003742106882894626286064, d=41827629520669837614955631705878193` | `[OPEN (Tr]` `166557706673465791*293365448405731463, d=41827629520669837614955631705878193, m=45480282172003742106882894626286064` | **OK** |
| #134 | `BLIND_FINAL_TEST` | `(257, 39395271479293032974455065002038789, 32971873081353668516274968261258027)` | elim=99.6%, sq_k=[51, 41, 34], lucas_P=[5, 6] | `siqs_entangle_gf2` (319p) | `m=21984313072837803670801291403294366, d=22380193136096428690022448649274265` | `[f5340fe6]` `8992360432035443*4380971134002445223, d=22380193136096428690022448649274265, m=21984313072837803670801291403294366` | **OK** |
| #134 | `BLIND_FINAL_TEST` | `(17, 40599042131712852789102540067225187, 10107830840942360651675823113481826)` | elim=99.6%, sq_k=[47, 3, 91], lucas_P=[3, 6] | `siqs_entangle_gf2` (376p) | `m=29464813872406073973262392809355867, d=21493610539680928889308404341293793` | `[24334ed2]` `33708052571*1204431553742187047839897, d=21493610539680928889308404341293793, m=29464813872406073973262392809355867` | **OK** |
| #134 | `BLIND_PRACTICE` | `(13, 37856610501954153782361170108637433, 19826488113285171719937205174682611)` | elim=99.6%, sq_k=[34, 77, 13], lucas_P=[3, 5] | `siqs_entangle_gf2` (459p) | `m=18588407985355721500937619989918447, d=20384328731821466020703861596774517` | `[b26a5775]` `14636698611059093*2586417299960711381, d=20384328731821466020703861596774517, m=18588407985355721500937619989918447` | **OK** |
| #134 | `BLIND_PRACTICE` | `(23, 38217324400142427834914987178686837, 9556099339761242850006257610964543)` | elim=99.6%, sq_k=[47, 30, 6], lucas_P=[3, 4] | `siqs_entangle_gf2` (386p) | `m=19603765150300545500123860758937252, d=24924341948333044058391185323862087` | `[28e6616a]` `481538201*79365093612048502533893437, d=24924341948333044058391185323862087, m=19603765150300545500123860758937252` | **OK** |
| #134 | `OPEN_BOOK_TRAIN` | `(257, 38453254984591443123327770961411737, 12715786736299317117995042056434775)` | Learned: p%210=139, q%210=53, ln(q/p)=4.86 | `open_book_fit` (0p) | `m=16868156571395033904812425104648824, d=34712665978308226789473500154692129` | `[OPEN (Tr]` `17298984198103159*2222862021505740143, d=34712665978308226789473500154692129, m=16868156571395033904812425104648824` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 116b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 6.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 115b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_31`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 5.7 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 114b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 113b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 112b | `python_ml` | Compression + ECM + Lucas + Atlas (`frac_below_ceil_sq`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 6.3 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 111b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_89`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 110b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 3.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 109b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 8.8 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 108b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_59`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 10.3 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 107b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_79`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 3.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 106b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 105b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_41`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.3 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #122 | 104b | `(7, 17487253085445591012764543554087, 1693792252179598257828571697126)` | `60.692` | `1628.656` | 2023 | `budget_exhausted` |
| #122 | 104b | `(17, 17119002226873886517654737438467, 82134022993476256861863554115)` | `1.129` | `1159.693` | 2023 | `budget_exhausted` |
| #122 | 104b | `(257, 13624032704058066497340160887017, 1582669215041533226565454786342)` | `173.606` | `270675.095` | 2023 | `budget_exhausted` |
| #122 | 104b | `(17, 19626228458122195050114027092123, 11688148907832813529566466599173)` | `1.165` | `512.453` | 2023 | `budget_exhausted` |
| #122 | 104b | `(23, 15942330206103477119374001716667, 1023883117034977248168058368879)` | `6589462908489391.000` | `4886.521` | 2023 | `budget_exhausted` |
| #121 | 104b | `(13, 13523602664246895526897815332861, 4011771095727304033113682047311)` | `185.353` | `2397.512` | 2023 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #18 [none] — KEPT CURRENT)
- **Rationale & Cost:** Guard caught: Background call capped at 240s. (`0` tokens, `0` thinking, **`£0.0000`**)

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
_MOD420_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 121, 127, 131, 137, 139, 143, 149, 151, 157, 163, 167, 169, 173, 179, 181, 187, 191, 193, 197, 199, 209)
_MOD630_RES = (1, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 121, 127, 131, 137, 139, 143, 149, 151, 157, 163, 167, 169, 173, 179, 181, 187, 191, 193, 197, 199, 209, 211, 221, 223, 227, 229, 233, 239, 241, 247, 251, 253, 257, 263, 269, 271, 277, 281, 283, 289, 293, 299, 307, 311, 313)
_T16_CURVES = ((83521, 57600, 18, 1), (62742241, 38937600, 32, 9))
_DEF_VANGUARD = (6, 23, 11, 17)
_DEF_BATCH_B = (29, 37, 7, 13, 19, 31)
_DEF_BATCH_C = (41, 43, 47, 53, 59, 61)


def _pxz48(x: int, z: int, b: list[tuple[int, int]], n: int) -> int:
    p0 = ((x * b[0][1] - z * b[0][0]) * (x * b[1][1] - z * b[1][0]) * (x * b[2][1] - z * b[2][0]) * (x * b[3][1] - z * b[3][0]) * (x * b[4][1] - z * b[4][0]) * (x * b[5][1] - z * b[5][0]) * (x * b[6][1] - z * b[6][0]) * (x * b[7][1] - z * b[7][0]) * (x * b[8][1] - z * b[8][0]) * (x * b[9][1] - z * b[9][0]) * (x * b[10][1] - z * b[10][0]) * (x * b[11][1] - z * b[11][0])) % n
    p1 = ((x * b[12][1] - z * b[12][0]) * (x * b[13][1] - z * b[13][0]) * (x * b[14][1] - z * b[14][0]) * (x * b[15][1] - z * b[15][0]) * (x * b[16][1] - z * b[16][0]) * (x * b[17][1] - z * b[17][0]) * (x * b[18][1] - z * b[18][0]) * (x * b[19][1] - z * b[19][0]) * (x * b[20][1] - z * b[20][0]) * (x * b[21][1] - z * b[21][0]) * (x * b[22][1] - z * b[22][0]) * (x * b[23][1] - z * b[23][0])) % n
    p2 = ((x * b[24][1] - z * b[24][0]) * (x * b[25][1] - z * b[25][0]) * (x * b[26][1] - z * b[26][0]) * (x * b[27][1] - z * b[27][0]) * (x * b[28][1] - z * b[28][0]) * (x * b[29][1] - z * b[29][0]) * (x * b[30][1] - z * b[30][0]) * (x * b[31][1] - z * b[31][0]) * (x * b[32][1] - z * b[32][0]) * (x * b[33][1] - z * b[33][0]) * (x * b[34][1] - z * b[34][0]) * (x * b[35][1] - z * b[35][0])) % n
    p3 = ((x * b[36][1] - z * b[36][0]) * (x * b[37][1] - z * b[37][0]) * (x * b[38][1] - z * b[38][0]) * (x * b[39][1] - z * b[39][0]) * (x * b[40][1] - z * b[40][0]) * (x * b[41][1] - z * b[41][0]) * (x * b[42][1] - z * b[42][0]) * (x * b[43][1] - z * b[43][0]) * (x * b[44][1] - z * b[44][0]) * (x * b[45][1] - z * b[45][0]) * (x * b[46][1] - z * b[46][0]) * (x * b[47][1] - z * b[47][0])) % n
    return (p0 * p1 * p2 * p3) % n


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
    return tuple(out[:need]) if len(out) >= need else fallback[:need]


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


def _run_vanguard_s1(
    sigmas: tuple[int, ...], kw1: int, kw2: int, kw3_ecm: int,
    p_w3_ecm: tuple[int, ...], n: int, budget: ProbeBudget,
) -> tuple[int, str, list[tuple[int, int, int]]]:
    c_w1 = (kw1.bit_length() + 11) // 12
    pool: list[tuple[int, int, int]] = []
    for an, ad, x0, z0 in _T16_CURVES:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        g0 = budget.gcd(ad, n)
        if 1 < g0 < n:
            return g0, "ecm_wave1", pool
        if g0 != 1:
            continue
        a24 = (an * pow(ad, -1, n)) % n
        x1, z1 = budget.ecm_mul(x0, z0, kw1, a24, n)
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, "ecm_wave1", pool
        if g == n:
            f = _split_ecm_wave(x0, z0, a24, _P_W1, n, budget)
            if 1 < f < n:
                return f, "ecm_wave1", pool
        elif g == 1:
            pool.append((x1, z1, a24))
    for sig in sigmas:
        if budget.used + c_w1 + 3 > budget.limit:
            break
        x, z, a24 = budget.ecm_curve(sig, n)
        if x == 0:
            if 1 < z < n:
                return z, "ecm_wave1", pool
            continue
        if z == 0:
            continue
        x1, z1 = budget.ecm_mul(x, z, kw1, a24, n)
        g = budget.gcd(z1, n)
        if 1 < g < n:
            return g, "ecm_wave1", pool
        if g == n:
            f = _split_ecm_wave(x, z, a24, _P_W1, n, budget)
            if 1 < f < n:
                return f, "ecm_wave1", pool
        elif g == 1:
            pool.append((x1, z1, a24))
    hit, pool = _advance_ecm_wave(pool, kw2, _P_W2, n, budget)
    if hit:
        return hit, "ecm_wave2", pool
    if kw3_ecm > 1:
        hit, pool = _advance_ecm_wave(pool, kw3_ecm, p_w3_ecm, n, budget)
        if hit:
            return hit, "ecm_wave3", pool
    return 0, "", pool


def _build_3curve_mod420_babies(
    c0: tuple[int, int, int], c1: tuple[int, int, int], c2: tuple[int, int, int],
    n: int, budget: ProbeBudget,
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
    for m in range(2, 36):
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
        if (6 * m - 1) in _MOD420_RES:
            b0.append((mxc0, mzc0)); b1.append((mxc1, mzc1)); b2.append((mxc2, mzc2))
            za = (za * mzc0 * mzc1 * mzc2) % n
        if (6 * m + 1) in _MOD420_RES:
            b0.append((pxc0, pzc0)); b1.append((pxc1, pzc1)); b2.append((pxc2, pzc2))
            za = (za * pzc0 * pzc1 * pzc2) % n
    return b0, b1, b2, za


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
    b0, b1, b2, za0 = _build_3curve_mod420_babies(c0, c1, c2, n, budget)
    b3, b4, b5, za1 = _build_3curve_mod420_babies(c3, c4, c5, n, budget)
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
    gb = budget.gcd((za0 * za1 * zS0 * zc0 * zS1 * zc1 * zS2 * zc2 * zS3 * zc3 * zS4 * zc4 * zS5 * zc5) % n, n)
    if 1 < gb < n:
        return gb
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
        if (base + 1) in _MOD630_RES: bA.append(nA0); bB.append(nB0)
        if (base + 7) in _MOD630_RES: bA.append(nA1); bB.append(nB1)
        if (base + 11) in _MOD630_RES: bA.append(nA2); bB.append(nB2)
        if (base + 13) in _MOD630_RES: bA.append(nA3); bB.append(nB3)
        if (base + 17) in _MOD630_RES: bA.append(nA4); bB.append(nB4)
        if (base + 19) in _MOD630_RES: bA.append(nA5); bB.append(nB5)
        if (base + 23) in _MOD630_RES: bA.append(nA6); bB.append(nB6)
        if (base + 29) in _MOD630_RES: bA.append(nA7); bB.append(nB7)
    return bA, bB


def _lucas_mod630_stage2(v_list: list[int], n: int, k_max: int, budget: ProbeBudget) -> int:
    if len(v_list) < 4 or budget.used + 60 >= budget.limit:
        return 0
    b0, b1 = _build_2stream_mod630_babies(v_list[0], v_list[1], n, budget)
    b2, b3 = _build_2stream_mod630_babies(v_list[2], v_list[3], n, budget)
    if len(b0) < 72 or len(b2) < 72 or budget.used + 16 >= budget.limit:
        return 0
    vS0, vc0 = budget.lucas_v(v_list[0], 630, n), budget.lucas_v(v_list[0], 1260, n)
    vS1, vc1 = budget.lucas_v(v_list[1], 630, n), budget.lucas_v(v_list[1], 1260, n)
    vS2, vc2 = budget.lucas_v(v_list[2], 630, n), budget.lucas_v(v_list[2], 1260, n)
    vS3, vc3 = budget.lucas_v(v_list[3], 630, n), budget.lucas_v(v_list[3], 1260, n)
    vp0, vp1, vp2, vp3 = vS0, vS1, vS2, vS3
    prod, steps = 1, 0
    sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3
    for k in range(2, k_max + 1):
        if budget.used + 2 >= budget.limit:
            break
        budget.step()
        p01 = (_pv72(vc0, b0, n) * _pv72(vc1, b1, n)) % n
        p23 = (_pv72(vc2, b2, n) * _pv72(vc3, b3, n)) % n
        prod = (prod * p01 * p23) % n
        steps += 1
        if (steps & 15) == 0 or k == k_max:
            g = budget.gcd(prod, n)
            if 1 < g < n:
                return g
            if g == n:
                for spx, scx, bx, vSx in ((sp0, sc0, b0, vS0), (sp1, sc1, b1, vS1), (sp2, sc2, b2, vS2), (sp3, sc3, b3, vS3)):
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
        if steps == 0:
            sp0, sc0, sp1, sc1, sp2, sc2, sp3, sc3 = vp0, vc0, vp1, vc1, vp2, vc2, vp3, vc3
    return 0


def _run_lucas_phase(
    kw1: int, kw2: int, kw3_full: int, kw4: int,
    seeds: tuple[int, ...], lucas_k_max: int, n: int, budget: ProbeBudget,
) -> tuple[int, str]:
    k_b1 = kw1 * kw2 * kw3_full * kw4 * (19 * 23 * 29 * 31)
    k_cost = (k_b1.bit_length() + 15) // 16
    if budget.used + k_cost * (len(seeds) + 1) + 14 > budget.limit:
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
        hit = _lucas_mod630_stage2(v_list, n, lucas_k_max, budget)
        if 1 < hit < n:
            return hit, "lucas_mod630_stage2"
    return 0, ""


def _scale_compression_params(
    n_bits: int, ks_score: float, fb_scale: float, w_scale: float, use_siqs: bool,
) -> tuple[int, int, int]:
    """
    Continuous subexponential scaling law (72b -> 140b+) with public KS-Entanglement boost:
    Low-resonance keys (ks_score < 4.45, r = -0.676) automatically get a wider factor base & sieve.
    """
    if not use_siqs:
        fb = int(1100.0 * math.exp(0.062 * max(0, n_bits - 74)))
        hw = int(14000.0 * math.exp(0.052 * max(0, n_bits - 74)))
        mb = min(90, 28 + max(0, n_bits - 74) * 2)
    else:
        fb = int(3400.0 * math.exp(0.063 * max(0, n_bits - 96)))
        hw = int(26000.0 * math.exp(0.032 * max(0, n_bits - 96)))
        mb = min(320, 75 + max(0, n_bits - 96) * 6)

    if ks_score < 4.45:
        fb = int(fb * 1.12)
        hw = int(hw * 1.08)
    elif ks_score > 5.35:
        fb = int(fb * 0.92)

    fb = max(600, min(28000, int(fb * fb_scale)))
    hw = max(8000, min(90000, int(hw * w_scale)))
    return fb, hw, mb


def _run_entangle_compression(
    n: int, n_bits: int, fb_scale: float, w_scale: float,
    siqs_min_bits: int, lp_mult: int, budget: ProbeBudget,
) -> tuple[int, str]:
    if budget.limit - budget.used < 60:
        return 0, ""
    k_ent, ks_sc = budget.qs_entangle_k(n, 255)
    use_siqs = n_bits >= siqs_min_bits
    fb_b, hw, max_u = _scale_compression_params(n_bits, ks_sc, fb_scale, w_scale, use_siqs)
    if use_siqs:
        hit = budget.siqs_compress_factor(n, k=k_ent, fb_bound=fb_b, half_width=hw, max_polys=max_u, lp_mult=lp_mult)
        if 1 < hit < n:
            return hit, "siqs_entangle_gf2"
    else:
        hit = budget.qs_compress_factor(n, k=k_ent, fb_bound=fb_b, half_width=hw, max_blocks=max_u)
        if 1 < hit < n:
            return hit, "qs_entangle_gf2"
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

    # v10.0 Autonomous Genome Parameters (SIQS Multiple-Polynomial + Entanglement Auto-Scaler)
    qs_mode = str(gmap.get("qs_mode") or "siqs_adaptive")
    qs_min_bits = max(50, min(95, int(gmap.get("qs_min_bits", 72))))
    siqs_min_bits = max(84, min(115, int(gmap.get("siqs_min_bits", 94))))
    skip_ecm_bits = max(88, min(130, int(gmap.get("skip_ecm_above_bits", 100))))
    qs_fb_scale = max(0.65, min(1.80, float(gmap.get("qs_fb_scale", 1.0))))
    qs_w_scale = max(0.65, min(1.80, float(gmap.get("qs_width_scale", 1.0))))
    lp_mult = max(40, min(150, int(gmap.get("lp_mult", 85))))
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 30))))
    lucas_k_max = max(60, min(240, int(gmap.get("lucas_k_max", 120))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 4))))
    ecm_k_van = max(35, min(140, int(gmap.get("ecm_k_vanguard", 60))))
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, 4)

    # High-bit Direct SIQS Fast-Path (skips wasted 180-probe ECM Vanguard at >= 100b!)
    if n_bits >= skip_ecm_bits and qs_mode in ("siqs_adaptive", "siqs_direct", "qs_early"):
        hit, tag = _run_entangle_compression(n, n_bits, qs_fb_scale, qs_w_scale, siqs_min_bits, lp_mult, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    kw1 = _build_exp(_W1_CHUNKS, budget)
    kw2 = _build_exp(_W2_CHUNKS, budget)
    kw3_ecm = _build_exp(_W3_CHUNKS[:ecm_w3_n], budget)
    p_w3_ecm = _P_W3[:ecm_w3_n * 4]
    kw3_tail = _build_exp(_W3_CHUNKS[ecm_w3_n:], budget) if ecm_w3_n < len(_W3_CHUNKS) else 1
    kw3_full = kw3_ecm * kw3_tail
    kw4 = _build_exp(_W4_EXT_CHUNKS[:lucas_b1_n], budget)

    raw_seeds = hints.get("lucas_seeds") or (3, 4, 5)
    seeds = tuple(raw_seeds)[:3] if len(raw_seeds) >= 3 else (3, 4, 5)

    # Phase 1: Fast Vanguard 6-Curve Stage 1 (snaps small/unbalanced primes on <100b keys)
    hit, tag, vanguard = _run_vanguard_s1(v_sigs, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
    if hit:
        return _solve(hit, tag) or (None, None, "budget_exhausted")

    # Phase 2: Early SIQS/QS Compression (when qs_mode is siqs_adaptive / qs_early)
    if n_bits >= qs_min_bits and n_bits < skip_ecm_bits and qs_mode in ("siqs_adaptive", "qs_early", "siqs_direct"):
        hit, tag = _run_entangle_compression(n, n_bits, qs_fb_scale, qs_w_scale, siqs_min_bits, lp_mult, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    # Phase 3: Mod-630 Lucas + Pollard p-1
    hit, tag = _run_lucas_phase(kw1, kw2, kw3_full, kw4, seeds, lucas_k_max, n, budget)
    if hit:
        return _solve(hit, tag) or (None, None, "budget_exhausted")

    # Phase 4: Vanguard 6-Curve Mod-420 Stage 2
    if len(vanguard) >= 6 and budget.limit - budget.used >= 115:
        k_ecm = min(ecm_k_van, ((budget.limit - budget.used - 100) * 16) // 17)
        if k_ecm >= 10:
            res = _solve(_ecm6_mod420_stage2(vanguard, n, k_ecm, budget), "ecm6_mod420_stage2")
            if res:
                return res

    # Phase 5: After-Vanguard Compression (when qs_mode == 'after_vanguard')
    if n_bits >= qs_min_bits and qs_mode == "after_vanguard":
        hit, tag = _run_entangle_compression(n, n_bits, qs_fb_scale, qs_w_scale, siqs_min_bits, lp_mult, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    return None, None, "budget_exhausted"
```
