# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1152` total (`1050` SOLVED | `102` FAILED) across `65b`–`76b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 102 | 2042.6 | 92.86 | **43.6%** | 24.2b | 23.8b | 35.24b | 0.5188 |
| **SOLVED** | 1050 | 959.7 | 4329736063.0 | **49.4%** | 20.7b | 20.8b | 37.76b | 0.5172 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **51** | 343 | 82.89 | 34.7b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **30** | 233 | 72.74 | 35.1b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **16** | 196 | 100.94 | 33.3b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **5** | 278 | 289.48 | 31.0b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 222 | 71.0b | 670.6p | 48.4% | 37.18b |
| `ecm_wave2` | 149 | 71.1b | 324.0p | 57.0% | 41.24b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_wave1` | 76 | 70.5b | 139.0p | 71.6% | 47.37b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm3_mod210_stage2` | 62 | 76.0b | 1522.1p | 35.0% | 37.88b |
| `ml_cipher_lap_root` | 12 | 71.9b | 16.4p | 52.3% | 38.69b |
| `lucas_p_plus_1` | 10 | 70.4b | 853.3p | 94.5% | 35.67b |
| `lucas_p_plus_1_b997` | 3 | 76.0b | 950.7p | 76.5% | 40.15b |
| `adaptive_mod8_squfof` | 1 | 65.0b | 1855.0p | 41.4% | 34.9b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **76b** | `ecm_wave1` (20p) | `70676495937531788010617` | `1664227 * 42468062312131571` | `k=105` (`38b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave1` (75p) | `47986103540511655429747` | `402601 * 119190224417007547` | `k=17` (`35b`) | `0b / 13b` | **100.0%** |
| **76b** | `ecm_wave1` (75p) | `44370078246954696347011` | `33451651 * 1326394271151361` | `k=1` (`33b`) | `0b / 20b` | **100.0%** |
| **76b** | `ecm_wave1` (75p) | `39653562998561493737141` | `4001863 * 9908775737340707` | `k=33` (`37b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave1` (127p) | `46640480058035986075249` | `2500591 * 18651782741774239` | `k=30` (`37b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (149p) | `64001365823741476839701` | `1801967 * 35517501610041403` | `k=42` (`35b`) | `16b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (161p) | `48913434724785557974807` | `290657 * 168285761997080951` | `k=5` (`33b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (185p) | `72624329641025389478077` | `5611043 * 12943106948391839` | `k=2` (`37b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave2` (215p) | `65152614526596970211623` | `569797 * 114343554856548859` | `k=17` (`36b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **76b** | `63449160266703886828169` | `101073224699 * 627754387531` | `6.2109` | `q+1` (`257 / 8600789`) | `k=19` (`38b`) | `24817513` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `73547211073549509260689` | `199864104439 * 367986093751` | `1.8412` | `p+1` (`797 / 6263`) | `k=10` (`34b`) | `10050651` | `B1_GAP_317_TO_997` |
| **76b** | `41662953472837150312181` | `51602354801 * 807384733381` | `15.6463` | `p+1` (`2083 / 2377`) | `k=11` (`37b`) | `35450098` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `69735908604322520365391` | `92056027603 * 757537669397` | `8.2291` | `p-1` (`73 / 73771`) | `k=11` (`33b`) | `90592081` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `71340651976374560733257` | `238197599569 * 299501976953` | `1.2574` | `p+1` (`137 / 856487`) | `k=2` (`32b`) | `10313798` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `51091044566825514069199` | `155848089283 * 327825928453` | `2.1035` | `p-1` (`rigid / rigid`) | `k=70` (`36b`) | `199014393` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `75295840977216158121059` | `197167639001 * 381887420059` | `1.9369` | `p-1` (`125 / 2777009`) | `k=29` (`39b`) | `99816156` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `56118958951627155550843` | `22878461407 * 2452916651749` | `107.2151` | `q-1` (`599 / 14837027`) | `k=1` (`33b`) | `2002006303869` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `42107533561832924926087` | `25842655409 * 1629381071543` | `63.0501` | `p+1` (`199 / 30271`) | `k=35` (`36b`) | `256928` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `45017525973030722149723` | `155022582521 * 290393342963` | `1.8732` | `q+1` (`269 / 22229`) | `k=6` (`37b`) | `37653592` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `57027956447142354360233` | `16488379547 * 3458675625739` | `209.7644` | `p+1` (`29 / 5264489`) | `k=42` (`37b`) | `2997553467517` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `55513682080700260003529` | `63868136153 * 869192142193` | `13.6092` | `p+1` (`223 / 1290109`) | `k=7` (`35b`) | `28077213` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `73083413825954641325641` | `47963516893 * 1523729254237` | `31.7685` | `p-1` (`rigid / rigid`) | `k=70` (`36b`) | `20153815` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `42200286248059963913983` | `53146252427 * 794040676829` | `14.9407` | `q-1` (`2797 / 206917`) | `k=10` (`36b`) | `3124025` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `73520513056778356076017` | `260670475027 * 282043883371` | `1.082` | `p+1` (`1187 / 213623`) | `k=5` (`36b`) | `421031658` | `RIGID_SIEVE_OR_ECM_TARGET` |
