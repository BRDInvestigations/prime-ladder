# Prime Ladder v17.0 (Path B) — Autonomous Self-Optimizing ML, AVX2-SIMD & 4M Runway Report
- **Unlocked AI Stage:** **`209-bit` RSA** (`n <= 822,752,278,660,603,021,077,484,591,278,675,252,491,367,932,816,789,931,674,304,511`, ~`63` digits) | **Interactive Decrypt Limit:** `26 UTF-8 char(s) (or 38 B42)` OR integer `<= 411,376,139,330,301,510,538,742,295,639,337,626,245,683,966,408,394,965,837,152,255`
- **Active Stage Blind Score:** `100.0%` accuracy | `1022.5` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `0.2` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.431, "b2": 0.472, "b3": 0.542, "b4": 0.611, "b5": 0.597, "b6": 0.528, "b7": 0.528, "b8": 0.472, "b9": 0.611, "b10": 0.5, "b11": 0.486, "b12": 0.569, "b13": 0.528}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `18` API calls vs `220` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `238` cycles | `17` user tests | `12024` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `31814` Mod-210 wheel rules (`93862` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#21` | mode=`siqs_v17` | `fb=10280*e^(0.03760*db)*1.28` | `M=26962*e^(0.03994*db)*1.72` | `lp=136` | `r2=16` | `tb=2` | `fm=0.22` | `tr=0.27` | `bg=0.09`
- **Active v17.0 Auto-Ensemble ML Brain (`data/evolved_formula.json`):** `effort=(ks_quad + (ks_quad max w_total))` (**OOS R²=`0.623`** [weights sym=1.00/ridge=0.00/stumps=0.00]) | `tail=tanh(sqrt(ks_quad))` (`r=0.559`) | `blind=(((w1 * d2) * d1) max kn_m8_1)` (`r=0.403`)

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
| #17 | `DECRYPT_PUBLIC_KEY` | key=(65537,25711008708200184435297509842714393644293701630872116558634509), c=5524519523696700889861141620309138107314966083111116180905382 | `(65537, 25711008708200184435297509842714393644293701630872116558634509, 5524519523696700889861141620309138107314966083111116180905382)` | `siqs_c192_v16_2lp` (1146p) | 427456961689272263512950094222544715 (`'UTF-8: RSA_205_TEST_OK'`) | `4059653601972252445739942808677595926634753128091207787552337` | External (pow(m,e,n)==c) | **PASS** |
| #16 | `INPUT_GUARD` | pub='65537, 128555043540974447041991086844397932735974135819742858146923' msg='984756102938475610293847561029384756102938475610293847561029' | `(0, 0, 0)` | `input_guard` (0p) | None | `None (Root)` | Ciphertext c=984756102938475610293847561029384756102938475610293847561029 must satisfy 1 < c < n (128555043540974447041991086844397932735974135819742858146923). | **GUARD/FAIL** |
| #15 | `DECRYPT_PUBLIC_KEY` | key=(65537,257110087081948894083982173688795865471948271639485716293847), c=194827163540918273645019283746550192837465102938475610293847 | `(65537, 257110087081948894083982173688795865471948271639485716293847, 194827163540918273645019283746550192837465102938475610293847)` | `siqs_c128_2lp` (26p) | 188179726965240629053247735409105739956585425649941292992210 | `1344017745849242196500685449856836255504189132522683469953` | External (pow(m,e,n)==c) | **PASS** |
| #14 | `DECRYPT_PUBLIC_KEY` | key=(65537,803471213131737881008321531430887709855004337385772963705757), c=794147696995665779626921053280871363910724299262278358725548 | `(65537, 803471213131737881008321531430887709855004337385772963705757, 794147696995665779626921053280871363910724299262278358725548)` | `siqs_c128_v15_2lp` (986p) | 6306597225791262899302058875113945961753700 (`'UTF-8: Hello Gemini World'`) | `60134371430049808601947252874852029641997911576829949471873` | External (pow(m,e,n)==c) | **PASS** |
| #13 | `DECRYPT_PUBLIC_KEY` | key=(65537,15162979729919095224732974660218460576193359), c=4148193823891464168811189361674840452998997 | `(65537, 15162979729919095224732974660218460576193359, 4148193823891464168811189361674840452998997)` | `siqs_c128_2lp` (448p) | 9184375800385695660379791503177625679262579 (`'UTF-8: interconnectedness'`) | `12129088138933406290507542231245724861326081` | External (pow(m,e,n)==c) | **PASS** |
| #12 | `DECRYPT_PUBLIC_KEY` | key=(65537,28316327179349207238571343488013542597), c=7302143258687223812522930793668259783 | `(65537, 28316327179349207238571343488013542597, 7302143258687223812522930793668259783)` | `siqs_entangle_gf2` (782p) | 23280452010533855410257338737 (`'UTF-8: K9#xP2@mV7!q'`) | `26117109861759334868821458968378253653` | External (pow(m,e,n)==c) | **PASS** |
| #11 | `DECRYPT_PUBLIC_KEY` | key=(65537,36230935407945378055578232356019403167), c=21149785712664722734287535612486375641 | `(65537, 36230935407945378055578232356019403167, 21149785712664722734287535612486375641)` | `siqs_entangle_gf2` (1090p) | 1797653575384406388089 (`'UTF-8: astronomy'`) | `28962303356681728036069170152509918793` | External (pow(m,e,n)==c) | **PASS** |
| #10 | `DECRYPT_PUBLIC_KEY` | key=(65537,25523080712460224124063109332453863), c=17718559114519828145202485504348330 | `(65537, 25523080712460224124063109332453863, 17718559114519828145202485504348330)` | `siqs_entangle_gf2` (782p) | 1999265664662330307688 (`'UTF-8: labyrinth'`) | `15118268966502981325795515298082273` | External (pow(m,e,n)==c) | **PASS** |
| #9 | `DECRYPT_PUBLIC_KEY` | key=(65537,176015158972009787971991), c=60269060862314256017016 | `(65537, 176015158972009787971991, 60269060862314256017016)` | `ecm6_mod420_stage2` (1051p) | 1833250015800909259116 (`' Q7T9VFGWZAWQW'`) | `151395006045509387013473` | External (pow(m,e,n)==c) | **PASS** |
| #8 | `DECRYPT_BLIND_VAULT` | text_base42: 'LEGEND' | `(7, 772245228739, 95158805628)` | `pollard_p_minus_1` (92p) | 1718260115 (`'LEGEND'`) | `110320492463` | Seal e967ea8b -> d=110320492463, m=1718260115 | **PASS** |
| #7 | `DECRYPT_PUBLIC_KEY` | key=(3,655828759), c=445749591 | `(3, 655828759, 445749591)` | `pollard_rho` (85p) | 28473286 (`'HELLO'`) | `437168811` | External (pow(m,e,n)==c) | **PASS** |
| #6 | `USER_MESSAGE_VAULT` | text_base42: 'CAT' | `(257, 756779, 362707)` | `ml_lehman_warp` (43p) | 7161 (`'CAT'`) | `261473` | da2050985bd53ca8 | **PASS** |
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | NONE (External Key) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | NONE (External Key) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | a79e9d0fbe883450 | **PASS** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #238 | **208b** | 72 | -0.251 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1288.6->1022.5` | `0 k/s` | Saved | UP! | `{"siqs_c192_v16_2lp": 66, "ml_cipher_lap_root": 6}` |
| #237 | **207b** | 72 | -0.787 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1251.1->1091.2` | `0 k/s` | Saved | UP! | `{"siqs_c192_v16_2lp": 70, "ml_cipher_lap_root": 2}` |
| #236 | **206b** | 72 | -0.659 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1287.1->1111.0` | `0 k/s` | Saved | UP! | `{"siqs_c192_v16_2lp": 71, "ml_cipher_lap_root": 1}` |
| #235 | **206b** | 72 | -0.176 | 99.6% | 66.7% | **80.6%** | `+13.9%` | `1779.4->1395.7` | `0 k/s` | Saved | - | `{"siqs_c128_v15_2lp": 54, "ml_cipher_lap_root": 4, "budget_exhausted": 14}` |
| #234 | **206b** | 72 | -0.380 | 99.6% | 48.6% | **77.8%** | `+29.2%` | `1921.8->1615.8` | `0 k/s` | Saved | - | `{"siqs_c128_v15_2lp": 56, "budget_exhausted": 16}` |
| #233 | **206b** | 72 | -0.374 | 99.6% | 56.9% | **66.7%** | `+9.7%` | `1850.3->1620.2` | `0 k/s` | Saved | - | `{"siqs_c128_v15_2lp": 47, "budget_exhausted": 24, "ml_cipher_lap_root": 1}` |
| #232 | **205b** | 72 | -0.623 | 99.6% | 63.9% | **90.3%** | `+26.4%` | `1881.0->1633.0` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 64, "budget_exhausted": 7, "ml_cipher_lap_root": 1}` |
| #231 | **204b** | 72 | -0.328 | 99.6% | 84.7% | **94.4%** | `+9.7%` | `1721.6->1457.3` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 66, "budget_exhausted": 4, "ml_cipher_lap_root": 2}` |
| #230 | **203b** | 72 | -0.307 | 99.6% | 91.7% | **100.0%** | `+8.3%` | `1646.6->1360.4` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 71, "ml_cipher_lap_root": 1}` |
| #229 | **202b** | 72 | -0.200 | 99.6% | 94.4% | **100.0%** | `+5.6%` | `1586.3->1306.7` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 70, "ml_cipher_lap_root": 2}` |
| #228 | **201b** | 72 | -0.188 | 99.6% | 97.2% | **100.0%** | `+2.8%` | `1586.2->1305.6` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 69, "ml_cipher_lap_root": 3}` |
| #227 | **200b** | 72 | -0.320 | 99.6% | 97.2% | **100.0%** | `+2.8%` | `1500.7->1315.3` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 72}` |
| #226 | **199b** | 72 | -0.249 | 99.6% | 98.6% | **100.0%** | `+1.4%` | `1387.0->1221.4` | `0 k/s` | Saved | UP! | `{"siqs_c128_v15_2lp": 70, "ml_cipher_lap_root": 2}` |
| #225 | **198b** | 72 | -1.819 | 99.6% | 90.3% | **91.7%** | `+1.4%` | `1641.9->1568.4` | `0 k/s` | Saved | UP! | `{"budget_exhausted": 6, "siqs_c128_v14_2lp": 65, "ml_cipher_lap_root": 1}` |
| #224 | **197b** | 72 | -0.335 | 99.6% | 97.2% | **98.6%** | `+1.4%` | `1546.1->1489.6` | `0 k/s` | Saved | UP! | `{"siqs_c128_v14_2lp": 71, "budget_exhausted": 1}` |
| #223 | **196b** | 72 | -0.523 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1413.7->1375.4` | `1 k/s` | Saved | UP! | `{"siqs_c128_v14_2lp": 68, "ml_cipher_lap_root": 4}` |
| #222 | **195b** | 72 | -0.339 | 99.6% | 98.6% | **98.6%** | `+0.0%` | `1442.0->1415.4` | `1 k/s` | Saved | UP! | `{"siqs_c128_v14_2lp": 70, "budget_exhausted": 1, "ml_cipher_lap_root": 1}` |
| #221 | **194b** | 72 | -0.368 | 99.7% | 25.0% | **93.1%** | `+68.1%` | `1992.4->1553.2` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 66, "budget_exhausted": 5, "ml_cipher_lap_root": 1}` |
| #220 | **193b** | 72 | -0.255 | 99.6% | 31.9% | **90.3%** | `+58.3%` | `1897.7->1464.3` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 62, "ml_cipher_lap_root": 3, "budget_exhausted": 7}` |
| #219 | **192b** | 72 | -0.160 | 99.6% | 34.7% | **93.1%** | `+58.3%` | `1954.1->1560.3` | `1 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 1, "siqs_c128_v13_2lp": 66, "budget_exhausted": 5}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 174 | `(108864713494131065569214643529236182200357979006339632775473847, 51111787255505113888891698119041108201668116215587778390403283) -> 3391932899263138458255687639457*32095184877560748026785198333271` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 171 | `(70895342895793265817457054332903847908358815749202616989332957, 55331068921197840892592668588608047050860574416631594518395798) -> 31779598683227845044851*2230844498776170368437430502989124369007` |
| `23` | `29` | `1` | `(11, 13)` | 96.9% | 170 | `(98881440021727004807350276943098051147675981488740872496074553, 15164502653631561778259321524752936426420874849041089922813175) -> 9673414587587700150487335295751*10221978922376104116046139962303` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 165 | `(134823708288510859889087152594714136927656579449078135289152859, 105623264098395527861611319528724294172621324021354037036274164) -> 132485968758987127*1017645185761342393956049604760482130009517117` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 164 | `(57099630055586023086227376004848713821510434077670314115243767, 52656488808575536233232252215670178769659565701289106288392631) -> 38663190524458117*1476847339317874402270348167019880905115749451` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 163 | `(1081819944348413235479068915602837050697112964568393061529807, 151532910975066356278686451093709087288985540871923890689546) -> 380192078766423595157925016597*2845456296350257963464325774931` |
| `11` | `257` | `1` | `(1, 11)` | 96.7% | 160 | `(113388107550032581071471619399501005282286844581693121495403881, 99890361674972551553576588352550332846488121694505175124374213) -> 5278804037165944873844667481471*21479885737699738775609177618711` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 160 | `(88714210167181534491900217798464765374176933673891982073393309, 32854056645389523374711685394550723043886235016059461623850997) -> 1413515772035193399017982009247*62761386835783214707608211822147` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 158 | `(141569033319107058384513204947812476634655904181816216088344037, 18072312075676477135986773771911200314045710322949510237206) -> 1885306016327534057299022047871*75090745000047929624302038517147` |
| `17` | `23` | `1` | `(11, 7)` | 97.0% | 157 | `(72242043225588154546763521855417673216699115406032496845374327, 17616285906602600269397438241679863814113057629923897460130247) -> 7209278997466060940078170190381*10020702937281246172802284594867` |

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
| 207b | `python_mdl_genetic` | `siqs_compression_effort` | `(ks_quad + (ks_quad max w_total))` | 0.691 | **0.809** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #238 | `BLIND_FINAL_TEST` | `(29, 242142934818451547934720472974012227274556016527658286926982731, 51407616228843373651069121580354027831538232977157416038463533)` | elim=99.6%, comp_z=-0.31, tail_z=-0.59, blind_z=+0.09 | `siqs_c192_v16_2lp` (1210p) | `m=102770839886836729646427367560206131296270759757971495025386318, d=192044396580151227672364513048286999363135492116464769314955037` | `[5c91a535]` `2945950892134492425164468298479*82195170145218062299282887653989, d=192044396580151227672364513048286999363135492116464769314955037, m=102770839886836729646427367560206131296270759757971495025386318` | **OK** |
| #238 | `BLIND_FINAL_TEST` | `(13, 345925814189239909261735945795958097765121995455515130905138837, 154772702331461019123152558852685970778895903715793177590855229)` | elim=99.6%, comp_z=+0.67, tail_z=+0.38, blind_z=+0.17 | `siqs_c192_v16_2lp` (1082p) | `m=31251119601671588157509702122619265907935040197306104701545787, d=133048390072784580484691512247517311976866499487265352384719877` | `[54db5146]` `224917214597757833681*1538013952413086625268871871410616947033477, d=133048390072784580484691512247517311976866499487265352384719877, m=31251119601671588157509702122619265907935040197306104701545787` | **OK** |
| #238 | `BLIND_PRACTICE` | `(17, 277785655482917079867366503652899789144492446627768880284506313, 12416615557801422439244664872887808676689455010223847107052361)` | elim=99.6%, comp_z=+0.58, tail_z=+0.28, blind_z=+1.07 | `siqs_c192_v16_2lp` (986p) | `m=28239531175854982766374597848740488689317058813448152540564945, d=32680665350931420911026742641449033745428810804867341473663353` | `[5f7546fa]` `130806427303629251*2123639191200583002308347554655590050454738563, d=32680665350931420911026742641449033745428810804867341473663353, m=28239531175854982766374597848740488689317058813448152540564945` | **OK** |
| #238 | `BLIND_PRACTICE` | `(257, 313260217418950747440160584640582776003438383958745215434407399, 148140717332938487307405574696267323166712796160885338672806217)` | elim=99.6%, comp_z=-0.27, tail_z=-0.56, blind_z=-0.37 | `siqs_c192_v16_2lp` (1242p) | `m=53690080468244028149360746964872682528755352303542903773461359, d=227936422791220971872801670535911590360250469533801933302206217` | `[2df3651f]` `984261926557805617986286630093*318269160846742355335267336723843, d=227936422791220971872801670535911590360250469533801933302206217, m=53690080468244028149360746964872682528755352303542903773461359` | **OK** |
| #238 | `OPEN_BOOK_TRAIN` | `(11, 378484568134194106960326713917405410275800018858162197273372517, 95658203157405014531257861362686841811962737692393925325680260)` | Learned: p%210=193, q%210=19, ln(q/p)=0.80 | `open_book_fit` (0p) | `m=143928250695637513695876740753428692909418590723475374957219282, d=275261504097595714152964882848991529117630911772471476825090979` | `[OPEN (Tr]` `13045838430026028555683336602213*29011900627489142458233302270209, d=275261504097595714152964882848991529117630911772471476825090979, m=143928250695637513695876740753428692909418590723475374957219282` | **OK** |
| #237 | `BLIND_FINAL_TEST` | `(17, 103039182189656677009823403233118393656963577538169746844038193, 21553192339091918837430543083972322201683347966901727787279714)` | elim=99.6%, comp_z=-0.16, tail_z=+0.21, blind_z=-0.11 | `siqs_c192_v16_2lp` (1114p) | `m=72127226323883384143946900177773092282497300178408229639900212, d=6061128364097451588813141366651666237565414005030137485338353` | `[ebc36f39]` `2762030810427650055103236306001*37305587541111802602306356980193, d=6061128364097451588813141366651666237565414005030137485338353, m=72127226323883384143946900177773092282497300178408229639900212` | **OK** |
| #237 | `BLIND_FINAL_TEST` | `(5, 104127005619128602513775168965363388233044104302948119335908571, 3500808838389125343622553730545437950045550646034663525154139)` | elim=99.8%, comp_z=-0.06, tail_z=-0.36, blind_z=+0.49 | `siqs_c192_v16_2lp` (1114p) | `m=5452873083070929088210838479414702820355965346818462468372700, d=41650802247651441005510067585972938070933833858917522715307725` | `[058e9a98]` `241705383560990787046057469057*430801350325958664867266490170203, d=41650802247651441005510067585972938070933833858917522715307725, m=5452873083070929088210838479414702820355965346818462468372700` | **OK** |
| #237 | `BLIND_PRACTICE` | `(257, 190755501794594132790764178431898936993461808099299525913257599, 32852648754673281747286701193784773213748865856573729059658448)` | elim=99.6%, comp_z=-0.23, tail_z=-0.52, blind_z=+0.12 | `siqs_c192_v16_2lp` (1242p) | `m=63058686353676374314679291683589089135177849434872933712584492, d=74966169965968900435280863897340127764345230870124229327623441` | `[3256581f]` `3861116050326109268773215483577*49404239424112350209693913623287, d=74966169965968900435280863897340127764345230870124229327623441, m=63058686353676374314679291683589089135177849434872933712584492` | **OK** |
| #237 | `BLIND_PRACTICE` | `(5, 146774643303825991877446110190074404999318613084988771649565283, 20936427610128826855423407761394150887730631747977379656694602)` | elim=99.8%, comp_z=-0.30, tail_z=-0.58, blind_z=-0.04 | `siqs_c192_v16_2lp` (1498p) | `m=121910393285113189612871263484854104754447944407621858671703776, d=88064785982295595126467666113886149305261365066381246015240557` | `[0a133b7e]` `556809584783114780443257591379*263599347631554859572918366572977, d=88064785982295595126467666113886149305261365066381246015240557, m=121910393285113189612871263484854104754447944407621858671703776` | **OK** |
| #237 | `OPEN_BOOK_TRAIN` | `(11, 158578597243686065807517694063191405149167779414180847959950707, 80162976548785625890812268846440647558696313994500396265221076)` | Learned: p%210=139, q%210=43, ln(q/p)=1.98 | `open_book_fit` (0p) | `m=21309756876301946651643065111623935860172708772009139116309728, d=100913652791436587332056714403824497632157698121803616993133563` | `[OPEN (Tr]` `4670592836242273086965299514389*33952562940868663973913099797863, d=100913652791436587332056714403824497632157698121803616993133563, m=21309756876301946651643065111623935860172708772009139116309728` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 208b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 266.2 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 207b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 160.0 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 206b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.6% Mod-210 pairs; trained 447 keys; saved 176.0 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 206b | `python_local_evo` | Auto-Genome Gen#19: F15_Wide1M(fb=1.42,w=2.07) | 2Stage16 | mode=siqs_formula, fb=1.42, w=2.07, lp=132 | `+13.9%` | `+13.9%` | **VERIFIED** |
| 206b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 442 keys; saved 337.0 probes | `+13.9%` | `+13.9%` | **VERIFIED** |
| 206b | `python_local_evo` | Auto-Genome Gen#18: F15_Wide1M(fb=1.34,w=1.91) | 2Stage16 | mode=siqs_formula, fb=1.34, w=1.91, lp=132 | `+23.6%` | `+29.2%` | **VERIFIED** |
| 206b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 437 keys; saved 240.4 probes | `+19.4%` | `+25.0%` | **VERIFIED** |
| 206b | `python_local_evo` | Auto-Genome Gen#17: F15_Wide1M(fb=1.26,w=1.75) | 2Stage16 | mode=siqs_formula, fb=1.26, w=1.75, lp=132 | `+16.7%` | `+9.7%` | **VERIFIED** |
| 206b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 148.2 probes | `+12.5%` | `+6.9%` | **VERIFIED** |
| 205b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 248.0 probes | `+12.5%` | `+26.4%` | **VERIFIED** |
| 204b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 264.3 probes | `+12.5%` | `+9.7%` | **VERIFIED** |
| 203b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 286.2 probes | `+25.0%` | `+8.3%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #235 | 206b | `(17, 92939798901237969688603353166397756492249346500941850479948423, 36183958298474668489961485266146775599226959526437355545913146)` | `9.576` | `683796.229` | 2048 | `budget_exhausted` |
| #235 | 206b | `(7, 95557989274035303932261297711950866871533398293765253788967399, 26209584908118779600720564331148161137977619823665577697679591)` | `1.697` | `560584.695` | 2048 | `budget_exhausted` |
| #235 | 206b | `(23, 94535613896936534683115510713267742478599241496039520327517629, 70875827672990487404200203391080215810149834299140801395740094)` | `19.949` | `485165195.410` | 2048 | `budget_exhausted` |
| #235 | 206b | `(5, 100777550181723861956776527513825801005953138324972947204144911, 58676923978077460972689429552417064475910966325028817025754826)` | `3.458` | `54.583` | 2048 | `budget_exhausted` |
| #235 | 206b | `(11, 86452688044467123354802699535639336423315898299918260490439623, 54210050320106625452034890397468990663882410292352107864922148)` | `29.862` | `2246.788` | 2048 | `budget_exhausted` |
| #234 | 206b | `(17, 60107678772485621737188354384167133311986226057723802826079009, 25314250011651924574038807574495045221630813440722790685388530)` | `3561540851013533602676736.000` | `12525052.216` | 2048 | `budget_exhausted` |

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
    phi = p * (p - 1) if p == q else (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    m = pow(c, d, n)
    if pow(m, e, n) != c:
        return None, None
    return m, d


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


def _scale_hyper_siqs(
    n_bits: int,
    ks_score: float,
    qr_dens: float,
    gmap: dict,
    d3_dens: float = 0.5044,
    d4_dens: float = 0.5035,
    comp_z: float = 0.0,
    tail_z: float = 0.0,
    blind_z: float = 0.0,
    n_m8_37: float = 0.0,
) -> tuple[int, int, int, int, bool, int, int, int]:
    """
    v16.0 Hybrid-i192 3-Channel Formula-Driven Adaptive Scaling Law (72b -> 240b+):
      - Anchored to the empirically fitted 126b->205b Gen#19 law
        (fb_anchor=10665.7, fb_slope=0.03672, m_anchor=29454.6, m_slope=0.03781)
      - Unclamped 2M L2-Aligned Sieve Runway: FB <= 650,000, M <= 2,097,152 (multiples of 32,768)
      - Closed-Loop 3-Channel MDL Formula Brain (comp_z, tail_z, blind_z):
          * Easy/smooth keys (comp_z < 0): lean FB/M + tighter thresh + lean 2LP window -> fast wall-clock!
          * Hard-tail keys (comp_z > 0 or tail_z > 0): wide M rescue shield + deeper 2LP pair/match window!
          * Residual blindspot channel (blind_z): actively patches subtle uncompensated mod-8/band biases!
    """
    fb_anchor = max(6000.0, min(32000.0, float(gmap.get("fb_anchor", 10665.7))))
    fb_slope = max(0.024, min(0.055, float(gmap.get("fb_slope", 0.03672))))
    m_anchor = max(20000.0, min(90000.0, float(gmap.get("m_anchor", 29454.6))))
    m_slope = max(0.014, min(0.048, float(gmap.get("m_slope", 0.03781))))
    ks_alpha = max(0.0, min(0.28, float(gmap.get("ks_alpha", 0.140))))
    qr_beta = max(0.0, min(1.20, float(gmap.get("qr_beta", 0.120))))
    b3_gamma = max(0.0, min(1.50, float(gmap.get("b3_gamma", 0.256))))
    b4_gamma = max(0.0, min(1.50, float(gmap.get("b4_gamma", 0.151))))
    formula_fb_g = max(0.0, min(0.25, float(gmap.get("formula_fb_gain", 0.055))))
    formula_m_g = max(0.0, min(0.50, float(gmap.get("formula_m_gain", 0.200))))
    tail_rescue_g = max(0.0, min(0.55, float(gmap.get("tail_rescue_gain", 0.240))))
    blind_g = max(0.0, min(0.30, float(gmap.get("blindspot_gain", 0.075))))
    neg_trim = max(0.0, min(0.45, float(gmap.get("neg_trim_scale", 0.14))))
    m8_n37_b = max(0.0, min(0.25, float(gmap.get("m8_n37_boost", 0.06))))
    thresh_bias = max(-8, min(8, int(gmap.get("thresh_bias", 2))))
    para_boost = max(0, min(12, int(gmap.get("para_boost", 3))))
    fb_scale = max(0.60, min(2.25, float(gmap.get("qs_fb_scale", 1.28))))
    w_scale = max(0.60, min(2.70, float(gmap.get("qs_width_scale", 1.72))))
    base_lp = max(48, min(280, int(gmap.get("lp_mult", 136))))
    lp2_min_b = max(92, min(140, int(gmap.get("siqs_2lp_min_bits", 108))))
    base_lp2_relax = max(8, min(22, int(gmap.get("lp2_relax", 16 if n_bits >= 185 else 8))))

    # Dynamic center for ks_score so autonomous band-weight evolution never biases FB/M drift:
    m8_sc = max(0.0, min(1.5, float(gmap.get("m8_scale", 0.55))))
    b2_w = max(0.0, min(2.5, float(gmap.get("b2_weight", 1.00))))
    b3_w = max(0.0, min(3.0, float(gmap.get("b3_weight", 1.014))))
    b4_w = max(0.0, min(3.0, float(gmap.get("b4_weight", 0.665))))
    ks_center = 3.788 + 1.05 * m8_sc + 1.18 * b2_w + 1.14 * b3_w + 0.90 * b4_w

    db = float(n_bits - 126)
    ks_delta = max(-1.45, min(1.45, ks_center - ks_score))
    qr_delta = max(-0.18, min(0.18, 0.5157 - qr_dens))
    d3_delta = max(-0.14, min(0.14, 0.5044 - d3_dens))
    d4_delta = max(-0.12, min(0.12, 0.5035 - d4_dens))

    cz = max(-2.2, min(2.2, float(comp_z)))
    tz = max(-1.5, min(2.5, float(tail_z)))
    bz = max(-1.8, min(2.2, float(blind_z)))
    has_formula = (abs(cz) > 1e-6) or (abs(tz) > 1e-6) or (abs(bz) > 1e-6)

    # Asymmetric 3-Channel Formula Shield:
    #   - Positive cz / tz / bz (hard tail or blindspot): aggressive M widening + deeper 2LP pair window
    #   - Negative cz (easy smooth key): lean trim -> faster wall-clock without risking misses
    eff_ks_a = (0.50 * ks_alpha) if has_formula else ks_alpha
    cz_pos = max(0.0, cz)
    cz_neg = min(0.0, cz)
    tz_pos = max(0.0, tz)
    bz_pos = max(0.0, bz)

    # v17.0 Anti-Overcompensation Law:
    #   - Never double-trim easy keys (ks_delta clamped >= 0 when formula active, gentle neg_trim)
    #   - Dedicated 2-adic m8_n37_boost directly neutralizes the n%8 in {3,7} smoothness penalty!
    eff_ks_d = max(0.0, ks_delta) if has_formula else ks_delta
    fb_mult = math.exp(
        eff_ks_a * eff_ks_d
        + qr_beta * qr_delta
        + b3_gamma * d3_delta
        + b4_gamma * d4_delta
        + formula_fb_g * cz_pos
        + (neg_trim * formula_fb_g) * cz_neg
        + 0.032 * tz_pos
        + 0.020 * bz_pos
        + (0.35 * m8_n37_b) * n_m8_37
    )
    m_mult = (
        1.0
        + (0.06 if has_formula else 0.14) * eff_ks_d
        + 0.08 * qr_delta
        + 0.10 * d3_delta
        + 0.08 * d4_delta
        + formula_m_g * cz_pos
        + (neg_trim * formula_m_g) * cz_neg
        + tail_rescue_g * tz_pos
        + blind_g * bz_pos
        + m8_n37_b * n_m8_37
    )
    m_mult = max(0.86, min(1.90, m_mult))

    fb = int(fb_anchor * math.exp(fb_slope * db) * fb_scale * fb_mult)
    hw = int(m_anchor * math.exp(m_slope * db) * w_scale * m_mult)
    # Align 2*M to 64KB L2 sieve blocks (M multiple of 32,768) for >=160b keys -> zero trailing block waste!
    if n_bits >= 160 and hw >= 65536:
        hw = ((hw + 16384) // 32768) * 32768
    fb = max(1200, min(1000000, fb))
    hw = max(14000, min(4194304, hw))

    lp2_rel = base_lp2_relax
    if has_formula:
        if cz < -1.10 and tz < -0.50:
            thresh_bias = min(8, thresh_bias + 1)
        elif tz > 0.40 or cz > 0.45 or bz > 0.60:
            para_boost = min(12, para_boost + (2 if tz > 0.95 else 1))
            if n_bits >= 185:
                lp2_rel = min(20, base_lp2_relax + (2 if (tz > 0.80 or cz > 0.80) else 1))
            if tz > 1.20:
                thresh_bias = max(-8, thresh_bias - 1)

    max_polys = max(160, min(4800, int(120.0 * math.exp(0.045 * max(0.0, n_bits - 110)))))
    lp_mult = max(56, min(280, base_lp + max(0, (n_bits - 126) // 2)))
    use_2lp = (n_bits >= lp2_min_b) and bool(gmap.get("use_2lp", True))
    return fb, hw, max_polys, lp_mult, use_2lp, thresh_bias, para_boost, lp2_rel


def _run_hyper_siqs(
    n: int, n_bits: int, gmap: dict, budget: ProbeBudget, hints: dict | None = None,
) -> tuple[int, str]:
    if budget.limit - budget.used < 44:
        return 0, ""
    hmap = hints or {}
    comp_z = float(hmap.get("compression_z", 0.0) or 0.0)
    tail_z = float(hmap.get("tail_risk_z", 0.0) or 0.0)
    blind_z = float(hmap.get("blindspot_z", 0.0) or 0.0)

    default_mk = 1021 if n_bits >= 160 else (509 if n_bits >= 136 else (383 if n_bits >= 116 else 255))
    max_k = max(127, min(1021, int(gmap.get("ks_max_k", default_mk))))
    m8_sc = max(0.0, min(1.5, float(gmap.get("m8_scale", 0.55))))
    b2_w = max(0.0, min(2.5, float(gmap.get("b2_weight", 1.00))))
    b3_w = max(0.0, min(3.0, float(gmap.get("b3_weight", 1.014))))
    b4_w = max(0.0, min(3.0, float(gmap.get("b4_weight", 0.665))))

    has_v12 = hasattr(budget, "qs_entangle_dual")
    if has_v12:
        has_v14 = hasattr(budget, "last_entangle_stats")
        if has_v14:
            k_ent, ks_sc, qr_d2 = budget.qs_entangle_dual(
                n, max_k=max_k, m8_scale=m8_sc, b2_weight=b2_w, b3_weight=b3_w, b4_weight=b4_w,
            )
            d3_val = float(budget.last_entangle_stats.get("d3", 0.5044))
            d4_val = float(budget.last_entangle_stats.get("d4", 0.5035))
        else:
            k_ent, ks_sc, qr_d2 = budget.qs_entangle_dual(n, min(509, max_k))
            d3_val = 0.5044
            d4_val = 0.5035
        n_m8_37_f = 1.0 if (n & 7) in (3, 7) else 0.0
        fb_b, hw, max_p, lp_m, use_2lp, t_bias, p_boost, lp2_rel = _scale_hyper_siqs(
            n_bits, ks_sc, qr_d2, gmap,
            d3_dens=d3_val, d4_dens=d4_val, comp_z=comp_z, tail_z=tail_z, blind_z=blind_z, n_m8_37=n_m8_37_f,
        )
        if has_v14:
            try:
                hit = budget.siqs_compress_factor(
                    n,
                    k=k_ent,
                    fb_bound=fb_b,
                    half_width=hw,
                    max_polys=max_p,
                    lp_mult=lp_m,
                    use_2lp=use_2lp,
                    ks_score=ks_sc,
                    qr_dens=qr_d2,
                    thresh_bias=t_bias,
                    para_boost=p_boost,
                    lp2_relax=lp2_rel,
                )
            except TypeError:
                hit = budget.siqs_compress_factor(
                    n,
                    k=k_ent,
                    fb_bound=fb_b,
                    half_width=hw,
                    max_polys=max_p,
                    lp_mult=lp_m,
                    use_2lp=use_2lp,
                    ks_score=ks_sc,
                    qr_dens=qr_d2,
                    thresh_bias=t_bias,
                    para_boost=p_boost,
                )
        else:
            hit = budget.siqs_compress_factor(
                n,
                k=k_ent,
                fb_bound=fb_b,
                half_width=hw,
                max_polys=max_p,
                lp_mult=lp_m,
                use_2lp=use_2lp,
                ks_score=ks_sc,
                qr_dens=qr_d2,
                thresh_bias=t_bias,
            )
        if 1 < hit < n:
            eng = str(budget.last_siqs_stats.get("engine") or "")
            if eng == "c192_v17_simd":
                return hit, "siqs_c192_v17_2lp" if use_2lp else "siqs_c192_v17"
            if eng == "c192_v16_sge":
                return hit, "siqs_c192_v16_2lp" if use_2lp else "siqs_c192_v16"
            if eng == "c128_v15_l2":
                return hit, "siqs_c128_v15_2lp" if use_2lp else "siqs_c128_v15"
            if eng in ("c128_v14_quad", "c128_v14_tri"):
                return hit, "siqs_c128_v14_2lp" if use_2lp else "siqs_c128_v14"
            if eng == "c128_v13_bucket":
                return hit, "siqs_c128_v13_2lp" if use_2lp else "siqs_c128_v13"
            if eng == "c128_v12_turbo":
                return hit, "siqs_c128_v12_2lp" if use_2lp else "siqs_c128_v12"
            return hit, "siqs_c128_2lp" if use_2lp else "siqs_entangle_gf2"
        return 0, ""

    # Graceful compatibility fallback if paired temporarily with v11.0 ProbeBudget
    k_ent, ks_sc = budget.qs_entangle_k(n, min(383, max_k))
    fb_b, hw, max_p, lp_m, use_2lp, _, _, _ = _scale_hyper_siqs(n_bits, ks_sc + 2.4, 0.5157, gmap)
    hit = budget.siqs_compress_factor(
        n, k=k_ent, fb_bound=fb_b, half_width=hw, max_polys=max_p,
        lp_mult=lp_m, use_2lp=use_2lp, ks_score=ks_sc,
    )
    if 1 < hit < n:
        return hit, "siqs_c128_2lp" if use_2lp else "siqs_entangle_gf2"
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

    # v16.0 Hybrid-i192 Formula-Driven Hyper-SIQS Autonomous Router (direct fast-path above skip_ecm_above_bits!)
    qs_mode = str(gmap.get("qs_mode") or "siqs_i192")
    qs_min_bits = max(50, min(95, int(gmap.get("qs_min_bits", 72))))
    skip_ecm_bits = max(84, min(140, int(gmap.get("skip_ecm_above_bits", 96))))
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 30))))
    lucas_k_max = max(60, min(240, int(gmap.get("lucas_k_max", 120))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 4))))
    ecm_k_van = max(35, min(140, int(gmap.get("ecm_k_vanguard", 60))))
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, 4)

    if n_bits >= skip_ecm_bits and qs_mode in ("siqs_v17", "siqs_i192", "siqs_formula", "siqs_quad", "siqs_bucket", "siqs_turbo", "siqs_hyper", "siqs_adaptive", "siqs_direct", "qs_early"):
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget, hints)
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

    # Phase 1: Fast Vanguard 6-Curve ECM Stage 1 (for <96b keys or unbalanced factors)
    hit, tag, vanguard = _run_vanguard_s1(v_sigs, kw1, kw2, kw3_ecm, p_w3_ecm, n, budget)
    if hit:
        return _solve(hit, tag) or (None, None, "budget_exhausted")

    # Phase 2: Early Hyper-SIQS Compression
    if n_bits >= qs_min_bits and n_bits < skip_ecm_bits and qs_mode != "after_vanguard":
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget, hints)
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

    # Phase 5: Fallback Hyper-SIQS
    if n_bits >= qs_min_bits:
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget, hints)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    return None, None, "budget_exhausted"
```
