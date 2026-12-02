# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `864` total (`806` SOLVED | `58` FAILED) across `65b`–`76b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `864` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 58 | 2042.9 | 89.21 | **43.9%** | 23.6b | 23.1b | 34.44b | 0.5197 |
| **SOLVED** | 806 | 922.2 | 3474839603.56 | **50.7%** | 20.2b | 20.0b | 37.17b | 0.5172 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **26** | 240 | 75.38 | 34.0b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **16** | 188 | 62.37 | 34.6b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **11** | 148 | 69.91 | 32.4b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **5** | 230 | 289.48 | 31.0b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 290 | 72.1b | 1443.4p | 40.1% | 35.95b |
| `ecm_wave3` | 185 | 70.0b | 679.0p | 48.8% | 36.47b |
| `ecm_wave2` | 125 | 70.2b | 317.4p | 55.9% | 39.97b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm_wave1` | 61 | 69.2b | 144.6p | 74.9% | 46.24b |
| `parallel3_lucas_pm1_pp1` | 55 | 71.0b | 1133.5p | 65.0% | 35.49b |
| `ml_cipher_lap_root` | 9 | 70.6b | 16.2p | 61.5% | 39.56b |
| `lucas_p_plus_1` | 9 | 69.8b | 867.1p | 93.9% | 35.72b |
| `adaptive_mod8_squfof` | 1 | 65.0b | 1855.0p | 41.4% | 34.9b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (441p) | `68688540202148422871353` | `6021109 * 11407954946862517` | `k=42` (`36b`) | `0b / 20b` | **100.0%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1111p) | `66048303218361638594209` | `244456240681 * 270184565689` | `k=7` (`33b`) | `0b / 37b` | **100.0%** |
| **76b** | `ecm_wave3` (569p) | `39682506393652807876523` | `44901729071 * 883763436613` | `k=1` (`35b`) | `11b / 29b` | **69.4%** |
| **76b** | `ecm_paired_mod120` (1682p) | `51911056463266418135801` | `92224100971 * 562879506731` | `k=65` (`39b`) | `12b / 31b` | **67.6%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1130p) | `64143303529933739266361` | `137447872381 * 466673673581` | `k=51` (`36b`) | `13b / 37b` | **65.8%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1199p) | `71685206320191429321149` | `125270359507 * 572243957807` | `k=91` (`39b`) | `14b / 15b` | **62.2%** |
| **76b** | `ecm_paired_mod120` (1231p) | `54450728141205279645917` | `125390927887 * 434247748691` | `k=13` (`36b`) | `14b / 33b` | **62.2%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1150p) | `58692645651561852938299` | `11962082161 * 4906557642859` | `k=77` (`35b`) | `13b / 33b` | **61.8%** |
| **76b** | `ecm_paired_mod120` (1447p) | `64320188818080845392013` | `87379164991 * 736104411443` | `k=91` (`39b`) | `15b / 22b` | **59.5%** |
| **76b** | `ecm_paired_mod120` (1602p) | `41980666699759398928367` | `127468458511 * 329341604897` | `k=17` (`36b`) | `32b / 15b` | **59.5%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **76b** | `45974825080901960533487` | `67472359853 * 681387536779` | `10.0988` | `p+1` (`229 / 301267`) | `k=19` (`35b`) | `16373416` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `39461141530168415113577` | `130105821271 * 303300353087` | `2.3312` | `p-1` (`79 / 1892999`) | `k=17` (`33b`) | `193635` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `72729664297198241238589` | `267235142591 * 272156062979` | `1.0184` | `p-1` (`433 / 2879`) | `k=2` (`36b`) | `22447494` | `B1_GAP_317_TO_997` |
| **76b** | `73707145173118823521273` | `11317411387 * 6512721209179` | `575.4603` | `p+1` (`641 / 947`) | `k=14` (`33b`) | `5981057423201` | `B1_GAP_317_TO_997` |
| **76b** | `75540521558818189109081` | `67705713767 * 1115718561343` | `16.4789` | `p+1` (`1571 / 23321`) | `k=14` (`38b`) | `910341` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `38753465934423084175379` | `123564819779 * 313628636401` | `2.5382` | `q-1` (`59 / 4429783`) | `k=70` (`37b`) | `35735033` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `71481530550840739116769` | `211502111633 * 337970765393` | `1.598` | `p-1` (`rigid / rigid`) | `k=14` (`37b`) | `691756` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `60095151230222243804717` | `207458727251 * 289672803967` | `1.3963` | `q+1` (`1499 / 88807`) | `k=33` (`35b`) | `2551212` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `66268128941018494591711` | `31383928703 * 2111530699937` | `67.2806` | `q-1` (`2027 / 10891`) | `k=70` (`38b`) | `9203496` | `DEEP_STAGE2_11K_TO_65K` |
| **76b** | `52037682220553197373551` | `14551282019 * 3576157905029` | `245.7624` | `p-1` (`rigid / rigid`) | `k=65` (`35b`) | `3134473799466` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `61680686530725144078887` | `13771205401 * 4478960609087` | `325.241` | `q-1` (`3319 / 9243089`) | `k=55` (`38b`) | `3996019879739` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `60383127023148296608201` | `59389460279 * 1016731365119` | `17.1197` | `q+1` (`256 / 65717`) | `k=14` (`34b`) | `12475606` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `39436770639870839386159` | `149610864983 * 263595632873` | `1.7619` | `p+1` (`3761 / 236783`) | `k=7` (`35b`) | `12014834` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `58980348807580132133137` | `9101736407 * 6480120514391` | `711.9653` | `p+1` (`193 / 1964969`) | `k=17` (`30b`) | `6003504848155` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **76b** | `69776668878383693355509` | `229560487141 * 303957661649` | `1.3241` | `p-1` (`1849 / 4801`) | `k=3` (`30b`) | `11082316` | `DEEP_STAGE2_11K_TO_65K` |
