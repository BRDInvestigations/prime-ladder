# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1872` total (`1684` SOLVED | `188` FAILED) across `65b`–`81b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 188 | 2041.4 | 148.04 | **39.7%** | 25.9b | 25.5b | 37.24b | 0.5196 |
| **SOLVED** | 1684 | 1011.4 | 19597711021.71 | **47.8%** | 21.8b | 21.9b | 39.3b | 0.5165 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **118** | 647 | 118.28 | 36.3b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **48** | 393 | 219.96 | 35.9b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **16** | 271 | 100.94 | 33.3b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **6** | 373 | 283.48 | 32.5b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 270 | 72.3b | 643.7p | 49.6% | 38.81b |
| `ecm5_mod210_stage2` | 246 | 79.7b | 1362.1p | 33.5% | 40.81b |
| `ecm_wave2` | 187 | 72.6b | 325.6p | 55.9% | 42.71b |
| `ecm4_mod210_stage2` | 96 | 77.0b | 1727.0p | 34.8% | 38.12b |
| `parallel5_lucas_pm1_pp1` | 94 | 79.6b | 863.3p | 55.4% | 42.18b |
| `ecm_wave1` | 92 | 72.0b | 126.6p | 70.9% | 48.96b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm3_mod210_stage2` | 62 | 76.0b | 1522.1p | 35.0% | 37.88b |
| `parallel4_lucas_pm1_pp1` | 31 | 77.0b | 1361.0p | 53.3% | 37.94b |
| `ml_cipher_lap_root` | 23 | 75.1b | 10.5p | 47.2% | 39.9b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **81b** | `ecm_wave3` (226p) | `2115055422340418803358627` | `1070712611 * 1975371729641857` | `k=51` (`40b`) | `24b / 0b` | **100.0%** |
| **81b** | `ecm_wave3` (270p) | `1671034145079158581963547` | `4066972807 * 410879104527821` | `k=19` (`41b`) | `26b / 0b` | **100.0%** |
| **81b** | `lucas5_b1` (362p) | `1771414320463076312921923` | `7182767 * 246620044958033069` | `k=91` (`41b`) | `22b / 0b` | **100.0%** |
| **81b** | `lucas5_b1` (362p) | `2333709381691258841753641` | `132281128981 * 17642043121861` | `k=65` (`41b`) | `0b / 19b` | **100.0%** |
| **81b** | `lucas5_b1` (362p) | `1587729884914389131265223` | `1889371651 * 840348104129773` | `k=105` (`38b`) | `0b / 17b` | **100.0%** |
| **81b** | `lucas5_b1` (454p) | `1453333165375790861116277` | `805180897 * 1804977205483541` | `k=33` (`41b`) | `0b / 14b` | **100.0%** |
| **81b** | `lucas5_b1` (546p) | `1672547000661579916977637` | `102312048133 * 16347507758689` | `k=23` (`40b`) | `0b / 28b` | **100.0%** |
| **81b** | `lucas5_b1` (638p) | `1599136683322342256756999` | `245247568751 * 6520499638249` | `k=11` (`38b`) | `0b / 33b` | **100.0%** |
| **81b** | `parallel5_lucas_pm1_pp1` (776p) | `2258084764413706087914643` | `76756987 * 29418621713404489` | `k=21` (`41b`) | `0b / 18b` | **100.0%** |
| **81b** | `parallel5_lucas_pm1_pp1` (776p) | `1514562847346991878741029` | `763012449281 * 1984977897509` | `k=77` (`37b`) | `11b / 37b` | **72.5%** |
| **81b** | `parallel5_lucas_pm1_pp1` (776p) | `1575167599813146030573361` | `84654553901 * 18607003725461` | `k=30` (`40b`) | `11b / 28b` | **70.3%** |
| **81b** | `parallel5_lucas_pm1_pp1` (776p) | `1906795865615656177786249` | `920948824013 * 2070468864173` | `k=13` (`37b`) | `12b / 33b` | **70.0%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **81b** | `1693783232883175021985027` | `158715233917 * 10671837800831` | `67.2389` | `p-1` (`rigid / rigid`) | `k=77` (`40b`) | `33739934` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1989077633365468383510299` | `363665953601 * 5469518423899` | `15.04` | `p-1` (`1307 / 7561`) | `k=23` (`36b`) | `9661553` | `DEEP_STAGE2_11K_TO_65K` |
| **81b** | `1281852605370530633682041` | `437069163341 * 2932836980701` | `6.7102` | `q-1` (`2837 / 313267`) | `k=33` (`38b`) | `93033057` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2133401057710878225249029` | `941313053267 * 2266409724487` | `2.4077` | `q+1` (`1049 / 2967779`) | `k=91` (`39b`) | `29103771` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1735571888380301267067869` | `318939525683 * 5441695834543` | `17.0618` | `p-1` (`rigid / rigid`) | `k=29` (`39b`) | `17905209` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2275736689733855684379343` | `420070748407 * 5417508118249` | `12.8967` | `q+1` (`1223 / 91807`) | `k=51` (`40b`) | `86619846` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2373362296919766152130883` | `218378843471 * 10868096282573` | `49.7672` | `p-1` (`rigid / rigid`) | `k=29` (`38b`) | `59331335` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1534992294823542996813103` | `41153757767 * 37298958299609` | `906.3318` | `p-1` (`1627 / 5449`) | `k=42` (`40b`) | `34862215937824` | `DEEP_STAGE2_11K_TO_65K` |
| **81b** | `1699260889371038811678127` | `39680124889 * 42823980371143` | `1079.23` | `p+1` (`67 / 8460581`) | `k=10` (`37b`) | `40256546467555` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2014065824213040046983431` | `1068733059157 * 1884535906283` | `1.7633` | `p-1` (`rigid / rigid`) | `k=29` (`40b`) | `108207750` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1651716115055538491729387` | `464998916153 * 3552085946179` | `7.6389` | `p-1` (`157 / 3594389`) | `k=6` (`39b`) | `35103954` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1393787659051313900907847` | `44382101503 * 31404273611449` | `707.5887` | `p+1` (`8192 / 8867`) | `k=6` (`35b`) | `29087480023554` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `2240320281791420205935351` | `509999645707 * 4392787917893` | `8.6133` | `p-1` (`1621 / 83101`) | `k=70` (`40b`) | `126009898` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1518650060739642367426891` | `185561187517 * 8184093242023` | `44.1046` | `q-1` (`1109 / 2515237`) | `k=85` (`39b`) | `11511516` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **81b** | `1499051990833531818337127` | `44295965423 * 33841727491849` | `763.9912` | `p-1` (`rigid / rigid`) | `k=19` (`38b`) | `31437307883072` | `RIGID_SIEVE_OR_ECM_TARGET` |
