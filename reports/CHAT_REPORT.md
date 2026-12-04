# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`195-bit` RSA** (`n <= 50,216,813,883,093,446,110,686,315,385,661,331,328,818,843,555,712,276,103,167`, ~`59` digits) | **Interactive Decrypt Limit:** `24 UTF-8 char(s) (or 35 B42)` OR integer `<= 25,108,406,941,546,723,055,343,157,692,830,665,664,409,421,777,856,138,051,583`
- **Active Stage Blind Score:** `96.9%` accuracy | `1641.2` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `1` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.514, "b2": 0.514, "b3": 0.514, "b4": 0.583, "b5": 0.611, "b6": 0.403, "b7": 0.5, "b8": 0.514, "b9": 0.583, "b10": 0.347, "b11": 0.528, "b12": 0.597, "b13": 0.333}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `18` API calls vs `203` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `221` cycles | `13` user tests | `10800` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `31125` Mod-210 wheel rules (`85624` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#14` | mode=`siqs_bucket` | `fb=11913*e^(0.03390*db)` | `M=39106*e^(0.03053*db)` | `ks_a=0.14` | `qr_b=0.12` | `tb=0` | `lp=124` | `stall=0`

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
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
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | NONE (External Key) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #221 | **194b** | 72 | -0.368 | 99.7% | 25.0% | **93.1%** | `+68.1%` | `1992.4->1553.2` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 66, "budget_exhausted": 5, "ml_cipher_lap_root": 1}` |
| #220 | **193b** | 72 | -0.255 | 99.6% | 31.9% | **90.3%** | `+58.3%` | `1897.7->1464.3` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 62, "ml_cipher_lap_root": 3, "budget_exhausted": 7}` |
| #219 | **192b** | 72 | -0.160 | 99.6% | 34.7% | **93.1%** | `+58.3%` | `1954.1->1560.3` | `1 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 1, "siqs_c128_v13_2lp": 66, "budget_exhausted": 5}` |
| #218 | **191b** | 72 | -0.482 | 99.6% | 50.0% | **94.4%** | `+44.4%` | `1825.2->1503.3` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 64, "ml_cipher_lap_root": 4, "budget_exhausted": 4}` |
| #217 | **190b** | 72 | -0.791 | 99.7% | 58.3% | **93.1%** | `+34.7%` | `1860.1->1503.5` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 65, "budget_exhausted": 5, "ml_cipher_lap_root": 2}` |
| #216 | **189b** | 72 | -0.072 | 99.6% | 62.5% | **91.7%** | `+29.2%` | `1753.2->1430.2` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 61, "budget_exhausted": 6, "ml_cipher_lap_root": 5}` |
| #215 | **188b** | 72 | -0.202 | 99.6% | 77.8% | **93.1%** | `+15.3%` | `1780.9->1514.6` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 66, "budget_exhausted": 5, "ml_cipher_lap_root": 1}` |
| #214 | **187b** | 72 | -0.910 | 99.7% | 79.2% | **95.8%** | `+16.7%` | `1686.8->1411.1` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 66, "ml_cipher_lap_root": 3, "budget_exhausted": 3}` |
| #213 | **186b** | 72 | -0.201 | 99.6% | 84.7% | **97.2%** | `+12.5%` | `1645.8->1389.3` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 70, "budget_exhausted": 2}` |
| #212 | **185b** | 72 | -0.140 | 99.6% | 86.1% | **98.6%** | `+12.5%` | `1564.2->1306.9` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 68, "budget_exhausted": 1, "ml_cipher_lap_root": 3}` |
| #211 | **184b** | 72 | -0.481 | 99.6% | 91.7% | **91.7%** | `+0.0%` | `1529.7->1531.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 66, "budget_exhausted": 6}` |
| #210 | **183b** | 72 | -0.260 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `1415.3->1397.1` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 67, "budget_exhausted": 2, "ml_cipher_lap_root": 3}` |
| #209 | **182b** | 72 | -0.089 | 99.6% | 94.4% | **94.4%** | `+0.0%` | `1432.9->1439.4` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 67, "budget_exhausted": 4, "ml_cipher_lap_root": 1}` |
| #208 | **181b** | 72 | -0.092 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `1360.7->1348.1` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 69, "budget_exhausted": 2, "ml_cipher_lap_root": 1}` |
| #207 | **180b** | 72 | -0.841 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1249.3->1210.7` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 70, "ml_cipher_lap_root": 2}` |
| #206 | **179b** | 72 | 0.125 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1177.9->1179.6` | `3 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 70, "ml_cipher_lap_root": 2}` |
| #205 | **178b** | 72 | -0.259 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1196.5->1197.2` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 71, "ml_cipher_lap_root": 1}` |
| #204 | **177b** | 72 | -0.160 | 99.7% | 98.6% | **98.6%** | `+0.0%` | `1130.4->1113.5` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 69, "ml_cipher_lap_root": 2, "budget_exhausted": 1}` |
| #203 | **176b** | 72 | -0.049 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1070.4->1071.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 72}` |
| #202 | **175b** | 72 | -0.264 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1027.2->1011.4` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 70, "ml_cipher_lap_root": 2}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 162 | `(22620761470466148436665068998524674984274047531463467885717, 8303081424008711000969386110312284180382311830877060281081) -> 35978454934174275268779531577*628730764338068620790765493821` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 159 | `(18388507963297483897974807607267853851103854608619975360247, 18011864764796175318050755715245985949443359611432957445424) -> 12033301264232902648728577177*1528134928189193986225199376911` |
| `23` | `29` | `1` | `(11, 13)` | 96.9% | 159 | `(944835012476285518628694945442752201713124548419456950263, 39651747200550243071681874820515461199698275362015107114) -> 19305262536853973740794543881*48941837008048160065569761023` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 159 | `(1052512760386005527050042712261282034941174278965381374807, 555046276205659525885614152787831091690892765267304841264) -> 13988795029718682439227944051*75239701357406462499946018957` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 156 | `(11063632977629304488899104053470296728727810839559569030899, 8624860709575655814036383443198690149587130827290337494604) -> 2642898334066862550166828177*4186174259909842677451548683587` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 154 | `(18388507963297483897974807607267853851103854608619975360247, 13142404710826142793686164675184250512679162744352314765363) -> 12033301264232902648728577177*1528134928189193986225199376911` |
| `11` | `257` | `1` | `(1, 11)` | 96.7% | 154 | `(23434087689376156223999352851273600576291105824691640007031, 9256100773894949364267464119987683636776009509939004524792) -> 84572576150935909471981887361*277088493172462341726385460471` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 153 | `(2632347975939377529176059453778783356859056104719540010529, 279018635420489581247093703582780902125143428972497668647) -> 88055824746427*29894081209502146890488475319385372961091027` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 149 | `(4903380962639683435021247247026958598485931528351754907047, 3775849646413561496266513698375993164092172128338863573401) -> 7894130041459682771*621142663838485765593388280219101272157` |
| `1` | `3` | `1` | `(11, 11)` | 98.8% | 146 | `(3445496152447201414519239653988632207917378369463771583121, 1807473475715770649916071564108204000261658653051496402347) -> 9794212996960343592549886781*351788975134247032084799687141` |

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
| #221 | `BLIND_FINAL_TEST` | `(257, 22481544442318372341897336755921542480392341936848935400027, 20192130134218960220988825518768690379853177193696894153744)` | elim=99.6%, sq_k=[5, 65, 7], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (1210p) | `m=4453611753473681593485833211270534069502947934353599885511, d=21781729829327917171721544170422697660559386882096811788753` | `[730ba2eb]` `13248477715976374550110506281*1696915292781737334592476983267, d=21781729829327917171721544170422697660559386882096811788753, m=4453611753473681593485833211270534069502947934353599885511` | **OK** |
| #221 | `BLIND_FINAL_TEST` | `(23, 18039035130467985441652118544369362791752908894459274471679, 14687477292977026721646939119150523195526140615821319224380)` | elim=99.5%, sq_k=[5, 35, 70], lucas_P=[4, 9] | `siqs_c128_v13_2lp` (1050p) | `m=2700236359973241873213249733352756312264743997930531546672, d=8627364627615123472094491477125274997256402848991850883007` | `[415ae4e2]` `14147207235992405732917335899*1275095135708074168107032562221, d=8627364627615123472094491477125274997256402848991850883007, m=2700236359973241873213249733352756312264743997930531546672` | **OK** |
| #221 | `BLIND_PRACTICE` | `(29, 14254950500384898706581609741594247334941803745014614267791, 13284779893321428529803174718383362376871762780356942184496)` | elim=99.6%, sq_k=[3, 39, 37], lucas_P=[4, 5] | `siqs_c128_v13_2lp` (1690p) | `m=8756516691346937982427376418102532184389451411859886976782, d=9339450327838381911208640865025081532527182439840639025693` | `[eebf4b1a]` `107199011785615289853588329149*132976510351541573298997952059, d=9339450327838381911208640865025081532527182439840639025693, m=8756516691346937982427376418102532184389451411859886976782` | **OK** |
| #221 | `BLIND_PRACTICE` | `(29, 24962711802959437250287348868262743924739768758383269136663, 10321018919195911397997078298424062709080881233621784245428)` | elim=99.6%, sq_k=[5, 13, 55], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (1370p) | `m=23814950723356821527303523668015772736647756060898910181718, d=4303915828096454698325404977118554978118804423172478159669` | `[d567852e]` `26309336366203029309538915991*948815715284500074673356894593, d=4303915828096454698325404977118554978118804423172478159669, m=23814950723356821527303523668015772736647756060898910181718` | **OK** |
| #221 | `OPEN_BOOK_TRAIN` | `(23, 22426657693772874325131144649638161691047409030069402223673, 2158934421142492332185740584279333302433279298283786746595)` | Learned: p%210=101, q%210=43, ln(q/p)=45.13 | `open_book_fit` (0p) | `m=15505083768891178423521499254468310925550078479624524958705, d=8775648662780689952941947297904668967628264478472020716867` | `[OPEN (Tr]` `23702611417700007131*946168221659563218195919418112093717883, d=8775648662780689952941947297904668967628264478472020716867, m=15505083768891178423521499254468310925550078479624524958705` | **OK** |
| #220 | `BLIND_FINAL_TEST` | `(17, 11449322133712847534338488273553827216540981317012951421661, 4970398409549337293615873393754762959333769861581161983489)` | elim=99.6%, sq_k=[15, 85, 6], lucas_P=[6, 9] | `siqs_c128_v13_2lp` (1530p) | `m=3807982160763798461654010304070432947810311735896076626242, d=6734895372772263255493228395967062690106383872371230682313` | `[68316623]` `30156443905307650693735620607*379664199454821083288123641123, d=6734895372772263255493228395967062690106383872371230682313, m=3807982160763798461654010304070432947810311735896076626242` | **OK** |
| #220 | `BLIND_FINAL_TEST` | `(13, 10301280005764391376026592380154750235419426199912724773957, 10111340052784368679747186740964303310389700149109046903183)` | elim=99.6%, sq_k=[21, 11, 43], lucas_P=[3, 6] | `siqs_c128_v13_2lp` (1338p) | `m=5770687021476862328189010296676438597856634812650021915972, d=3169624617158274269546643808947456390853884267553624858565` | `[8b66f05c]` `9664830297729088809810753269*1065852134846573241553633230353, d=3169624617158274269546643808947456390853884267553624858565, m=5770687021476862328189010296676438597856634812650021915972` | **OK** |
| #220 | `BLIND_PRACTICE` | `(257, 8068026340019786652343318207597918418560631857165176442961, 6448694140430062806932614086476111014576597286788798111473)` | elim=99.6%, sq_k=[38, 7, 2], lucas_P=[4, 5] | `siqs_c128_v13_2lp` (1210p) | `m=2546485697191690324648498136248054351537520568111107169601, d=5117075071685701261992065598024718273915011820844759846081` | `[c4c2c6fe]` `143787023746471416610181657*56110948886775179631410509326073, d=5117075071685701261992065598024718273915011820844759846081, m=2546485697191690324648498136248054351537520568111107169601` | **OK** |
| #220 | `BLIND_PRACTICE` | `(11, 7181416210082819800712857585216562107638101666657210127143, 1400824027355758201280082404634840958796762646014328743407)` | elim=99.7%, sq_k=[19, 43, 31], lucas_P=[3, 9] | `siqs_c128_v13_2lp` (1530p) | `m=4199986699213313290047664935648238416534934897019591859521, d=2611424076393752654804675484148853229705128089030489183811` | `[922cd2f0]` `1887200056767503319167944573*3805328525892231918504196927091, d=2611424076393752654804675484148853229705128089030489183811, m=4199986699213313290047664935648238416534934897019591859521` | **OK** |
| #220 | `OPEN_BOOK_TRAIN` | `(13, 8502378409861032129313253179049154236619694129987667326591, 1279208920811471443783910311509286853951393892134741203197)` | Learned: p%210=1, q%210=31, ln(q/p)=0.51 | `open_book_fit` (0p) | `m=4870653529677073425199335924445900018630269503420805943650, d=3270145542254243126658943530330299437091313213548236166077` | `[OPEN (Tr]` `71558453249233665396225053581*118817246933046109366028241211, d=3270145542254243126658943530330299437091313213548236166077, m=4870653529677073425199335924445900018630269503420805943650` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 194b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 439.2 probes | `+50.0%` | `+68.1%` | **VERIFIED** |
| 193b | `python_local_evo` | Auto-Genome Gen#14: Bkt13_WideSieve(fb=1.16,w=1.52) | mode=siqs_bucket, fb=1.16, w=1.52, lp=120 | `+54.2%` | `+58.3%` | **VERIFIED** |
| 193b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 345.6 probes | `+48.6%` | `+54.2%` | **VERIFIED** |
| 192b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 393.7 probes | `+62.5%` | `+58.3%` | **VERIFIED** |
| 191b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 321.9 probes | `+50.0%` | `+44.4%` | **VERIFIED** |
| 190b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_41`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 356.6 probes | `+62.5%` | `+34.7%` | **VERIFIED** |
| 189b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 323.0 probes | `+0.0%` | `+29.2%` | **VERIFIED** |
| 188b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 266.4 probes | `+12.5%` | `+15.3%` | **VERIFIED** |
| 187b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_73`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 275.8 probes | `+12.5%` | `+16.7%` | **VERIFIED** |
| 186b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_5`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 256.5 probes | `+25.0%` | `+12.5%` | **VERIFIED** |
| 185b | `python_local_evo` | Auto-Genome Gen#13: Bkt13_WideSieve(fb=1.08,w=1.2) | mode=siqs_bucket, fb=1.08, w=1.2, lp=104 | `+12.5%` | `+12.5%` | **VERIFIED** |
| 185b | `python_ml` | Compression + ECM + Lucas + Atlas (`popcount_n`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 50.9 probes | `+0.0%` | `+2.8%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #221 | 194b | `(17, 21728548220449160437319155453413050888031115585213691599361, 3666423947070895641984482530648119301691105503168021091661)` | `1142349955103341319104233472.000` | `61762.156` | 2048 | `budget_exhausted` |
| #221 | 194b | `(5, 24341048536600820539404084586168571996515033222088576513831, 12879884858551025849602194891726370961873632760899337163150)` | `16.055` | `274.782` | 2048 | `budget_exhausted` |
| #221 | 194b | `(29, 15550024923189942262681160947138701210709597804013376523619, 8438997129816964554457268500481552165983107815922495632261)` | `326241495.667` | `2529290.959` | 2048 | `budget_exhausted` |
| #221 | 194b | `(11, 21382103557860604311488415701105779389931866360222646153213, 11926715873679720216334421142215957799272587524643508664831)` | `11.593` | `485165195.410` | 2048 | `budget_exhausted` |
| #221 | 194b | `(7, 23526158624502861693357132500223660442926159080561909032469, 14665310841718628955456237004827463612711627549999288595993)` | `474.420` | `661.473` | 2048 | `budget_exhausted` |
| #220 | 193b | `(11, 9359439959914434988848318395000620882025510436211791314743, 1039123322322003285517549136487641174188946332428055684881)` | `17.373` | `2467.912` | 2048 | `budget_exhausted` |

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


def _scale_hyper_siqs(
    n_bits: int, ks_score: float, qr_dens: float, gmap: dict,
) -> tuple[int, int, int, int, bool, int]:
    """
    v13.0 Bucketed-TD Dual-Band Self-Fitting Subexponential Scaling Law (72b -> 200b+):
      - Defaults anchored to the empirically self-fitted 126b->168b law
        (fb_anchor=12518.4, fb_slope=0.03251, m_anchor=45636.4, m_slope=0.02616)
        so both Blind and AI paths get the leaner high-bit curve.
      - Re-weighted Dual-Band Entanglement (ks_alpha=0.14, qr_beta=0.12, thresh_bias=0)
        matching the verified 168-bit signal r(ks_dual)=-0.489 vs r(qr500)=-0.070.
    """
    fb_anchor = max(6000.0, min(32000.0, float(gmap.get("fb_anchor", 12518.4))))
    fb_slope = max(0.024, min(0.055, float(gmap.get("fb_slope", 0.03251))))
    m_anchor = max(24000.0, min(90000.0, float(gmap.get("m_anchor", 45636.4))))
    m_slope = max(0.014, min(0.042, float(gmap.get("m_slope", 0.02616))))
    ks_alpha = max(0.0, min(0.28, float(gmap.get("ks_alpha", 0.140))))
    qr_beta = max(0.0, min(1.20, float(gmap.get("qr_beta", 0.120))))
    thresh_bias = max(-8, min(8, int(gmap.get("thresh_bias", 0))))
    fb_scale = max(0.60, min(1.85, float(gmap.get("qs_fb_scale", 1.0))))
    w_scale = max(0.60, min(1.85, float(gmap.get("qs_width_scale", 1.0))))
    base_lp = max(48, min(185, int(gmap.get("lp_mult", 100))))
    lp2_min_b = max(92, min(140, int(gmap.get("siqs_2lp_min_bits", 108))))

    db = float(n_bits - 126)
    # Dual-Band Entanglement adaptation (168-bit verified r(ks_dual) = -0.489):
    #   ks_center = 5.94 (dual-band mean), qr_center = 0.507 (Band-2 151<p<=499 mean)
    ks_delta = max(-1.35, min(1.35, 5.94 - ks_score))
    qr_delta = max(-0.18, min(0.18, 0.507 - qr_dens))
    dual_boost = math.exp(ks_alpha * ks_delta + qr_beta * qr_delta)

    fb = int(fb_anchor * math.exp(fb_slope * db) * fb_scale * dual_boost)
    hw = int(m_anchor * math.exp(m_slope * db) * w_scale * (1.0 + 0.08 * ks_delta + 0.12 * qr_delta))
    fb = max(1200, min(260000, fb))
    hw = max(14000, min(393216, hw))

    # Scale polynomial cap cleanly through 200-bit (61d); ProbeBudget enforces self.limit
    max_polys = max(160, min(4800, int(120.0 * math.exp(0.045 * max(0.0, n_bits - 110)))))
    lp_mult = max(56, min(195, base_lp + max(0, (n_bits - 126) // 2)))
    use_2lp = (n_bits >= lp2_min_b) and bool(gmap.get("use_2lp", True))
    return fb, hw, max_polys, lp_mult, use_2lp, thresh_bias


def _run_hyper_siqs(n: int, n_bits: int, gmap: dict, budget: ProbeBudget) -> tuple[int, str]:
    if budget.limit - budget.used < 44:
        return 0, ""
    default_mk = 509 if n_bits >= 136 else (383 if n_bits >= 116 else 255)
    max_k = max(127, min(509, int(gmap.get("ks_max_k", default_mk))))

    has_v12 = hasattr(budget, "qs_entangle_dual")
    if has_v12:
        k_ent, ks_sc, qr_d2 = budget.qs_entangle_dual(n, max_k)
        fb_b, hw, max_p, lp_m, use_2lp, t_bias = _scale_hyper_siqs(n_bits, ks_sc, qr_d2, gmap)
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
            if eng == "c128_v13_bucket":
                return hit, "siqs_c128_v13_2lp" if use_2lp else "siqs_c128_v13"
            if eng == "c128_v12_turbo":
                return hit, "siqs_c128_v12_2lp" if use_2lp else "siqs_c128_v12"
            return hit, "siqs_c128_2lp" if use_2lp else "siqs_entangle_gf2"
        return 0, ""

    # Graceful compatibility fallback if paired temporarily with v11.0 ProbeBudget
    k_ent, ks_sc = budget.qs_entangle_k(n, min(383, max_k))
    fb_b, hw, max_p, lp_m, use_2lp, _ = _scale_hyper_siqs(n_bits, ks_sc + 1.1, 0.507, gmap)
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

    # v12.0 Turbo Hyper-SIQS Autonomous Router (direct fast-path above skip_ecm_above_bits!)
    qs_mode = str(gmap.get("qs_mode") or "siqs_turbo")
    qs_min_bits = max(50, min(95, int(gmap.get("qs_min_bits", 72))))
    skip_ecm_bits = max(84, min(140, int(gmap.get("skip_ecm_above_bits", 96))))
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 30))))
    lucas_k_max = max(60, min(240, int(gmap.get("lucas_k_max", 120))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 4))))
    ecm_k_van = max(35, min(140, int(gmap.get("ecm_k_vanguard", 60))))
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, 4)

    if n_bits >= skip_ecm_bits and qs_mode in ("siqs_bucket", "siqs_turbo", "siqs_hyper", "siqs_adaptive", "siqs_direct", "qs_early"):
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget)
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
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget)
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
        hit, tag = _run_hyper_siqs(n, n_bits, gmap, budget)
        if hit:
            return _solve(hit, tag) or (None, None, "budget_exhausted")

    return None, None, "budget_exhausted"
```
