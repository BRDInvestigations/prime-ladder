# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `3096` total (`2826` SOLVED | `270` FAILED) across `65b`–`90b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 270 | 2030.9 | 6107327.59 | **39.0%** | 26.7b | 26.2b | 38.35b | 0.5178 |
| **SOLVED** | 2826 | 1024.6 | 172277363343.71 | **45.6%** | 23.5b | 23.6b | 41.52b | 0.5147 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **185** | 1327 | 118.5 | 37.1b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **62** | 630 | 26596019.26 | 36.5b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **17** | 371 | 96.03 | 33.5b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **6** | 498 | 283.48 | 32.5b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `qs_entangle_gf2` | 362 | 85.9b | 1409.0p | 32.7% | 43.09b |
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 328 | 74.2b | 580.4p | 50.3% | 40.9b |
| `ecm5_mod210_stage2` | 316 | 80.0b | 1360.3p | 33.6% | 41.11b |
| `ecm6_mod420_stage2` | 305 | 82.7b | 1189.2p | 33.7% | 43.36b |
| `ecm_wave2` | 228 | 74.5b | 307.5p | 56.5% | 45.09b |
| `lucas_mod630_stage2` | 181 | 83.5b | 801.3p | 55.6% | 45.05b |
| `parallel5_lucas_pm1_pp1` | 121 | 80.0b | 852.5p | 55.7% | 42.4b |
| `ecm_wave1` | 111 | 73.9b | 119.8p | 70.2% | 50.67b |
| `ecm4_mod210_stage2` | 96 | 77.0b | 1727.0p | 34.8% | 38.12b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **90b** | `ecm_wave1` (60p) | `1146710857161021637599314899` | `2252213 * 509148494019447378023` | `k=5` (`39b`) | `0b / 0b` | **100.0%** |
| **90b** | `ecm_wave2` (151p) | `1035050972774722037001532579` | `9635303 * 107422773603977169893` | `k=85` (`46b`) | `23b / 0b` | **100.0%** |
| **90b** | `ecm_wave2` (163p) | `829970355458049977119816781` | `12728479 * 65205776389940225939` | `k=33` (`43b`) | `15b / 0b` | **100.0%** |
| **90b** | `ecm_wave2` (175p) | `1141752988082236040951744657` | `5347847 * 213497691329283736231` | `k=29` (`45b`) | `19b / 0b` | **100.0%** |
| **90b** | `lucas_mod630_stage2` (751p) | `655928262848719941056157491` | `2080874258657 * 315217635145363` | `k=91` (`45b`) | `13b / 34b` | **68.3%** |
| **90b** | `lucas_mod630_stage2` (768p) | `1198927385642689236885036481` | `1714583777281 * 699252729163201` | `k=35` (`46b`) | `14b / 25b` | **65.9%** |
| **90b** | `ecm6_mod420_stage2` (994p) | `1111790536823535969906721687` | `108791306831 * 10219479563294777` | `k=105` (`47b`) | `29b / 13b` | **64.9%** |
| **90b** | `lucas_mod630_stage2` (853p) | `1098392112416631062667746339` | `33083411152339 * 33200691046001` | `k=55` (`45b`) | `16b / 33b` | **64.4%** |
| **90b** | `ml_cipher_lap_root` (4p) | `654880600734558187649195821` | `13218256103383 * 49543645970587` | `k=35` (`42b`) | `17b / 27b` | **61.4%** |
| **90b** | `qs_entangle_gf2` (1402p) | `666630410516530412414584519` | `14153365238561 * 47100488066279` | `k=55` (`43b`) | `31b / 19b` | **56.8%** |
| **90b** | `qs_entangle_gf2` (1336p) | `1030886626270174295619071309` | `8273519656333 * 124600734523073` | `k=51` (`44b`) | `19b / 42b` | **55.8%** |
| **90b** | `qs_entangle_gf2` (1688p) | `1069726854428951481155711993` | `5247429294241 * 203857316496473` | `k=17` (`44b`) | `19b / 38b` | **55.8%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **90b** | `776111677447573651611735409` | `2894520152981 * 268131378062189` | `92.6341` | `p-1` (`rigid / rigid`) | `k=42` (`44b`) | `1043577672` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **90b** | `1085526183151984887837913603` | `13422003974881 * 80876610168163` | `6.0257` | `p-1` (`rigid / rigid`) | `k=2` (`42b`) | `367823776` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **89b** | `466740557656953311769808487` | `3521682414181 * 132533403857627` | `37.6335` | `p-1` (`rigid / rigid`) | `k=55` (`44b`) | `3126386557` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **89b** | `420639637651783619587938011` | `505071239 * 832832292103220749` | `1648940244.0578` | `p-1` (`53 / 18397`) | `k=17` (`42b`) | `832791273605980777` | `DEEP_STAGE2_11K_TO_65K` |
| **87b** | `142879585273929205542926759` | `6294351166903 * 22699652670353` | `3.6064` | `p-1` (`1609 / 192499`) | `k=13` (`43b`) | `88133934` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **87b** | `146983100807667942028220747` | `3225399778547 * 45570506262601` | `14.1286` | `p-1` (`rigid / rigid`) | `k=35` (`39b`) | `948738421` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **86b** | `74721205561509431834639089` | `353782282613 * 211206748426253` | `596.9964` | `p+1` (`1567 / 36497`) | `k=5` (`38b`) | `194272245014616` | `DEEP_STAGE2_11K_TO_65K` |
| **84b** | `19107863156083797224946241` | `232041538969 * 82346735162089` | `354.8793` | `p-1` (`rigid / rigid`) | `k=42` (`40b`) | `73836268329639` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **82b** | `4132797196885251666475799` | `277057160389 * 14916767323691` | `53.84` | `q-1` (`853 / 211789`) | `k=14` (`36b`) | `32870580` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1736940898430734001405069` | `516306708817 * 3364164882557` | `6.5158` | `q+1` (`89 / 121379`) | `k=105` (`42b`) | `9935743` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1305069929737125583202351` | `243093487003 * 5368592741117` | `22.0845` | `q+1` (`313 / 133877`) | `k=77` (`39b`) | `19676337` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1726278538520546348268781` | `729828946027 * 2365319364103` | `3.2409` | `p+1` (`523 / 3833699`) | `k=14` (`38b`) | `18528339` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1888582022810329077380507` | `46241607119 * 40841617332853` | `883.2223` | `p+1` (`541 / 356143`) | `k=77` (`40b`) | `38139345143165` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1932130633725645779610761` | `521478955913 * 3705097994497` | `7.105` | `p-1` (`rigid / rigid`) | `k=77` (`35b`) | `203732569` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1232473081498805113027573` | `614352476077 * 2006133497449` | `3.2654` | `p+1` (`3677 / 7594537`) | `k=70` (`37b`) | `44979413` | `RIGID_SIEVE_OR_ECM_TARGET` |
