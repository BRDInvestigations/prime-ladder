# Prime Ladder v7.2 (Path B) — Autonomous Compression, ECM & Number Discovery Report
- **Unlocked AI Stage:** **`155-bit` RSA** (`n <= 45,671,926,166,590,716,193,865,151,022,383,844,364,247,891,967`, ~`47` digits) | **Interactive Decrypt Limit:** `19 UTF-8 char(s) (or 28 B42)` OR integer `<= 22,835,963,083,295,358,096,932,575,511,191,922,182,123,945,983`
- **Active Stage Blind Score:** `100.0%` accuracy | `334.7` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `2` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.486, "b2": 0.486, "b3": 0.625, "b4": 0.472, "b5": 0.472, "b6": 0.458, "b7": 0.472, "b8": 0.556, "b9": 0.514, "b10": 0.514, "b11": 0.514, "b12": 0.528, "b13": 0.361}`
- **Open Cost & Budget Ledger:** This run: **`£0.0000`** (cap `£0.00`, rem `£0.00`) | Lifetime: **`£3.5981` / `$4.6570`** (cap `£15.00`, rem `£11.40`) | `18` API calls vs `161` £0.00 local cycles | Tokens: `843790` (`372721` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `179` cycles | `12` user tests | `7920` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `28924` Mod-210 wheel rules (`67192` hits) | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `0.0%` | `pollard_p_minus_1_best(base_2)`: `0.0%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `0.0%` | `empirical_lehman_top_k`: `[1, 2, 3, 4, 5, 6]` | `empirical_lehman_peak_rate`: `0.0%` | `ecm_suyama_4curve`: `0.0%`
- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#10` | mode=`siqs_hyper` | `fb_scale=1.0` | `w_scale=1.0` | `lp_mult=95` | `skip_ecm>=96b` | `stall=0`

## 0. Interactive Decrypt Box Results (Latest 15)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |
|---:|---|---|---|---|---|---|---|---|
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
| #179 | **154b** | 72 | -0.769 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `330.8->304.6` | `2 k/s` | Saved | UP! | `{"siqs_c128_2lp": 67, "ml_cipher_lap_root": 5}` |
| #178 | **153b** | 72 | -0.129 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `291.3->291.0` | `3 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #177 | **152b** | 72 | -0.322 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `298.9->289.9` | `3 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #176 | **151b** | 72 | -0.692 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `288.9->288.4` | `3 k/s` | Saved | UP! | `{"siqs_c128_2lp": 71, "ml_cipher_lap_root": 1}` |
| #175 | **150b** | 72 | -0.293 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `241.6->237.4` | `3 k/s` | Saved | UP! | `{"siqs_c128_2lp": 67, "ml_cipher_lap_root": 5}` |
| #174 | **149b** | 72 | -0.193 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `246.0->245.7` | `5 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #173 | **148b** | 72 | -0.208 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `227.6->222.0` | `5 k/s` | Saved | UP! | `{"siqs_c128_2lp": 67, "ml_cipher_lap_root": 5}` |
| #172 | **147b** | 72 | -0.412 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `212.7->206.7` | `6 k/s` | Saved | UP! | `{"siqs_c128_2lp": 68, "ml_cipher_lap_root": 4}` |
| #171 | **146b** | 72 | -0.796 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `225.3->224.8` | `6 k/s` | Saved | UP! | `{"siqs_c128_2lp": 71, "ml_cipher_lap_root": 1}` |
| #170 | **145b** | 72 | -0.542 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `212.6->212.2` | `6 k/s` | Saved | UP! | `{"siqs_c128_2lp": 72}` |
| #169 | **144b** | 72 | -0.389 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `381.1->369.8` | `7 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #168 | **143b** | 72 | -0.065 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `362.6->352.7` | `7 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 3, "siqs_c128_2lp": 69}` |
| #167 | **142b** | 72 | -0.257 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `351.8->351.5` | `7 k/s` | Saved | UP! | `{"siqs_c128_2lp": 71, "ml_cipher_lap_root": 1}` |
| #166 | **141b** | 72 | -0.224 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `300.0->299.8` | `7 k/s` | Saved | UP! | `{"siqs_c128_2lp": 71, "ml_cipher_lap_root": 1}` |
| #165 | **140b** | 72 | -0.433 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `308.2->302.3` | `8 k/s` | Saved | UP! | `{"siqs_c128_2lp": 69, "ml_cipher_lap_root": 3}` |
| #164 | **139b** | 72 | -0.107 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `280.1->279.7` | `9 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #163 | **138b** | 72 | -0.333 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `281.1->280.8` | `8 k/s` | Saved | UP! | `{"siqs_c128_2lp": 72}` |
| #162 | **137b** | 72 | -0.166 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `261.5->261.2` | `9 k/s` | Saved | UP! | `{"siqs_c128_2lp": 72}` |
| #161 | **136b** | 72 | -0.473 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `243.6->243.2` | `10 k/s` | Saved | UP! | `{"siqs_c128_2lp": 70, "ml_cipher_lap_root": 2}` |
| #160 | **135b** | 72 | -0.293 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `231.9->228.9` | `11 k/s` | Saved | UP! | `{"siqs_c128_2lp": 68, "ml_cipher_lap_root": 4}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `17` | `257` | `1` | `(7, 11)` | 96.7% | 136 | `(13132551846700155688164682144272298957677695477, 5609466633138971264756345513675352780293943490) -> 38844358767592597*338081313821467766690139267041` |
| `17` | `257` | `1` | `(11, 7)` | 96.7% | 136 | `(20206467526373913749665894688389493681707924127, 15112080166455888285649927991800433523579281452) -> 15583818132889057481*1296631374549278776582140967` |
| `19` | `5` | `-1` | `(7, 7)` | 97.2% | 133 | `(14006021144904976073212813335452086059830725609, 11638454247391895029271902331168720979721984961) -> 91512576394624576345237*153050233057668409348357` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 133 | `(1375106696420128085678958861055346667033370547, 1001660522927612657610310961671141174247782095) -> 1355405301556147*1014535427035265263094597555201` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 132 | `(16839158766524343383435053836754868126777875037, 7377471988103001673877659191736183429083706787) -> 48742690742791131788857*345470438950168015676741` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 131 | `(4915040297685485352808061609004586294543934149, 4817349167494381041338683384724181560014608758) -> 27274060303575891970657*180209336012983598013157` |
| `23` | `29` | `1` | `(11, 13)` | 96.9% | 129 | `(10345871044806747470972633660571367021750818743, 9223300250888967428214359294692482401627394557) -> 68530785054252460002941*150966766783955984077123` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 127 | `(15784036235235185145518964527005048000577576087, 12433985830647409697974501085897145246895280996) -> 5928958821116890488011*2662193601179676676370917` |
| `1` | `3` | `1` | `(11, 11)` | 98.8% | 124 | `(21080168893953815497065767810604067626178997671, 5181913975170674793115153358964176318677101610) -> 29360659925959175227901*717973265829621958886771` |
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 123 | `(3253948223328034209370554048524404055463256129, 1951407662242297885774211057772298213623787472) -> 35343212751296019621307*92067131707168115332147` |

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
| #179 | `BLIND_FINAL_TEST` | `(7, 20260402947296917655157860276753370829598307253, 6885430747543850158406075768548019784588215401)` | elim=99.7%, sq_k=[6, 38, 30], lucas_P=[3, 5] | `siqs_c128_2lp` (277p) | `m=17585517182054450319610246466583465443978187103, d=8683029834555821852209539670814568954987007603` | `[2cc1b2c2]` `8969773985288846481971*2258741745391312448807543, d=8683029834555821852209539670814568954987007603, m=17585517182054450319610246466583465443978187103` | **OK** |
| #179 | `BLIND_FINAL_TEST` | `(5, 22092070402183885782310436185038920860752143137, 14659151512672182253840198914537949451995347383)` | elim=99.8%, sq_k=[85, 23, 39], lucas_P=[3, 11] | `siqs_c128_2lp` (318p) | `m=17326122259032164293309525248048943154627900524, d=17673656321747108625846093845866877693678841037` | `[fed46df4]` `7859097888484072252769*2811018607435259581339073, d=17673656321747108625846093845866877693678841037, m=17326122259032164293309525248048943154627900524` | **OK** |
| #179 | `BLIND_PRACTICE` | `(257, 20914586789484969242224887083474195719989768421, 3192527344957602871460744651173847410084171151)` | elim=99.6%, sq_k=[10, 77, 7], lucas_P=[5, 6] | `siqs_c128_2lp` (357p) | `m=12206008459598604436734737377239300278942296076, d=18147676474922755412369840688310472964007469921` | `[0a366d25]` `125710525508193849037*166371007558326930406144633, d=18147676474922755412369840688310472964007469921, m=12206008459598604436734737377239300278942296076` | **OK** |
| #179 | `BLIND_PRACTICE` | `(3, 12642559600846680941693187151491300974469563731, 11805541458371225333582037484775021962615031502)` | elim=99.9%, sq_k=[30, 13, 77], lucas_P=[4, 6] | `siqs_c128_2lp` (290p) | `m=9431294422174723792514819389878721740904436789, d=8428373067231120627795286402418249091703377915` | `[ad29c2ae]` `66003190749812842716167*191544673177524071780693, d=8428373067231120627795286402418249091703377915, m=9431294422174723792514819389878721740904436789` | **OK** |
| #179 | `OPEN_BOOK_TRAIN` | `(7, 14091752751120272735901042018842099056513667993, 11889116989426592862508482614033503970920476434)` | Learned: p%210=101, q%210=13, ln(q/p)=2.22 | `open_book_fit` (0p) | `m=4025867750654516757964943680102091071271914025, d=4026215071748649353114469194508231199866661903` | `[OPEN (Tr]` `39059258977161592325831*360778804312695388025503, d=4026215071748649353114469194508231199866661903, m=4025867750654516757964943680102091071271914025` | **OK** |
| #178 | `BLIND_FINAL_TEST` | `(17, 6863113194534690012141345906696935626389848227, 2506746645705169201250407301379808419961675940)` | elim=99.6%, sq_k=[3, 2, 43], lucas_P=[3, 4] | `siqs_c128_2lp` (235p) | `m=1895557824645923499306669070957083677208263851, d=2825987785984872357940482793161951642741952513` | `[742c3b1c]` `61120164550546001022107*112288853359662301227161, d=2825987785984872357940482793161951642741952513, m=1895557824645923499306669070957083677208263851` | **OK** |
| #178 | `BLIND_FINAL_TEST` | `(7, 10186886707368774504999683203420420356889717531, 6103846589888146791521635898111391781821508194)` | elim=99.7%, sq_k=[22, 11, 1], lucas_P=[4, 6] | `siqs_c128_2lp` (274p) | `m=5208367180615896436848671411269619449524745457, d=1455269529624110643571324044377718122939545559` | `[51f990b4]` `26208651319167503031473*388684125074328809867147, d=1455269529624110643571324044377718122939545559, m=5208367180615896436848671411269619449524745457` | **OK** |
| #178 | `BLIND_PRACTICE` | `(3, 10476469497869920627842795179433736162088188003, 3112201611198851283491080100309251215017892192)` | elim=99.9%, sq_k=[30, 6, 47], lucas_P=[3, 4] | `siqs_c128_2lp` (446p) | `m=4447229705078072675471609772071147736179205696, d=6984312998579947085228127070506575449304785099` | `[edac6572]` `17856068053799814476219*586717605819188316534137, d=6984312998579947085228127070506575449304785099, m=4447229705078072675471609772071147736179205696` | **OK** |
| #178 | `BLIND_PRACTICE` | `(7, 5719647221567484772294128188260354994258273749, 2455386141427688348077818571896678510098398881)` | elim=99.7%, sq_k=[91, 14, 10], lucas_P=[5, 6] | `siqs_c128_2lp` (264p) | `m=4866929178887058730269469663905062693120155780, d=3268369840895705584166933137422278163958678535` | `[a25cc02c]` `2870837674700319235427*1992326933693507011350887, d=3268369840895705584166933137422278163958678535, m=4866929178887058730269469663905062693120155780` | **OK** |
| #178 | `OPEN_BOOK_TRAIN` | `(257, 6911030854319202242314805520353531542310608699, 4713691532142732573322714371105479650441095137)` | Learned: p%210=29, q%210=71, ln(q/p)=4.23 | `open_book_fit` (0p) | `m=2893806649742316232081407006990598910483560943, d=3764763889512405890754765231680080076040476193` | `[OPEN (Tr]` `10004839512486495411029*690768787014916226609231, d=3764763889512405890754765231680080076040476193, m=2893806649742316232081407006990598910483560943` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 154b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 26.2 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 153b | `python_ml` | Compression + ECM + Lucas + Atlas (`popcount_n`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 152b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_71`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 9.0 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 151b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_61`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.5 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 150b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_31`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 4.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 149b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_67`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.2 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 148b | `python_ml` | Compression + ECM + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 5.6 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 147b | `python_ml` | Compression + ECM + Lucas + Atlas (`min_sq_overhang`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 6.0 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 146b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_97`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.5 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 145b | `python_ml` | Compression + ECM + Lucas + Atlas (`popcount_n`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 0.4 probes | `+0.0%` | `+0.0%` | **REJECTED** |
| 144b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_41`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 11.3 probes | `+0.0%` | `+0.0%` | **VERIFIED** |
| 143b | `python_ml` | Compression + ECM + Lucas + Atlas (`popcount_n`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 9.8 probes | `+0.0%` | `+0.0%` | **VERIFIED** |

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
    n_bits: int, ks_score: float, gmap: dict,
) -> tuple[int, int, int, int, bool]:
    """
    v11.0 Self-Fitting Subexponential Scaling Law (72b -> 200b+):
    Reads online-fitted formula genes (`fb_anchor`, `fb_slope`, `m_anchor`, `m_slope`, `ks_alpha`)
    learned automatically by `local_evolution.py`, and adapts each key via its public KS score.
    """
    fb_anchor = max(6000.0, min(32000.0, float(gmap.get("fb_anchor", 12800.0))))
    fb_slope = max(0.025, min(0.055, float(gmap.get("fb_slope", 0.0390))))
    m_anchor = max(24000.0, min(90000.0, float(gmap.get("m_anchor", 46000.0))))
    m_slope = max(0.015, min(0.042, float(gmap.get("m_slope", 0.0265))))
    ks_alpha = max(0.0, min(0.20, float(gmap.get("ks_alpha", 0.075))))
    fb_scale = max(0.60, min(1.85, float(gmap.get("qs_fb_scale", 1.0))))
    w_scale = max(0.60, min(1.85, float(gmap.get("qs_width_scale", 1.0))))
    base_lp = max(48, min(175, int(gmap.get("lp_mult", 95))))
    lp2_min_b = max(92, min(140, int(gmap.get("siqs_2lp_min_bits", 108))))

    db = float(n_bits - 126)
    ks_delta = max(-1.2, min(1.2, 4.85 - ks_score))
    ks_boost = math.exp(ks_alpha * ks_delta)

    fb = int(fb_anchor * math.exp(fb_slope * db) * fb_scale * ks_boost)
    hw = int(m_anchor * math.exp(m_slope * db) * w_scale * (1.0 + 0.04 * ks_delta))
    fb = max(1200, min(175000, fb))
    hw = max(14000, min(294912, hw))
    max_polys = max(140, min(2000, int(110.0 * math.exp(0.048 * max(0.0, n_bits - 110)))))
    lp_mult = max(56, min(180, base_lp + max(0, (n_bits - 126) // 2)))
    use_2lp = (n_bits >= lp2_min_b) and bool(gmap.get("use_2lp", True))
    return fb, hw, max_polys, lp_mult, use_2lp


def _run_hyper_siqs(n: int, n_bits: int, gmap: dict, budget: ProbeBudget) -> tuple[int, str]:
    if budget.limit - budget.used < 44:
        return 0, ""
    max_k = 383 if n_bits >= 116 else 255
    k_ent, ks_sc = budget.qs_entangle_k(n, max_k)
    fb_b, hw, max_p, lp_m, use_2lp = _scale_hyper_siqs(n_bits, ks_sc, gmap)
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

    # v11.0 Hyper-SIQS Autonomous Router (direct fast-path above skip_ecm_above_bits)
    qs_mode = str(gmap.get("qs_mode") or "siqs_hyper")
    qs_min_bits = max(50, min(95, int(gmap.get("qs_min_bits", 72))))
    skip_ecm_bits = max(84, min(140, int(gmap.get("skip_ecm_above_bits", 96))))
    lucas_b1_n = max(16, min(len(_W4_EXT_CHUNKS), int(gmap.get("lucas_b1_chunks", 30))))
    lucas_k_max = max(60, min(240, int(gmap.get("lucas_k_max", 120))))
    ecm_w3_n = max(4, min(len(_W3_CHUNKS), int(gmap.get("ecm_wave3_chunks", 4))))
    ecm_k_van = max(35, min(140, int(gmap.get("ecm_k_vanguard", 60))))
    v_sigs = _clean_sigmas(gmap.get("vanguard_sigmas"), _DEF_VANGUARD, 4)

    if n_bits >= skip_ecm_bits and qs_mode in ("siqs_hyper", "siqs_adaptive", "siqs_direct", "qs_early"):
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
