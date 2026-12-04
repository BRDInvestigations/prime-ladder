# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`179-bit` RSA** (`n <= 766,247,770,432,944,429,179,173,513,575,154,591,809,369,561,091,801,087`, ~`54` digits) | **Interactive Decrypt Limit:** `22 UTF-8 char(s) (or 33 B42)` OR integer `<= 383,123,885,216,472,214,589,586,756,787,577,295,904,684,780,545,900,543`
- **Active Stage Blind Score:** `100.0%` accuracy | `1127.0` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `1` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.472, "b2": 0.514, "b3": 0.458, "b4": 0.528, "b5": 0.431, "b6": 0.514, "b7": 0.472, "b8": 0.569, "b9": 0.542, "b10": 0.403, "b11": 0.569, "b12": 0.611, "b13": 0.458}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `18` API calls vs `187` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `205` cycles | `13` user tests | `9648` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `30451` Mod-210 wheel rules (`78712` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#12` | mode=`siqs_bucket` | `fb=12637*e^(0.03225*db)` | `M=45800*e^(0.02607*db)` | `ks_a=0.14` | `qr_b=0.12` | `tb=0` | `lp=100` | `stall=0`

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
| #205 | **178b** | 72 | -0.259 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1196.5->1197.2` | `1 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 71, "ml_cipher_lap_root": 1}` |
| #204 | **177b** | 72 | -0.160 | 99.7% | 98.6% | **98.6%** | `+0.0%` | `1130.4->1113.5` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 69, "ml_cipher_lap_root": 2, "budget_exhausted": 1}` |
| #203 | **176b** | 72 | -0.049 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1070.4->1071.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 72}` |
| #202 | **175b** | 72 | -0.264 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `1027.2->1011.4` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 70, "ml_cipher_lap_root": 2}` |
| #201 | **174b** | 72 | -0.372 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `991.8->996.9` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 72}` |
| #200 | **173b** | 72 | -0.223 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `979.0->977.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 72}` |
| #199 | **172b** | 72 | -0.354 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `856.6->827.6` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 67, "ml_cipher_lap_root": 5}` |
| #198 | **171b** | 72 | -0.201 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `832.9->817.7` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 71, "ml_cipher_lap_root": 1}` |
| #197 | **170b** | 72 | 0.015 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `810.3->809.7` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 71, "ml_cipher_lap_root": 1}` |
| #196 | **169b** | 72 | 0.003 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `717.4->707.6` | `2 k/s` | Saved | UP! | `{"siqs_c128_v13_2lp": 69, "ml_cipher_lap_root": 3}` |
| #195 | **168b** | 72 | -0.377 | 99.7% | 0.0% | **100.0%** | `+100.0%` | `2048.0->657.0` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 68, "ml_cipher_lap_root": 4}` |
| #194 | **168b** | 72 | -0.574 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `2048.0->2048.0` | `0 k/s` | Saved | - | `{}` |
| #193 | **168b** | 72 | -0.365 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `2048.0->2048.0` | `0 k/s` | Saved | - | `{}` |
| #192 | **167b** | 72 | -0.391 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `654.7->679.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 70, "ml_cipher_lap_root": 2}` |
| #191 | **166b** | 72 | -0.224 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `609.5->625.7` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 71, "ml_cipher_lap_root": 1}` |
| #190 | **165b** | 72 | -0.092 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `558.0->562.2` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 69, "ml_cipher_lap_root": 3}` |
| #189 | **164b** | 72 | -0.349 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `550.9->560.9` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 70, "ml_cipher_lap_root": 2}` |
| #188 | **163b** | 72 | -0.400 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `558.5->556.8` | `2 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 71, "ml_cipher_lap_root": 1}` |
| #187 | **162b** | 72 | -0.068 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `493.2->493.7` | `3 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 67, "ml_cipher_lap_root": 5}` |
| #186 | **161b** | 72 | -0.106 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `497.4->496.9` | `3 k/s` | Saved | UP! | `{"siqs_c128_v12_2lp": 72}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 155 | `(144584620235409163946203655560215446217091238735986037, 116543433764474867137778610431309320902598399856350302) -> 62656044540080857176795611*2307592528330109912954429167` |
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 152 | `(192758002101468148669874429182692461145947638488566177, 25587665220275931882536289851834323072426175908883465) -> 23748489556896614014573447*8116642603297303071667997591` |
| `23` | `29` | `1` | `(11, 13)` | 96.9% | 149 | `(318815240527126762841069643700732791683419525881786083, 198992182334121681466977834400066922434255856198772376) -> 26811988874051*11890771774699653095214840323481660222433` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 149 | `(176216696415986944250339986071854630473649274839965849, 105300115608738045119485038779173064741453809434306643) -> 131237761808024184862267*1342728601801045358346206597947` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 148 | `(246170097894059195898170726026948408673414700438868847, 129696186589516691226433073114635264323772897669419113) -> 27645559673563220677*8904507660572547565412110424578211` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 145 | `(34931020962522090371409640896747475758802672155013937, 30480711135833751831204058388951161583652774279385290) -> 17753790550932817664912527*1967524673804758195681952831` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 143 | `(339381653006692938219777681212711656735362958814745799, 274489154605544969339510833393565921053524201511258320) -> 221262273907730444510090857*1533843284771718364861631407` |
| `11` | `257` | `1` | `(1, 11)` | 96.7% | 141 | `(149080465101045504786832531736245534626856736778198041, 76069785602705817921311102387668448989747315328508036) -> 24913455730632408359832331*5983933610532528686129810411` |
| `1` | `3` | `1` | `(11, 11)` | 98.8% | 139 | `(127458924243047253263718481076901687803269945272925651, 63129091846912479174211806275925835137609651412689317) -> 129478892245792938900948161*984399248651964591152563091` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 139 | `(20065896125044649013185642547480854380644358851599477, 10689692368530230695960284175620746478566788222641795) -> 116012689739251908264351491*172962941986298275448113447` |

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
| #205 | `BLIND_FINAL_TEST` | `(11, 192059774264228761629600760676249510309988610354476677, 37111318394213007076512875709280956908973824042650319)` | elim=99.7%, sq_k=[46, 14, 34], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (858p) | `m=30548651365002261225001514992987864017592683740199694, d=139679835828530008457739236953571229572261607894259139` | `[9de83dcb]` `917585868125908327603*209309865088152062260773591542759, d=139679835828530008457739236953571229572261607894259139, m=30548651365002261225001514992987864017592683740199694` | **OK** |
| #205 | `BLIND_FINAL_TEST` | `(257, 338572682538873522728083893566530408917969155402779451, 65676234232058279598701621011506255596053276064112393)` | elim=99.6%, sq_k=[26, 5, 3], lucas_P=[5, 6] | `siqs_c128_v13_2lp` (954p) | `m=282153507688606862890194541272017545557288244977788380, d=287193948612740964804366881480085268567909735610211089` | `[856844af]` `493774224239062945435223639*685683184578205283124325309, d=287193948612740964804366881480085268567909735610211089, m=282153507688606862890194541272017545557288244977788380` | **OK** |
| #205 | `BLIND_PRACTICE` | `(13, 266325801096100217051366044054281725951206059469854983, 37977151311896335990960444268026866602289446339094594)` | elim=99.6%, sq_k=[11, 23, 91], lucas_P=[3, 9] | `siqs_c128_v13_2lp` (730p) | `m=98644154743190395070440159432173631636532705748190230, d=81946400337261605246574164807597104864266004039932997` | `[002547cc]` `31713465182850764810068823*8397877669959490781530003921, d=81946400337261605246574164807597104864266004039932997, m=98644154743190395070440159432173631636532705748190230` | **OK** |
| #205 | `BLIND_PRACTICE` | `(23, 200061875108361839927108641438978813905181474031142157, 67127781164254034992785695769821781731743774105620563)` | elim=99.6%, sq_k=[26, 2, 47], lucas_P=[3, 5] | `siqs_c128_v13_2lp` (922p) | `m=180853930795098385809460581744600085762825251655974517, d=34793369584062928682975415465079720446648434628856487` | `[e13d091b]` `82244498711203194707530801*2432525922625749780207686557, d=34793369584062928682975415465079720446648434628856487, m=180853930795098385809460581744600085762825251655974517` | **OK** |
| #205 | `OPEN_BOOK_TRAIN` | `(17, 382728735828701680407296145139963074069977476942037719, 17907423885781591266338443792661143959820646862850772)` | Learned: p%210=167, q%210=107, ln(q/p)=6.58 | `open_book_fit` (0p) | `m=119133295906938992954728426120610379832764263664329691, d=45026910097494315342034838646398930157104495073232929` | `[OPEN (Tr]` `23024673923849962812028307*16622547493810739306007529517, d=45026910097494315342034838646398930157104495073232929, m=119133295906938992954728426120610379832764263664329691` | **OK** |
| #204 | `BLIND_FINAL_TEST` | `(7, 124979005460178689124676672282086248728239620398204529, 99606193498658322069233560647489713753701764500332411)` | elim=99.7%, sq_k=[38, 5, 42], lucas_P=[4, 5] | `ml_cipher_lap_root` (4p) | `m=37254931, d=None` | `[8005b3bf]` `62088231821693750072723459*2012925828184251484725284731, d=89270718185841920803340478719337277658781704000140243, m=37254931` | **OK** |
| #204 | `BLIND_FINAL_TEST` | `(23, 167015717939129625370593433730555146931617194570386107, 42337961961602677405862706882399873091657353440721676)` | elim=99.6%, sq_k=[15, 41, 21], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (762p) | `m=35208930353525088703193599518487888303358302678797652, d=65353976584876643389727246751141678722320211601640655` | `[e303fcb3]` `392427057434479*425596846025366526412418628671197647733, d=65353976584876643389727246751141678722320211601640655, m=35208930353525088703193599518487888303358302678797652` | **OK** |
| #204 | `BLIND_PRACTICE` | `(17, 159757349471682446878840793331306561785900638136987213, 75809854606681142908238776296060397974680187776067126)` | elim=99.6%, sq_k=[77, 5, 19], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (954p) | `m=36141855836266134061459532048407428537921059611260601, d=9397491145393085110520046588683112509131588680076433` | `[d83af4c5]` `134320645389804392487867881*1189373003740859238087819973, d=9397491145393085110520046588683112509131588680076433, m=36141855836266134061459532048407428537921059611260601` | **OK** |
| #204 | `BLIND_PRACTICE` | `(11, 150077842046685721637710008058467779231012257976709137, 76930964373553503277943584469728488212374826820646650)` | elim=99.7%, sq_k=[105, 91, 14], lucas_P=[3, 4] | `siqs_c128_v13_2lp` (1306p) | `m=113601325935747633402672576157117449704934920464319945, d=54573760744249353322803638675492814181289748493595555` | `[f2fa922c]` `93360927846227363898443249*1607501612386238085720878113, d=54573760744249353322803638675492814181289748493595555, m=113601325935747633402672576157117449704934920464319945` | **OK** |
| #204 | `OPEN_BOOK_TRAIN` | `(13, 172767377765792801533177559555483760206289723097683389, 17329740100378317646960943008560547639199068209068730)` | Learned: p%210=59, q%210=31, ln(q/p)=42.81 | `open_book_fit` (0p) | `m=8171684878428439509551130970451934971108773583178274, d=53159193158705477142339494208699306002481447096171637` | `[OPEN (Tr]` `210544490741653379*820574203377211015487680529293472191, d=53159193158705477142339494208699306002481447096171637, m=8171684878428439509551130970451934971108773583178274` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 178b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -0.8 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 177b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 17.0 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 176b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_37`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -1.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 175b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_2310`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 15.8 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 174b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_29`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -5.1 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 173b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_83`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 1.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 172b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_53`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 28.9 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 171b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 15.2 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 170b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_53`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.6 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 169b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 9.8 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 168b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_11`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 1391.0 probes | `+0.0%` | `+100.0%` | **VERIFIED** |
| 168b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 0.0% Mod-210 pairs; trained 432 keys; saved 0.0 probes | `+0.0%` | `+0.0%` | **REJECTED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #204 | 177b | `(11, 157877177020873915970681525344282191518794479156118279, 45268384137098424335185453286017759020061817232508228)` | `9.534` | `1287.625` | 2048 | `budget_exhausted` |
| #122 | 104b | `(7, 17487253085445591012764543554087, 1693792252179598257828571697126)` | `60.692` | `1628.656` | 2023 | `budget_exhausted` |
| #122 | 104b | `(17, 17119002226873886517654737438467, 82134022993476256861863554115)` | `1.129` | `1159.693` | 2023 | `budget_exhausted` |
| #122 | 104b | `(257, 13624032704058066497340160887017, 1582669215041533226565454786342)` | `173.606` | `270675.095` | 2023 | `budget_exhausted` |
| #122 | 104b | `(17, 19626228458122195050114027092123, 11688148907832813529566466599173)` | `1.165` | `512.453` | 2023 | `budget_exhausted` |
| #122 | 104b | `(23, 15942330206103477119374001716667, 1023883117034977248168058368879)` | `6589462908489391.000` | `4886.521` | 2023 | `budget_exhausted` |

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
