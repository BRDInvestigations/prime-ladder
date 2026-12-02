# Prime Ladder v7 (Path B) — Autonomous Compression, ECM & Theorist Report
- **Unlocked AI Stage:** **`41-bit` RSA** (`n <= 2,199,023,255,551`, ~`13` digits) | **Interactive Decrypt Limit:** `7 char(s) (A-Z/0-9)` OR integer `<= 1,099,511,627,775`
- **Active Stage Blind Score:** `100.0%` accuracy | `116.4` avg fair probes (Cap: `2048`, anti-unroll & anti-primorial enforced) | `1314` keys/sec
- **Latest Bit-by-Bit Prime Accuracy Map:** `{"b1": 0.486, "b2": 0.486, "b3": 0.389, "b4": 0.597, "b5": 0.556, "b6": 0.569, "b7": 0.514, "b8": 0.458, "b9": 0.583, "b10": 0.472, "b11": 0.514, "b12": 0.5, "b13": 0.472}`
- **Open Cost & Budget Ledger:** This run: **`£0.3358`** (cap `£1.50`, rem `£1.16`) | Lifetime: **`£1.2896` / `$1.6590`** (cap `£15.00`, rem `£13.71`) | `8` API calls vs `30` £0.00 local cycles | Tokens: `283244` (`137560` thinking)
- **Permanent DB Memory (`data/rsa_lab.db`):** `38` cycles | `8` user tests | `4364` Mod-210 wheel rules (`4850` hits) | `1261` Mod-30 rules | Full archive: `reports/FULL_HISTORY.md`
- **Latest £0.00 Compression & Algebraic Simulation (`72` hard keys):** `lucas_p_plus_1_best(jacobi_nonres_first)`: `40.3%` | `pollard_p_minus_1_best(base_cipher_plus_2)`: `30.6%` | `fair_twisted_orbit_best(shift_c_mod_29)`: `30.6%` | `empirical_lehman_top_k`: `[40, 42, 60, 10, 15, 24]` | `empirical_lehman_peak_rate`: `4.2%` | `ecm_suyama_4curve`: `75.0%`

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
| #38 | **40b** | 72 | -0.086 | 99.6% | 87.5% | **100.0%** | `+12.5%` | `670.3->89.6` | `2016 k/s` | Yes | UP! | `{"ecm_wave1": 62, "ecm_wave2": 9, "ml_cipher_lap_root": 1}` |
| #37 | **40b** | 72 | -0.245 | 99.7% | 88.9% | **88.9%** | `+0.0%` | `648.6->623.9` | `2135 k/s` | Yes | - | `{"pollard_p_minus_1": 25, "lucas_p_plus_1": 13, "budget_exhausted": 8, "fair_brent_orbit": 21, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1, "ml_squfof_shrink_restore": 2}` |
| #36 | **39b** | 72 | -0.210 | 99.6% | 88.9% | **91.7%** | `+2.8%` | `832.9->495.3` | `2622 k/s` | Yes | UP! | `{"lucas_p_plus_1": 11, "pollard_p_minus_1": 32, "fair_brent_orbit": 19, "ml_cipher_lap_root": 2, "ml_bit_beam": 1, "budget_exhausted": 6, "ml_squfof_shrink_restore": 1}` |
| #35 | **38b** | 72 | -0.131 | 99.6% | 83.3% | **91.7%** | `+8.3%` | `928.6->820.9` | `1948 k/s` | Saved | UP! | `{"lucas_p_plus_1": 15, "ml_squfof_shrink_restore": 32, "fair_brent_orbit": 5, "pollard_p_minus_1": 9, "budget_exhausted": 6, "ml_bit_beam": 2, "ml_lehman_warp": 3}` |
| #34 | **37b** | 70 | 0.910 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `24.9->31.2` | `7471 k/s` | Saved | UP! | `{"pollard_rho": 45, "primorial_gcd": 24, "ml_lehman_warp": 1}` |
| #33 | **36b** | 71 | 0.930 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `22.6->29.4` | `8336 k/s` | Saved | UP! | `{"pollard_rho": 45, "ml_lehman_warp": 4, "primorial_gcd": 20, "ml_cipher_lap_root": 2}` |
| #32 | **35b** | 72 | 0.895 | 99.7% | 100.0% | **100.0%** | `+0.0%` | `17.9->23.2` | `10603 k/s` | Saved | UP! | `{"pollard_rho": 39, "primorial_gcd": 30, "ml_lehman_warp": 2, "ml_cipher_lap_root": 1}` |
| #31 | **34b** | 71 | 0.896 | 99.7% | 98.6% | **100.0%** | `+1.4%` | `49.8->26.6` | `9543 k/s` | Yes | UP! | `{"primorial_gcd": 25, "pollard_rho": 44, "ml_residue_fermat": 1, "ml_lehman_warp": 1}` |
| #30 | **33b** | 71 | 0.852 | 99.7% | 98.6% | **93.0%** | `-5.6%` | `46.9->67.5` | `11587 k/s` | Saved | UP! | `{"pollard_rho": 43, "primorial_gcd": 16, "budget_exhausted": 5, "ml_lehman_warp": 4, "ml_prime_atlas_window": 1, "ml_cipher_lap_root": 2}` |
| #29 | **32b** | 70 | 0.904 | 99.7% | 100.0% | **95.7%** | `-4.3%` | `32.0->53.5` | `14471 k/s` | Saved | UP! | `{"ml_lehman_warp": 5, "pollard_rho": 34, "primorial_gcd": 27, "budget_exhausted": 3, "ml_residue_fermat": 1}` |
| #28 | **31b** | 70 | 0.905 | 96.8% | 100.0% | **100.0%** | `+0.0%` | `22.7->28.4` | `28907 k/s` | Saved | UP! | `{"primorial_gcd": 41, "pollard_rho": 23, "ml_lehman_warp": 3, "ml_residue_fermat": 2, "ml_cipher_lap_root": 1}` |
| #27 | **30b** | 69 | 0.926 | 97.1% | 100.0% | **100.0%** | `+0.0%` | `19.3->23.5` | `43561 k/s` | Saved | UP! | `{"pollard_rho": 18, "primorial_gcd": 45, "ml_lehman_warp": 5, "ml_residue_fermat": 1}` |
| #26 | **29b** | 71 | 0.931 | 97.0% | 100.0% | **100.0%** | `+0.0%` | `14.0->18.3` | `58720 k/s` | Saved | UP! | `{"pollard_rho": 14, "ml_residue_fermat": 4, "primorial_gcd": 50, "ml_lehman_warp": 3}` |
| #25 | **28b** | 66 | 0.940 | 97.1% | 100.0% | **100.0%** | `+0.0%` | `15.2->19.3` | `59442 k/s` | Saved | UP! | `{"primorial_gcd": 42, "pollard_rho": 14, "ml_lehman_warp": 9, "ml_residue_fermat": 1}` |
| #24 | **27b** | 70 | 0.894 | 97.0% | 100.0% | **100.0%** | `+0.0%` | `31.2->12.5` | `74029 k/s` | Yes | UP! | `{"primorial_gcd": 53, "pollard_rho": 9, "ml_lehman_warp": 8}` |
| #23 | **26b** | 70 | 0.863 | 97.0% | 100.0% | **97.1%** | `-2.9%` | `19.2->30.8` | `55107 k/s` | Saved | UP! | `{"pollard_rho": 14, "primorial_gcd": 38, "ml_prime_pair_sieve": 9, "budget_exhausted": 2, "ml_lehman_warp": 4, "ml_cipher_lap_root": 1, "ml_residue_fermat": 2}` |
| #22 | **25b** | 69 | 0.876 | 96.8% | 100.0% | **100.0%** | `+0.0%` | `13.7->24.3` | `66562 k/s` | Saved | UP! | `{"primorial_gcd": 42, "pollard_rho": 11, "ml_lehman_warp": 11, "ml_cipher_lap_root": 3, "ml_prime_pair_sieve": 2}` |
| #21 | **24b** | 66 | 0.935 | 97.0% | 100.0% | **98.5%** | `-1.5%` | `14.4->26.9` | `65029 k/s` | Saved | UP! | `{"pollard_rho": 10, "primorial_gcd": 38, "ml_prime_pair_sieve": 5, "ml_cipher_lap_root": 2, "ml_lehman_warp": 7, "budget_exhausted": 1, "ml_residue_fermat": 3}` |
| #20 | **23b** | 67 | 0.948 | 97.3% | 100.0% | **100.0%** | `+0.0%` | `14.1->22.4` | `73934 k/s` | Saved | UP! | `{"primorial_gcd": 40, "pollard_rho": 6, "ml_prime_pair_sieve": 6, "ml_lehman_warp": 12, "ml_bit_beam": 1, "ml_residue_fermat": 2}` |
| #19 | **22b** | 69 | 0.781 | 97.0% | 59.4% | **100.0%** | `+40.6%` | `54.8->10.3` | `109082 k/s` | Yes | UP! | `{"primorial_gcd": 52, "ml_lehman_warp": 5, "ml_prime_pair_sieve": 6, "pollard_rho": 2, "ml_residue_fermat": 1, "ml_cipher_lap_root": 3}` |

## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)
| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |
|---:|---:|---:|---|---:|---:|---|
| `19` | `5` | `1` | `(7, 7)` | 97.2% | 41 | `(694450196989, 588206905906) -> 110557*6281377` |
| `17` | `13` | `-1` | `(11, 7)` | 97.2% | 40 | `(1083287395907, 411504405931) -> 105761*10242787` |
| `19` | `257` | `1` | `(7, 7)` | 95.0% | 39 | `(638440516009, 575082560241) -> 534637*1194157` |
| `23` | `5` | `-1` | `(7, 29)` | 98.1% | 39 | `(905084809763, 176036755316) -> 306847*2949629` |
| `17` | `29` | `-1` | `(7, 11)` | 96.9% | 36 | `(971979399047, 228188427920) -> 246637*3940931` |
| `23` | `7` | `1` | `(7, 29)` | 97.7% | 35 | `(721566708353, 99335829594) -> 97327*7413839` |
| `17` | `29` | `1` | `(7, 11)` | 96.9% | 35 | `(969605179427, 529127824866) -> 340297*2849291` |
| `17` | `257` | `-1` | `(7, 11)` | 96.7% | 35 | `(140650517327, 110323892271) -> 56767*2477681` |
| `17` | `13` | `-1` | `(7, 11)` | 97.2% | 34 | `(1092477642497, 206674207508) -> 595057*1835921` |
| `17` | `13` | `1` | `(7, 11)` | 97.2% | 33 | `(680292096947, 542231906933) -> 36277*18752711` |

## 3. Evolved Equations & Simulated Compression Formulas (£0.00 Local Discovery)
| Bits | Source | Target / Loop Family | Discovered Public Formula | Train / Sim Score | Unseen Val Score | Status |
|---:|---|---|---|---:|---:|:---:|
| 9b | `python_genetic` | `log_q_over_p` | `((n_mod12 diff_sq n_mod7) diff_sq r_norm)` | 0.310 | **0.984** | **VERIFIED** |
| 40b | `python_algebra_sim` | `squfof_compress_profile` | `SQUFOF k=[5, 33, 21, 1, 11] (<=140 steps, median_depth=51)` | 0.917 | **0.917** | **VERIFIED** |
| 6b | `python_genetic` | `p_over_isqrt_n` | `((n_mod30 - sq_gap) /+ euler_res)` | 0.794 | **0.802** | **VERIFIED** |
| 7b | `python_genetic` | `log_q_over_p` | `((n_mod7 /+ n_mod12) + n_mod7)` | 0.878 | **0.783** | **VERIFIED** |
| 7b | `python_genetic` | `p_over_isqrt_n` | `((pop_diff + n_mod7) - pop_diff)` | 0.827 | **0.736** | **VERIFIED** |
| 6b | `python_genetic` | `log_q_over_p` | `((e_inv - sq_gap) diff_sq pop_diff)` | 0.668 | **0.723** | **VERIFIED** |
| 40b | `python_algebra_sim` | `ecm_suyama_twisted_clock` | `4-curve Suyama ECM sigma=[6, 23, 11, 17] (B1=97, rigid_rescue=0.58)` | 0.750 | **0.583** | **VERIFIED** |
| 9b | `python_genetic` | `p_over_isqrt_n` | `(r_norm diff_sq sq_gap)` | 0.332 | **0.413** | **VERIFIED** |
| 38b | `python_algebra_sim` | `p_plus_1_lucas_loop` | `gcd(V_M(cipher_twist_P, 1) - 2, n) over smooth q^a <= 97` | 0.412 | **0.412** | **VERIFIED** |
| 40b | `python_algebra_sim` | `p_plus_1_lucas_loop` | `gcd(V_M(jacobi_nonres_first, 1) - 2, n) over smooth q^a <= 97` | 0.403 | **0.403** | **VERIFIED** |

## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)
| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |
|---:|---|---|---|---|---|---|---|
| #38 | `BLIND_FINAL_TEST` | `(29, 1079383339079, 694653590486)` | elim=99.6%, sq_k=[23, 19, 15], lucas_P=[17, 20] | `ecm_wave1` (93p) | `m=772602112282, d=1042161215957` | `[1f808c0d]` `996253*1083443, d=1042161215957, m=772602112282` | **OK** |
| #38 | `BLIND_FINAL_TEST` | `(17, 1088420813201, 914454654234)` | elim=99.6%, sq_k=[21, 29, 17], lucas_P=[5, 8] | `ecm_wave1` (57p) | `m=199231273172, d=640240479353` | `[3cd27af6]` `91411*11906891, d=640240479353, m=199231273172` | **OK** |
| #38 | `BLIND_PRACTICE` | `(13, 686389627409, 487217199172)` | elim=99.6%, sq_k=[85, 77, 105], lucas_P=[19, 20] | `ecm_wave1` (57p) | `m=312475836791, d=52797656137` | `[0ac1bcfe]` `34211*20063419, d=52797656137, m=312475836791` | **OK** |
| #38 | `BLIND_PRACTICE` | `(13, 612050689247, 303772899763)` | elim=99.6%, sq_k=[39, 43, 35], lucas_P=[21, 22] | `ecm_wave1` (84p) | `m=48275816768, d=470804864677` | `[07c9ceba]` `145031*4220137, d=470804864677, m=48275816768` | **OK** |
| #38 | `OPEN_BOOK_TRAIN` | `(257, 679894279489, 15434692483)` | Learned: p%210=83, q%210=23, ln(q/p)=5.39 | `open_book_fit` (0p) | `m=670156237168, d=394172846961` | `[OPEN (Tr]` `55733*12199133, d=394172846961, m=670156237168` | **OK** |
| #37 | `BLIND_FINAL_TEST` | `(17, 582309156347, 536815283422)` | elim=99.6%, sq_k=[51, 55, 43], lucas_P=[16, 18] | `lucas_p_plus_1` (251p) | `m=528161417466, d=34252805921` | `[90e3025d]` `51059*11404633, d=34252805921, m=528161417466` | **OK** |
| #37 | `BLIND_FINAL_TEST` | `(7, 563067989273, 537346446089)` | elim=99.7%, sq_k=[21, 17, 29], lucas_P=[14, 15] | `pollard_p_minus_1` (142p) | `m=430543820561, d=321752193463` | `[2b5f3338]` `481633*1169081, d=321752193463, m=430543820561` | **OK** |
| #37 | `BLIND_PRACTICE` | `(11, 744729785179, 680171503271)` | elim=99.6%, sq_k=[91, 55, 51], lucas_P=[6, 8] | `pollard_p_minus_1` (186p) | `m=438832185753, d=203105519123` | `[a7df0e24]` `78643*9469753, d=203105519123, m=438832185753` | **OK** |
| #37 | `BLIND_PRACTICE` | `(23, 1072065477517, 814563721529)` | elim=99.6%, sq_k=[33, 29, 21], lucas_P=[9, 10] | `budget_exhausted` (2048p) | `m=None, d=None` | `[37ec5f85]` `567751*1888267, d=233057178587, m=909435390505` | **MISS** |
| #37 | `OPEN_BOOK_TRAIN` | `(7, 1053301118531, 1043218971751)` | Learned: p%210=107, q%210=163, ln(q/p)=0.28 | `open_book_fit` (0p) | `m=7943612982, d=902827753159` | `[OPEN (Tr]` `890927*1182253, d=902827753159, m=7943612982` | **OK** |

## 5. Hypothesis & Pattern Ledger (Latest 12)
| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 40b | `gemini_hydrogen` | Mod-8 Discriminant Conditioning for SQUFOF Multipliers | Multipliers k satisfying (k*n) mod 8 == 1 (e.g. k in {1,3,5,7,11,15,33} matched to n mod 8) maximize small-Q density and early square emergence in SQUFOF. | `+15.3%` | `+12.5%` | **VERIFIED** |
| 40b | `gemini_hydrogen` | SQUFOF Half-Period Dead-Multiplier Retirement | When forward SQUFOF hits P_cur == P_prev or Q_next == 1 with gcd(Q_cur, n) == 1, the multiplier k has entered its trivial mirror cycle; retiring k immediately and rotating in the next multiplier avoids infinite cycle stalls and wasted reverse restores. | `+15.3%` | `+12.5%` | **VERIFIED** |
| 40b | `gemini_hydrogen` | Unified Mod-30 Symmetric BSGS Stage-2 for Both (p+1) and (p-1) | Setting v1 = V_M(P) for Lucas (p+1) or v1 = (b + b^-1) mod n for Pollard (p-1) after Stage-1 M, every prime q = 30k +/- r > 5 satisfies V_{30k}(v1) == V_r(v1) (mod p) for r in {1, 7, 11, 13}, covering primes up to 1213 in ~42 probes. | `+15.3%` | `+12.5%` | **VERIFIED** |
| 40b | `python_ml` | Compression + ECM + Lucas + Atlas (`n_mod_89`) | Eliminated 99.6% Mod-210 pairs; trained 434 keys; saved 41.4 probes | `-1.4%` | `+0.0%` | **VERIFIED** |
| 40b | `gemini_hydrogen` | Odd-k Lehman Mod-4 Stride-4 Sieve | For odd k, 4kn = a^2 - b^2 forces a = 2m with m even when kn = 3 (mod 4) and m odd when kn = 1 (mod 4), giving stride=4 in a. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `gemini_hydrogen` | 2-Seed Williams (p+1) Jacobi Coverage | Running 2 distinct Lucas seeds P1, P2 raises P(Jacobi(P^2-4, p) == -1) from 50% to 75%, eliminating misses on smooth p+1 primes such as 567751. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `gemini_hydrogen` | 6k +/- 1 Wheel for Pollard (p-1) and Williams (p+1) Stage-2 | Stepping two progressions by d6 = acc^6 mod n (or Lucas V_{m+6} = V_m * V_6 - V_{m-6} mod n) tests both 6k-1 and 6k+1 in 1 probe (4 mod ops), doubling Stage-2 prime coverage. | `+0.0%` | `+0.0%` | **REJECTED** |
| 40b | `python_ml` | SQUFOF + Lucas + Atlas (`n_mod_19`) | Eliminated 99.7% Mod-210 pairs; trained 432 keys; saved 24.7 probes | `-2.8%` | `+0.0%` | **VERIFIED** |
| 39b | `gemini_hydrogen` | Round-Robin SQUFOF Multiplier Racing + Unbalanced Brent Budget | Interleaving 3 SQUFOF multipliers avoids stalling on a single slow discriminant while reserving >= 800 probes for Brent's Rho resolves unbalanced 39-bit semiprimes with sqrt(p) <= 550. | `+6.9%` | `+2.8%` | **VERIFIED** |
| 39b | `gemini_hydrogen` | Stage-2 Lucas V-Sequence Stepping | Using V_{m+2} = V_m * V_2 - V_{m-2} (mod n) after Stage-1 Lucas V_M(P) extends Williams (p+1) to all odd prime factors q in [129, 365] at 1 probe per odd step. | `+6.9%` | `+2.8%` | **VERIFIED** |
| 39b | `python_ml` | SQUFOF + Lucas + Atlas (`n_mod_47`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved -72.3 probes | `-4.2%` | `-6.9%` | **REJECTED** |
| 38b | `python_ml` | SQUFOF + Lucas + Atlas (`mantissa_2`) | Eliminated 99.6% Mod-210 pairs; trained 432 keys; saved 107.7 probes | `+0.0%` | `+8.3%` | **VERIFIED** |

## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)
| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |
|---:|---:|---|---:|---:|---:|---|
| #37 | 40b | `(7, 921058920293, 911645308618)` | `23.871` | `899.172` | 2048 | `budget_exhausted` |
| #37 | 40b | `(11, 997846885873, 136634169396)` | `24.291` | `28.784` | 2048 | `budget_exhausted` |
| #37 | 40b | `(11, 904371342557, 426118649514)` | `64.032` | `5.245` | 2048 | `budget_exhausted` |
| #36 | 39b | `(23, 285251967487, 19476674181)` | `225.114` | `39.067` | 2048 | `budget_exhausted` |
| #36 | 39b | `(257, 320590873531, 257606099016)` | `17.508` | `8.457` | 2048 | `budget_exhausted` |
| #36 | 39b | `(13, 446764614217, 245176674091)` | `112.674` | `13.231` | 2048 | `budget_exhausted` |

## 7. Latest Gemini Tournament Self-Edit Audit (Call #8 [high] — PROMOTED)
- **Rationale & Cost:** [Variant-B(Theorist)] Variant B (Out-of-the-Box Theorist) tests an ECM-First 3-Wave Twisted-Clock Compression hypothesis: (1) runs 10 Suyama-Montgomery curves across progressive B1 compression waves (W1<=47 at 5 probes/curve, W2<=139 at 11 probes/curve, W3<=283 on top 6 curves), exploiting ECM's 75% base hit rate and 58.3% rigid-key rescue rate immediately before slower cycles; (2) follows with Mod-8 & quadratic-residue scored adaptive SQUFOF (ranking multipliers dynamically by `(k*n)%8 == 1`, `(k*n)%3 == 1`, `(k*n)%5 in {1,4}` and racing 3 discriminants concurrently); (3) runs extended Mod-30 symmetric BSGS Stage 2 (primes up to 1393) on `p-1` and Jacobi-selected `p+1`; and (4) closes with multi-seed rotating Brent Rho. (`68853` tokens, `42712` thinking, **`£0.3358`**)
```diff
--- a/src/active_solver.py
+++ b/src/active_solver.py
@@ -2,12 +2,14 @@
 from probe_budget import ProbeBudget
 
 _TINY_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
-_SMOOTH_POWERS = (
-    64, 81, 125, 49, 121, 169, 17, 19, 23, 29, 31, 37, 41, 43,
-    47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127,
+_ECM_W1 = (64, 81, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
+_ECM_W2 = (53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139)
+_ECM_W3 = (
+    149, 151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
+    211, 223, 227, 229, 233, 239, 241, 251, 257, 263, 269, 271, 277, 281, 283,
 )
-_DEFAULT_FAREY_K = (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 15)
-_DEFAULT_SQUFOF_K = (3, 5, 7, 11, 15, 21, 33, 35, 1)
+_ECM_SIGMAS = (6, 23, 11, 17, 29, 37, 7, 13, 19, 31)
+_CAND_SQUFOF_K = (1, 3, 5, 7, 11, 15, 21, 33, 35, 13, 17, 19, 23, 29, 39, 55, 77)
 _QR64 = (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57)
 
 
@@ -32,124 +34,243 @@
     while lo <= hi and budget.used < budget.limit:
         budget.step()
         mid = (lo + hi) >> 1
-        p = pow(mid, e)
-        if p == val:
+        p_val = pow(mid, e)
+        if p_val == val:
             return mid
-        if p < val:
+        if p_val < val:
             lo = mid + 1
         else:
             hi = mid - 1
     return None
 
 
-def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, budget: ProbeBudget) -> int:
-    if r <= 1:
+def _jacobi(a: int, n: int, budget: ProbeBudget) -> int:
+    if n <= 0 or (n & 1) == 0:
         return 0
+    a %= n
+    result = 1
+    while a != 0 and budget.used < budget.limit:
+        budget.step()
+        tz = (a & -a).bit_length() - 1
+        if tz:
+            a >>= tz
+            if (tz & 1) == 1 and (n & 7) in (3, 5):
+                result = -result
+        a, n = n, a
+        if (a & 3) == 3 and (n & 3) == 3:
+            result = -result
+        a %= n
+    return result if n == 1 else 0
+
+
+def _build_exp(powers: tuple[int, ...], budget: ProbeBudget) -> int:
+    k = 1
+    for q in powers:
+        if budget.used >= budget.limit:
+            break
+        budget.step()
+        k *= q
+    return k
+
+
+def _squfof_reverse_restore(D: int, S: int, P_sq: int, r: int, n: int, max_rev: int, budget: ProbeBudget) -> int:
+    if r <= 1 or budget.used >= budget.limit:
+        return 0
+    g = budget.gcd(r, n)
+    if 1 < g < n:
+        return g
     b0 = (S - P_sq) // r
     P_prev = b0 * r + P_sq
     Q_prev = r
     Q_cur = (D - P_prev * P_prev) // Q_prev
-    max_rev = min(budget.limit - budget.used, 384)
-    for _ in range(max_rev):
+    limit_rev = min(max_rev, budget.limit - budget.used)
+    for _ in range(limit_rev):
         budget.step()
         if Q_cur <= 0:
             return 0
         q_step = (S + P_prev) // Q_cur
         P_cur = q_step * Q_cur - P_prev
         if P_cur == P_prev:
-            if budget.used >= budget.limit:
-                return 0
-            f = budget.gcd(Q_cur, n)
-            return f if 1 < f < n else 0
+            if budget.used < budget.limit:
+                f = budget.gcd(Q_cur, n)
+                return f if 1 < f < n else 0
+            return 0
         Q_next = Q_prev + q_step * (P_prev - P_cur)
         Q_prev, P_prev, Q_cur = Q_cur, P_cur, Q_next
     return 0
 
 
-def _squfof_race(n: int, squfof_ks: list[int] | tuple[int, ...], end_limit: int, budget: ProbeBudget) -> int:
-    states = []
-    for k in squfof_ks:
-        if len(states) >= 2 or budget.used >= end_limit or budget.used >= budget.limit:
-            break
-        if k <= 0:
-            budget.step()
-            continue
-        g = budget.gcd(k, n)
-        if 1 < g < n:
-            return g
-        if g == 1:
-            D = k * n
-            S = math.isqrt(D)
-            if S * S == D:
-                return budget.gcd(S, n) if budget.used < budget.limit else 0
-            states.append([D, S, 1, S,
```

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
