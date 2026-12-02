# Prime Ladder v7 — Complete Permanent History (Never Truncated)
- Total Cycles: `57` | Total Decrypt Runs: `8` | Lifetime Spend: `£1.9525` / `£15.00`

## All Interactive Decrypt Runs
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

## All Learning Cycles
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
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
| #46 | **48b** | 72 | -0.452 | 99.7% | 93.1% | **93.1%** | `+0.0%` | `354.7->362.2` | `347 k/s` | Saved | UP! | `{"budget_exhausted": 5, "ecm_wave1": 19, "ecm_wave3": 10, "ml_cipher_lap_root": 2, "ecm_wave2": 32, "pollard_p_minus_1": 4}` |
| #45 | **47b** | 72 | -0.315 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `223.5->231.3` | `460 k/s` | Saved | UP! | `{"ecm_wave1": 31, "ecm_wave2": 29, "lucas_p_plus_1": 1, "ecm_wave3": 8, "budget_exhausted": 2, "ml_cipher_lap_root": 1}` |
| #44 | **46b** | 72 | -0.199 | 99.6% | 97.2% | **97.2%** | `+0.0%` | `210.8->231.3` | `328 k/s` | Saved | UP! | `{"ecm_wave1": 38, "ecm_wave2": 26, "ecm_wave3": 2, "budget_exhausted": 2, "lucas_p_plus_1": 2, "ml_cipher_lap_root": 1, "fair_brent_orbit": 1}` |
| #43 | **45b** | 72 | -0.317 | 99.6% | 95.8% | **95.8%** | `+0.0%` | `220.9->228.6` | `591 k/s` | Saved | UP! | `{"ecm_wave1": 44, "ecm_wave2": 20, "budget_exhausted": 3, "ecm_wave3": 3, "lucas_p_plus_1": 2}` |
| #42 | **44b** | 72 | -0.119 | 99.6% | 98.6% | **98.6%** | `+0.0%` | `159.2->167.1` | `806 k/s` | Saved | UP! | `{"ecm_wave1": 50, "ecm_wave2": 20, "budget_exhausted": 1, "fair_brent_orbit": 1}` |
| #41 | **43b** | 72 | -0.303 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `122.1->130.0` | `803 k/s` | Saved | UP! | `{"ecm_wave2": 18, "ecm_wave1": 49, "ecm_wave3": 3, "pollard_p_minus_1": 1, "ml_cipher_lap_root": 1}` |
| #40 | **42b** | 72 | -0.118 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `104.3->112.0` | `947 k/s` | Saved | UP! | `{"ecm_wave1": 47, "ecm_wave2": 22, "ml_cipher_lap_root": 3}` |
| #39 | **41b** | 72 | -0.015 | 99.6% | 100.0% | **100.0%** | `+0.0%` | `95.6->103.8` | `1026 k/s` | Saved | UP! | `{"ecm_wave1": 56, "ecm_wave2": 16}` |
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
| #18 | **21b** | 70 | 0.892 | 97.1% | 75.7% | **95.7%** | `+20.0%` | `37.9->29.9` | `74573 k/s` | Saved | UP! | `{"primorial_gcd": 36, "ml_bit_beam": 5, "ml_cipher_lap_root": 1, "budget_exhausted": 3, "ml_lehman_warp": 11, "ml_residue_fermat": 10, "ml_prime_pair_sieve": 4}` |
| #17 | **20b** | 70 | 0.914 | 97.0% | 64.3% | **95.7%** | `+31.4%` | `51.7->22.9` | `86372 k/s` | Saved | UP! | `{"primorial_gcd": 30, "ml_lehman_warp": 11, "ml_bit_beam": 11, "ml_prime_pair_sieve": 11, "ml_cipher_lap_root": 2, "budget_exhausted": 3, "ml_residue_fermat": 2}` |
| #16 | **20b** | 67 | 0.642 | 97.2% | 65.7% | **86.6%** | `+20.9%` | `54.6->36.7` | `48973 k/s` | Saved | - | `{"primorial_gcd": 25, "ml_lehman_warp": 10, "budget_exhausted": 9, "ml_residue_fermat": 6, "ml_cipher_lap_root": 2, "ml_prime_pair_sieve": 14, "ml_bit_beam": 1}` |
| #15 | **19b** | 69 | 0.666 | 96.9% | 78.3% | **95.7%** | `+17.4%` | `37.2->24.0` | `66370 k/s` | Saved | UP! | `{"primorial_gcd": 34, "ml_residue_fermat": 8, "ml_prime_pair_sieve": 12, "ml_lehman_warp": 8, "ml_bit_beam": 2, "budget_exhausted": 3, "ml_cipher_lap_root": 2}` |
| #14 | **18b** | 68 | 0.728 | 97.2% | 25.0% | **100.0%** | `+75.0%` | `102.9->19.4` | `73916 k/s` | Yes | UP! | `{"ml_prime_pair_sieve": 18, "ml_lehman_warp": 9, "ml_residue_fermat": 6, "primorial_gcd": 34, "ml_cipher_lap_root": 1}` |
| #13 | **17b** | 64 | 0.785 | 97.3% | 25.0% | **95.3%** | `+70.3%` | `100.5->31.3` | `85505 k/s` | Saved | UP! | `{"budget_exhausted": 3, "ml_residue_fermat": 6, "ml_bit_beam": 24, "ml_prime_pair_sieve": 21, "ml_lehman_warp": 9, "ml_cipher_lap_root": 1}` |
| #12 | **16b** | 67 | 0.766 | 97.0% | 22.4% | **94.0%** | `+71.6%` | `106.9->24.6` | `98048 k/s` | Saved | UP! | `{"ml_cipher_lap_root": 2, "ml_prime_pair_sieve": 9, "ml_bit_beam": 40, "ml_residue_fermat": 2, "ml_lehman_warp": 9, "budget_exhausted": 4, "ml_totient_jump": 1}` |
| #11 | **15b** | 69 | 0.883 | 97.4% | 27.5% | **98.6%** | `+71.0%` | `104.8->18.5` | `117404 k/s` | Saved | UP! | `{"ml_bit_beam": 46, "ml_totient_jump": 2, "ml_prime_pair_sieve": 11, "ml_lehman_warp": 6, "ml_cipher_lap_root": 1, "ml_residue_fermat": 2, "budget_exhausted": 1}` |
| #10 | **14b** | 62 | 0.929 | 97.2% | 40.3% | **96.8%** | `+56.5%` | `96.9->18.0` | `121039 k/s` | Saved | UP! | `{"ml_bit_beam": 42, "ml_prime_pair_sieve": 12, "budget_exhausted": 2, "ml_totient_jump": 1, "ml_lehman_warp": 4, "ml_residue_fermat": 1}` |
| #9 | **13b** | 60 | 0.951 | 97.3% | 41.7% | **100.0%** | `+58.3%` | `91.0->7.9` | `185265 k/s` | Saved | UP! | `{"ml_bit_beam": 49, "ml_prime_pair_sieve": 6, "ml_cipher_lap_root": 2, "ml_lehman_warp": 2, "ml_totient_jump": 1}` |
| #8 | **12b** | 60 | 0.935 | 97.5% | 61.7% | **100.0%** | `+38.3%` | `74.7->5.1` | `214160 k/s` | Saved | UP! | `{"ml_bit_beam": 58, "ml_prime_pair_sieve": 1, "ml_lehman_warp": 1}` |
| #7 | **11b** | 32 | 0.985 | 97.7% | 75.0% | **100.0%** | `+25.0%` | `58.7->5.3` | `129778 k/s` | Saved | UP! | `{"ml_bit_beam": 27, "ml_prime_pair_sieve": 5}` |
| #6 | **10b** | 15 | 0.990 | 98.4% | 93.3% | **100.0%** | `+6.7%` | `56.5->4.9` | `116451 k/s` | Saved | UP! | `{"ml_bit_beam": 13, "ml_prime_pair_sieve": 2}` |
| #5 | **9b** | 10 | 0.853 | 98.3% | 100.0% | **100.0%** | `+0.0%` | `19.0->5.4` | `77640 k/s` | Saved | UP! | `{"ml_bit_beam": 8, "ml_cipher_lap_root": 1, "ml_prime_pair_sieve": 1}` |
| #4 | **8b** | 5 | -2.416 | 98.4% | 100.0% | **100.0%** | `+0.0%` | `10.0->5.4` | `50000 k/s` | Saved | UP! | `{"ml_bit_beam": 5}` |
| #3 | **7b** | 62 | 1.000 | 98.7% | 100.0% | **100.0%** | `+0.0%` | `8.1->4.7` | `216773 k/s` | Saved | UP! | `{"ml_bit_beam": 61, "ml_cipher_lap_root": 1}` |
| #2 | **6b** | 23 | 1.000 | 99.5% | 100.0% | **100.0%** | `+0.0%` | `5.7->2.2` | `164501 k/s` | Saved | UP! | `{"ml_bit_beam": 23}` |
| #1 | **6b** | 29 | 0.824 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `128.0->128.0` | `0 k/s` | Yes | - | `{}` |
