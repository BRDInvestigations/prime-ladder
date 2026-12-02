# Prime Ladder v7.3 — Number Discovery & Deep X-Ray Dossier
- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `1008` total (`924` SOLVED | `84` FAILED) across `65b`–`76b`
- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `1000` exact records with `(B1, B2)` & multiplier X-rays)

## 1. Solved vs. Unsolved Shadow-Compression Fingerprint
| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **FAILED** | 84 | 2042.5 | 106.81 | **45.0%** | 23.7b | 23.4b | 35.19b | 0.5181 |
| **SOLVED** | 924 | 942.8 | 3317037321.51 | **49.7%** | 20.5b | 20.5b | 37.42b | 0.5171 |

## 1.5. Deep X-Ray Bottleneck Diagnosis (Why Failed Keys Escaped)
| Hidden Archetype | Failed Keys | Solved Keys | Failed Avg `q/p` | Failed Avg Best-`k` Shadow Bits | Exact Meaning |
|---|---:|---:|---:|---:|---|
| `RIGID_SIEVE_OR_ECM_TARGET` | **38** | 291 | 100.59 | 34.4b | All p±1 & q±1 rigid — requires multi-curve ECM or GF(2)/SQUFOF square compression |
| `DEEP_STAGE2_11K_TO_65K` | **26** | 212 | 80.34 | 35.0b | Smooth B1<=4093 with one prime in 11k..65k — rescued by wider Stage-2 wheel |
| `B1_GAP_317_TO_997` | **15** | 169 | 107.55 | 33.2b | Medium factor in 317..997 blocked Stage-2 — rescued by raising Stage-1 B1 |
| `IN_RANGE_JACOBI_OR_POWER` | **5** | 252 | 289.48 | 31.0b | Already inside B1<=313, B2<=10.6k — escaped via 25% Lucas Jacobi blind spot or prime power |

## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?
| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |
|---|---:|---:|---:|---:|---:|
| `ecm_paired_mod120` | 354 | 72.8b | 1446.3p | 39.3% | 36.17b |
| `ecm_wave3` | 203 | 70.5b | 682.8p | 48.3% | 36.72b |
| `ecm_wave2` | 141 | 70.9b | 329.8p | 56.6% | 40.77b |
| `ecm_stage2_mod60` | 71 | 65.5b | 1104.4p | 50.9% | 32.39b |
| `parallel3_lucas_pm1_pp1` | 67 | 71.9b | 1133.4p | 64.7% | 35.59b |
| `ecm_wave1` | 66 | 69.7b | 149.2p | 72.7% | 46.49b |
| `ml_cipher_lap_root` | 12 | 71.9b | 16.4p | 52.3% | 38.69b |
| `lucas_p_plus_1` | 9 | 69.8b | 867.1p | 93.9% | 35.72b |
| `adaptive_mod8_squfof` | 1 | 65.0b | 1855.0p | 41.4% | 34.9b |

## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)
| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Best Public `k` (`Shadow Bits`) | `(p-1)/(p+1)` Leftover Bits | Collapse % |
|---:|---|---|---|---|---|---:|
| **76b** | `ecm_wave1` (127p) | `46640480058035986075249` | `2500591 * 18651782741774239` | `k=30` (`37b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (215p) | `65152614526596970211623` | `569797 * 114343554856548859` | `k=17` (`36b`) | `0b / 19b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (243p) | `59433541366994399626561` | `10749337 * 5529042522994153` | `k=17` (`34b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (263p) | `60786051958112824020721` | `3608837 * 16843667906894333` | `k=17` (`37b`) | `14b / 0b` | **100.0%** |
| **76b** | `ecm_wave2` (441p) | `68688540202148422871353` | `6021109 * 11407954946862517` | `k=42` (`36b`) | `0b / 20b` | **100.0%** |
| **76b** | `ecm_wave2` (441p) | `68688540202148422871353` | `6021109 * 11407954946862517` | `k=42` (`36b`) | `0b / 20b` | **100.0%** |
| **76b** | `ecm_wave2` (446p) | `57170479960937410019963` | `17941289 * 3186531355742467` | `k=14` (`37b`) | `0b / 0b` | **100.0%** |
| **76b** | `ecm_wave3` (899p) | `61615752995814029266781` | `129750069101 * 474880309681` | `k=105` (`37b`) | `0b / 18b` | **100.0%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1111p) | `66048303218361638594209` | `244456240681 * 270184565689` | `k=7` (`33b`) | `0b / 37b` | **100.0%** |
| **76b** | `parallel3_lucas_pm1_pp1` (1111p) | `66048303218361638594209` | `244456240681 * 270184565689` | `k=7` (`33b`) | `0b / 37b` | **100.0%** |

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
