# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `2376` total (`2116` SOLVED | `260` FAILED) across `65b`–`81b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 260 | 2030.9 | 142.46 | **39.4%** | 26.6b | 25.9b | 38.08b | 0.518 |
| **SOLVED** | 2116 | 1014.3 | 23038996560.43 | **47.1%** | 22.3b | 22.4b | 40.25b | 0.516 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **177** | 886 | 120.64 | 37.0b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **60** | 475 | 205.88 | 36.3b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **17** | 318 | 96.03 | 33.5b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **6** | 437 | 283.48 | 32.5b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm5_mod210_stage2` | 316 | 80.0b | 1360.3p | 33.6% | 41.11b |
| `ecm_wave3` | 299 | 73.2b | 614.6p | 50.4% | 39.85b |
| `ecm_wave2` | 203 | 73.2b | 325.7p | 55.5% | 43.51b |
| `ecm6_mod420_stage2` | 177 | 81.0b | 1323.2p | 34.1% | 42.14b |
| `parallel5_lucas_pm1_pp1` | 121 | 80.0b | 852.5p | 55.7% | 42.4b |
| `ecm_wave1` | 103 | 72.9b | 122.2p | 70.3% | 49.81b |
| `ecm4_mod210_stage2` | 96 | 77.0b | 1727.0p | 34.8% | 38.12b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `lucas_mod630_stage2` | 66 | 81.0b | 837.1p | 54.5% | 44.01b |
| `ecm3_mod210_stage2` | 62 | 76.0b | 1522.1p | 35.0% | 37.88b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **81b** | `ml_cipher_lap_root` (4p) | `2262781278133715986721819` | `103741550477 * 21811716402247` | `k=7` (`40b`) | `0b / 33b` | **100.0%** |
| **81b** | `ecm_wave1` (62p) | `1415512313070467664778447` | `672577 * 2104610049214391311` | `k=105` (`39b`) | `0b / 0b` | **100.0%** |
| **81b** | `ecm_wave1` (78p) | `2081402152089116103068357` | `1982681 * 1049791747683624397` | `k=55` (`38b`) | `0b / 0b` | **100.0%** |
| **81b** | `ecm_wave1` (84p) | `1682364841244237208894163` | `6692663 * 251374503877490501` | `k=33` (`41b`) | `14b / 0b` | **100.0%** |
| **81b** | `ecm_wave1` (106p) | `2247875735032272465169711` | `1714091 * 1311409799731911821` | `k=35` (`39b`) | `0b / 18b` | **100.0%** |
| **81b** | `ecm_wave1` (117p) | `1239610115491622825167183` | `1863731 * 665122872073074293` | `k=21` (`39b`) | `15b / 0b` | **100.0%** |
| **81b** | `ecm_wave2` (165p) | `2173038675851734133371139` | `4502651 * 482613170741355289` | `k=70` (`39b`) | `17b / 0b` | **100.0%** |
| **81b** | `ecm_wave2` (165p) | `2188204914555463181842411` | `2041849 * 1071678128282484739` | `k=70` (`40b`) | `0b / 0b` | **100.0%** |
| **81b** | `ecm_wave2` (165p) | `1361212017204142891411783` | `10025161 * 135779566752508303` | `k=29` (`40b`) | `13b / 0b` | **100.0%** |
| **81b** | `ecm_wave3` (211p) | `2034515022284390435195171` | `4977853 * 408713359411053407` | `k=105` (`40b`) | `0b / 12b` | **100.0%** |
| **81b** | `ecm_wave3` (211p) | `1265498623065070289264101` | `15314983 * 82631408932355347` | `k=85` (`38b`) | `12b / 0b` | **100.0%** |
| **81b** | `ecm_wave3` (226p) | `2115055422340418803358627` | `1070712611 * 1975371729641857` | `k=51` (`40b`) | `24b / 0b` | **100.0%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **81b** | `1305069929737125583202351` | `243093487003 * 5368592741117` | `22.0845` | `q+1` (`313 / 133877`) | `k=77` (`39b`) | `19676337` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1726278538520546348268781` | `729828946027 * 2365319364103` | `3.2409` | `p+1` (`523 / 3833699`) | `k=14` (`38b`) | `18528339` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1888582022810329077380507` | `46241607119 * 40841617332853` | `883.2223` | `p+1` (`541 / 356143`) | `k=77` (`40b`) | `38139345143165` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1932130633725645779610761` | `521478955913 * 3705097994497` | `7.105` | `p-1` (`rigid / rigid`) | `k=77` (`35b`) | `203732569` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1232473081498805113027573` | `614352476077 * 2006133497449` | `3.2654` | `p+1` (`3677 / 7594537`) | `k=70` (`37b`) | `44979413` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1823372499125128330200191` | `843826901807 * 2160837128113` | `2.5608` | `p-1` (`rigid / rigid`) | `k=70` (`39b`) | `615561065` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2034364891961810654486437` | `136272102871 * 14928696696547` | `109.5506` | `p-1` (`rigid / rigid`) | `k=51` (`41b`) | `12212345521128` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2145410453328490251180509` | `276958454177 * 7746325923517` | `27.9693` | `p-1` (`11449 / 11449`) | `k=23` (`39b`) | `2336393` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1815121808037049825201241` | `740978581493 * 2449627902037` | `3.3059` | `p-1` (`rigid / rigid`) | `k=19` (`40b`) | `125657759` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2294700482406329247815489` | `204134014397 * 11241147092437` | `55.0675` | `p+1` (`617 / 113227`) | `k=14` (`34b`) | `4223387` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2316036403797129023384419` | `330295605929 * 7012010944811` | `21.2295` | `p+1` (`289 / 1410977`) | `k=17` (`40b`) | `205982240` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2122513851997838824694927` | `1036840468309 * 2047097810003` | `1.9744` | `p+1` (`293 / 109253`) | `k=39` (`39b`) | `85744712` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2341266251908544377987981` | `804021489113 * 2911944871637` | `3.6217` | `p-1` (`rigid / rigid`) | `k=6` (`36b`) | `131369462` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1938750174234979109544971` | `249159057313 * 7781174785067` | `31.2297` | `p-1` (`37 / 375113`) | `k=5` (`39b`) | `105671247` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2388299858500120927505813` | `701452343143 * 3404792758691` | `4.8539` | `p+1` (`167 / 3947663`) | `k=21` (`37b`) | `759576198` | `RIGID_SIEVE_OR_ECM_TARGET` |
