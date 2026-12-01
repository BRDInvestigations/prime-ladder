# Prime Ladder v3 — Complete Permanent History (Never Truncated)
- Total Cycles: `7` | Total User Decrypt Runs: `5` | Prime Elimination Rules: `607`

## All Interactive User Decrypt Runs
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault Unsealed After | Verified |
|---:|---|---|---|---|---|---|---|---|
| #5 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (12-bit): (17, 3233, 2426) | `(17, 3233, 2426)` | `ml_bit_beam` (5p) | 684 (`'OK'`) | `2753` | External (`pow(m,e,n)==c`) | **PASS** |
| #4 | `EXTERNAL_PUBLIC_ONLY` | Public bundle (7-bit): (7, 77, 51) | `(7, 77, 51)` | `ml_bit_beam` (5p) | 2 (`'A'`) | `43` | External (`pow(m,e,n)==c`) | **PASS** |
| #3 | `USER_MESSAGE_VAULT` | text_base42: 'HI' | `(11, 4031, 1460)` | `ml_bit_beam` (4p) | 388 (`'HI'`) | `2459` | Seal `a79e9d0f` -> `d=2459, m=388` | **PASS** |
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `(11, 899, 179)` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | External (`pow(m,e,n)==c`) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `(0, 0, 0)` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## All Learning Cycles
| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|
| #7 | **11b** | 32 | 0.985 | 97.7% | 75.0% | **100.0%** | `+25.0%` | `58.7->5.3` | `129778 k/s` | Saved | UP! | `{"ml_bit_beam": 27, "ml_prime_pair_sieve": 5}` |
| #6 | **10b** | 15 | 0.990 | 98.4% | 93.3% | **100.0%** | `+6.7%` | `56.5->4.9` | `116451 k/s` | Saved | UP! | `{"ml_bit_beam": 13, "ml_prime_pair_sieve": 2}` |
| #5 | **9b** | 10 | 0.853 | 98.3% | 100.0% | **100.0%** | `+0.0%` | `19.0->5.4` | `77640 k/s` | Saved | UP! | `{"ml_bit_beam": 8, "ml_cipher_lap_root": 1, "ml_prime_pair_sieve": 1}` |
| #4 | **8b** | 5 | -2.416 | 98.4% | 100.0% | **100.0%** | `+0.0%` | `10.0->5.4` | `50000 k/s` | Saved | UP! | `{"ml_bit_beam": 5}` |
| #3 | **7b** | 62 | 1.000 | 98.7% | 100.0% | **100.0%** | `+0.0%` | `8.1->4.7` | `216773 k/s` | Saved | UP! | `{"ml_bit_beam": 61, "ml_cipher_lap_root": 1}` |
| #2 | **6b** | 23 | 1.000 | 99.5% | 100.0% | **100.0%** | `+0.0%` | `5.7->2.2` | `164501 k/s` | Saved | UP! | `{"ml_bit_beam": 23}` |
| #1 | **6b** | 29 | 0.824 | 0.0% | 0.0% | **0.0%** | `+0.0%` | `128.0->128.0` | `0 k/s` | Yes | - | `{}` |
