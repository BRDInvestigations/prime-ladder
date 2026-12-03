# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1368` total (`1249` SOLVED | `119` FAILED) across `65b`–`78b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 119 | 2042.3 | 98.51 | **42.3%** | 24.7b | 24.2b | 35.74b | 0.5169 |
| **SOLVED** | 1249 | 999.8 | 5807444704.19 | **48.9%** | 21.2b | 21.1b | 38.14b | 0.5163 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **64** | 431 | 91.7 | 35.2b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **33** | 286 | 76.92 | 35.1b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **16** | 224 | 100.94 | 33.3b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **6** | 308 | 283.48 | 32.5b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 242 | 71.5b | 649.9p | 49.9% | 37.78b |
| `ecm_wave2` | 165 | 71.7b | 315.2p | 56.4% | 41.83b |
| `ecm4_mod210_stage2` | 96 | 77.0b | 1727.0p | 34.8% | 38.12b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_wave1` | 81 | 70.9b | 135.6p | 72.4% | 47.86b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm3_mod210_stage2` | 62 | 76.0b | 1522.1p | 35.0% | 37.88b |
| `parallel4_lucas_pm1_pp1` | 31 | 77.0b | 1361.0p | 53.3% | 37.94b |
| `ecm_wave3_b461` | 19 | 77.1b | 679.0p | 47.3% | 40.0b |
| `ml_cipher_lap_root` | 17 | 73.5b | 12.8p | 49.5% | 39.59b |
| `lucas_p_plus_1` | 11 | 71.1b | 851.9p | 95.0% | 35.81b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **78b** | `ecm_wave1` (72p) | `223253516185412183006573` | `23565613 * 9473698655129921` | `k=30` (`39b`) | `0b / 24b` | **100.0%** |
| **78b** | `ecm_wave1` (127p) | `186106759435028685386141` | `963019 * 193253465855843639` | `k=1` (`37b`) | `13b / 0b` | **100.0%** |
| **78b** | `ecm_wave3` (405p) | `282041774094754539219313` | `936329 * 301220803899862697` | `k=17` (`36b`) | `17b / 0b` | **100.0%** |
| **78b** | `lucas_p_plus_1` (838p) | `169851477138804260452979` | `179682143999 * 945288571021` | `k=11` (`38b`) | `28b / 0b` | **100.0%** |
| **78b** | `lucas4_b1223` (1206p) | `198399023441136440245013` | `78699659999 * 2520964174987` | `k=35` (`33b`) | `36b / 0b` | **100.0%** |
| **78b** | `parallel4_lucas_pm1_pp1` (1318p) | `174902958231248909252879` | `65548536731 * 2668296913309` | `k=85` (`37b`) | `28b / 0b` | **100.0%** |
| **78b** | `ecm4_mod210_stage2` (1842p) | `162801874618867891385527` | `21963601397 * 7412348807291` | `k=14` (`35b`) | `11b / 32b` | **68.6%** |
| **78b** | `parallel4_lucas_pm1_pp1` (1327p) | `228557121004342285684471` | `101184899377 * 2258806624423` | `k=17` (`35b`) | `13b / 27b` | **64.9%** |
| **78b** | `ecm_wave3` (405p) | `217756781797959459551047` | `184907987851 * 1177649404597` | `k=42` (`37b`) | `31b / 14b` | **63.2%** |
| **78b** | `parallel4_lucas_pm1_pp1` (1309p) | `233680262353518795803239` | `240392969 * 972076110734831` | `k=11` (`37b`) | `11b / 22b` | **60.7%** |
| **78b** | `ecm4_mod210_stage2` (1942p) | `206319518075807421030329` | `438433842001 * 470583012329` | `k=85` (`40b`) | `16b / 34b` | **59.0%** |
| **78b** | `parallel4_lucas_pm1_pp1` (1417p) | `261468107454243244116829` | `22066084571 * 11849320463399` | `k=10` (`35b`) | `32b / 15b` | **57.1%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **78b** | `152712740412920360422237` | `190853589739 * 800156500183` | `4.1925` | `p-1` (`rigid / rigid`) | `k=33` (`32b`) | `3185333` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `236396140337616569573239` | `169753161131 * 1392587559269` | `8.2036` | `q+1` (`331 / 104579`) | `k=6` (`36b`) | `217151185` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `210431659775124554841869` | `183413496641 * 1147307388109` | `6.2553` | `p-1` (`269 / 193703`) | `k=21` (`38b`) | `825583` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `230567061855978504057839` | `30159081859 * 7645029213221` | `253.4901` | `p+1` (`293 / 1723`) | `k=105` (`40b`) | `6714840312616` | `IN_RANGE_JACOBI_OR_POWER` |
| **78b** | `292575738374241841464577` | `35237113811 * 8303056258907` | `235.6338` | `p+1` (`563 / 32803`) | `k=7` (`35b`) | `7256487958840` | `DEEP_STAGE2_11K_TO_65K` |
| **78b** | `210954271989385188700957` | `398914887869 * 528820253153` | `1.3256` | `q+1` (`2687 / 3644573`) | `k=7` (`35b`) | `13295845` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `298164807931562110224703` | `42639542677 * 6992683063939` | `163.9953` | `q-1` (`193 / 14075959`) | `k=85` (`38b`) | `5943233218459` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `287813942340827410799839` | `339415191667 * 847970124517` | `2.4983` | `p-1` (`rigid / rigid`) | `k=15` (`39b`) | `190073` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `204919655386536162723373` | `77017780349 * 2660679838577` | `34.5463` | `q+1` (`1999 / 161569`) | `k=77` (`37b`) | `113976903` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `216734082548344666235473` | `25893071657 * 8370350394089` | `323.266` | `p+1` (`127 / 3775601`) | `k=33` (`39b`) | `7465149308213` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **77b** | `138482237539930980217267` | `105795575309 * 1308960579263` | `12.3725` | `q-1` (`421 / 790333`) | `k=85` (`37b`) | `69097100` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **77b** | `82412310227418332715539` | `27609718519 * 2984902224581` | `108.1106` | `p-1` (`233 / 43597`) | `k=1` (`32b`) | `2438361056217` | `DEEP_STAGE2_11K_TO_65K` |
| **77b** | `84883165406562781928987` | `52193560831 * 1626314895077` | `31.1593` | `p-1` (`rigid / rigid`) | `k=105` (`38b`) | `10654202` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **77b** | `79161260181315189819391` | `24220198423 * 3268398499417` | `134.9452` | `p-1` (`457 / 140207`) | `k=51` (`38b`) | `2729906479451` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **77b** | `88783039226721609977759` | `9852500051 * 9011219362309` | `914.6125` | `p-1` (`rigid / rigid`) | `k=70` (`35b`) | `8425142204677` | `RIGID_SIEVE_OR_ECM_TARGET` |
