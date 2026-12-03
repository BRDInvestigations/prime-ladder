# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1512` total (`1378` SOLVED | `134` FAILED) across `65b`–`79b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 134 | 2041.1 | 100.61 | **41.5%** | 24.9b | 24.7b | 36.17b | 0.5187 |
| **SOLVED** | 1378 | 994.8 | 11683309122.62 | **48.7%** | 21.3b | 21.3b | 38.53b | 0.516 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **76** | 488 | 85.98 | 35.3b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **36** | 325 | 100.88 | 35.3b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **16** | 236 | 100.94 | 33.3b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **6** | 329 | 283.48 | 32.5b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 248 | 71.6b | 638.9p | 49.5% | 37.98b |
| `ecm_wave2` | 178 | 72.2b | 306.3p | 56.9% | 42.51b |
| `ecm4_mod210_stage2` | 96 | 77.0b | 1727.0p | 34.8% | 38.12b |
| `parallel3_lucas_pm1_pp1` | 90 | 73.0b | 1130.1p | 62.9% | 35.72b |
| `ecm_wave1` | 85 | 71.3b | 130.9p | 72.1% | 48.3b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `ecm5_mod210_stage2` | 70 | 78.5b | 1318.6p | 34.6% | 39.69b |
| `ecm3_mod210_stage2` | 62 | 76.0b | 1522.1p | 35.0% | 37.88b |
| `parallel4_lucas_pm1_pp1` | 31 | 77.0b | 1361.0p | 53.3% | 37.94b |
| `parallel5_lucas_pm1_pp1` | 27 | 78.4b | 854.4p | 57.4% | 41.05b |
| `ml_cipher_lap_root` | 19 | 74.1b | 11.8p | 49.3% | 39.59b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **79b** | `ecm_wave1` (28p) | `554945425821170908044341` | `263009 * 2109986448452984149` | `k=21` (`33b`) | `14b / 0b` | **100.0%** |
| **79b** | `ecm_wave1` (39p) | `522908928686635749387379` | `1615331 * 323716271579407409` | `k=21` (`39b`) | `0b / 0b` | **100.0%** |
| **79b** | `ecm_wave2` (102p) | `339744545855852248219583` | `2037131 * 166775993225694493` | `k=51` (`38b`) | `18b / 0b` | **100.0%** |
| **79b** | `ecm_wave2` (114p) | `562851413260754299196101` | `19202831 * 29310855949352171` | `k=11` (`38b`) | `21b / 0b` | **100.0%** |
| **79b** | `lucas5_b997` (361p) | `473479036376350357057643` | `313620383 * 1509720228791221` | `k=33` (`40b`) | `19b / 0b` | **100.0%** |
| **79b** | `lucas5_b997` (361p) | `327213485860469012224163` | `658371863 * 497004055382101` | `k=70` (`38b`) | `19b / 0b` | **100.0%** |
| **79b** | `lucas5_b997` (361p) | `540555567075351306486199` | `68137165273 * 7933343938063` | `k=13` (`38b`) | `0b / 35b` | **100.0%** |
| **79b** | `lucas5_b997` (543p) | `568870755702456447969769` | `151641445321 * 3751420032289` | `k=6` (`37b`) | `0b / 37b` | **100.0%** |
| **79b** | `parallel5_lucas_pm1_pp1` (805p) | `403970135106674692710043` | `17663069531 * 22870890837953` | `k=65` (`37b`) | `14b / 13b` | **62.9%** |
| **79b** | `parallel5_lucas_pm1_pp1` (805p) | `512598744651635320603789` | `73025423459 * 7019455969871` | `k=6` (`38b`) | `26b / 14b` | **62.2%** |
| **79b** | `parallel5_lucas_pm1_pp1` (907p) | `479399102426868840888239` | `528420015311 * 907231158049` | `k=7` (`37b`) | `33b / 15b` | **61.5%** |
| **79b** | `parallel5_lucas_pm1_pp1` (771p) | `490654164934784151049811` | `1580574253 * 310427785346687` | `k=51` (`36b`) | `23b / 12b` | **61.3%** |

## 4. Top 15 Unsolved Frontier Keys (With Exact X-Ray Prescription)
| Bits | Exact `n` | Exact `p * q` | `q/p` | Best Branch (`B1 / B2` Req) | Best `k` (`Shad`) | Warp Steps | Archetype |
|---:|---|---|---:|---|---|---:|---|
| **79b** | `533572627999231433141117` | `30780992699 * 17334484082983` | `563.1555` | `q+1` (`1103 / 18047`) | `k=85` (`38b`) | `15904343958032` | `DEEP_STAGE2_11K_TO_65K` |
| **79b** | `468963913946454369403771` | `91457737171 * 5127657084601` | `56.0659` | `p-1` (`1117 / 3253`) | `k=55` (`39b`) | `1770182` | `DEEP_STAGE2_11K_TO_65K` |
| **79b** | `511104889119484633648049` | `43472838971 * 11756878575619` | `270.4419` | `p-1` (`617 / 640531`) | `k=19` (`39b`) | `10370519411704` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **79b** | `550066627919904630447323` | `331395537079 * 1659849232637` | `5.0087` | `p-1` (`rigid / rigid`) | `k=39` (`37b`) | `1243024` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **79b** | `491952922381171456977517` | `383320128271 * 1283399660227` | `3.3481` | `q+1` (`1039 / 428303`) | `k=5` (`33b`) | `18801708` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **79b** | `512068096209911268830809` | `105577945453 * 4850142650653` | `45.939` | `p-1` (`rigid / rigid`) | `k=14` (`30b`) | `2138218` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **79b** | `520049003098138177775437` | `57954173047 * 8973452225371` | `154.837` | `p-1` (`19 / 6602207`) | `k=14` (`39b`) | `7589117934763` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **79b** | `337088513642843476946347` | `26665722527 * 12641266828661` | `474.0643` | `q-1` (`3347 / 4643`) | `k=14` (`37b`) | `11506746065489` | `DEEP_STAGE2_11K_TO_65K` |
| **78b** | `207354634168919769138989` | `68137306049 * 3043188030061` | `44.6626` | `p+1` (`197 / 209621`) | `k=21` (`39b`) | `43259483` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `301199078020505191692719` | `491454096383 * 612873267793` | `1.2471` | `p+1` (`1024 / 6955589`) | `k=6` (`36b`) | `3399888` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `270353932159888989086453` | `68094172547 * 3970294696999` | `58.3059` | `p-1` (`rigid / rigid`) | `k=3` (`36b`) | `27399939` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `162405429087777263705231` | `67768256141 * 2396482340491` | `35.3629` | `p-1` (`1871 / 139309`) | `k=65` (`36b`) | `63421880` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `264063867901358770962307` | `89795401211 * 2940728192537` | `32.7492` | `p-1` (`rigid / rigid`) | `k=19` (`32b`) | `42950238` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `194972037744953009762773` | `166626238159 * 1170116062747` | `7.0224` | `p-1` (`173 / 336533`) | `k=23` (`35b`) | `2981123` | `RIGID_SIEVE_OR_ECM_TARGET` |
| **78b** | `300617461525495445512967` | `208810930313 * 1439663436559` | `6.8946` | `p-1` (`827 / 78707`) | `k=85` (`39b`) | `83510117` | `RIGID_SIEVE_OR_ECM_TARGET` |
