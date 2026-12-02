# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1080` total (`988` SOLVED | `92` FAILED) across `65b`–`76b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 92 | 2042.5 | 100.68 | **44.0%** | 24.1b | 23.7b | 35.2b | 0.5204 |
| **SOLVED** | 988 | 957.5 | 3440389686.82 | **49.6%** | 20.7b | 20.6b | 37.57b | 0.5172 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **45** | 315 | 91.12 | 34.7b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **27** | 223 | 77.84 | 35.0b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **15** | 182 | 107.55 | 33.2b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **5** | 268 | 289.48 | 31.0b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 210 | 70.7b | 678.1p | 48.3% | 36.92b |
| `ecm_wave2` | 143 | 70.9b | 328.8p | 56.9% | 40.94b |
| `parallel3_lucas_pm1_pp1` | 79 | 72.5b | 1131.1p | 63.6% | 35.64b |
| `ecm_wave1` | 71 | 70.1b | 143.5p | 74.0% | 46.91b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm3_mod210_stage2` | 34 | 76.0b | 1564.2p | 31.7% | 37.89b |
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
| **76b** | `ecm_wave2` (185p) | `72624329641025389478077` | `5611043 * 12943106948391839` | `k=2` (`37b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave2` (215p) | `65152614526596970211623` | `569797 * 114343554856548859` | `k=17` (`36b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (441p) | `68688540202148422871353` | `6021109 * 11407954946862517` | `k=42` (`36b`) | `0b / 20b` | **100.0%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **76b** | `57027956447142354360233` | `16488379547 * 3458675625739` | `209.7644` | `p+1` (`29 / 5264489`) | `k=42` (`37b`) | `2997553467517` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `55513682080700260003529` | `63868136153 * 869192142193` | `13.6092` | `p+1` (`223 / 1290109`) | `k=7` (`35b`) | `28077213` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `73083413825954641325641` | `47963516893 * 1523729254237` | `31.7685` | `p-1` (`rigid / rigid`) | `k=70` (`36b`) | `20153815` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `42200286248059963913983` | `53146252427 * 794040676829` | `14.9407` | `q-1` (`2797 / 206917`) | `k=10` (`36b`) | `3124025` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `73520513056778356076017` | `260670475027 * 282043883371` | `1.082` | `p+1` (`1187 / 213623`) | `k=5` (`36b`) | `421031658` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `38368144933293050181703` | `55056805129 * 696882880207` | `12.6575` | `q-1` (`1483 / 10531`) | `k=55` (`35b`) | `54305725` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `72344658616717446408737` | `263483272529 * 274570214353` | `1.0421` | `p+1` (`1021 / 2867377`) | `k=29` (`37b`) | `114238949` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `64719518426497303086041` | `106938541051 * 605202930491` | `5.6594` | `q+1` (`421 / 2030419`) | `k=35` (`38b`) | `757607` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `45974825080901960533487` | `67472359853 * 681387536779` | `10.0988` | `p+1` (`229 / 301267`) | `k=19` (`35b`) | `16373416` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `39461141530168415113577` | `130105821271 * 303300353087` | `2.3312` | `p-1` (`79 / 1892999`) | `k=17` (`33b`) | `193635` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `72729664297198241238589` | `267235142591 * 272156062979` | `1.0184` | `p-1` (`433 / 2879`) | `k=2` (`36b`) | `22447494` | `B1_GAP_317_TO_997` |
| **76b** | `73707145173118823521273` | `11317411387 * 6512721209179` | `575.4603` | `p+1` (`641 / 947`) | `k=14` (`33b`) | `5981057423201` | `B1_GAP_317_TO_997` |
| **76b** | `75540521558818189109081` | `67705713767 * 1115718561343` | `16.4789` | `p+1` (`1571 / 23321`) | `k=14` (`38b`) | `910341` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `38753465934423084175379` | `123564819779 * 313628636401` | `2.5382` | `q-1` (`59 / 4429783`) | `k=70` (`37b`) | `35735033` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `71481530550840739116769` | `211502111633 * 337970765393` | `1.598` | `p-1` (`rigid / rigid`) | `k=14` (`37b`) | `691756` | `RIGID_SIEVE_OR_ECM_TARGET` |
