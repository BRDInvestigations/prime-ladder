# RSA ML Evolver — Blind-Vault & Live Decryptor Chat Report
- **Verified Solver Stage:** `3` digits | **Interactive Decrypt Limit:** `<= 1` char(s) text OR integer `<= 800` (`n <= 999`)
- **Stage Blind Benchmark:** `0.0%` accuracy | `128.0` avg probes/key (Cap: `128`)
- **Cost Ledger:** `1` Gemini calls vs. `0` local **$0.00** cycles | Tokens: `26796` (`24576` thinking)

## 0. Interactive User Decrypt Box Results (Public-Key-Only Execution)
| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Solver Method & Probes | Recovered `m` (Decoded) | Derived Private `d` | Vault Unsealed After (`d_true`, `m_true`) | Verified |
|---:|---|---|---|---|---|---|---|---|
| #2 | `EXTERNAL_PUBLIC_ONLY` | Raw bundle: (11, 899, 179) | `e=11, n=899, c=179` | `Loop at line 79 missing required `budget.step()` call` (128p) | None | `None (Root)` | External (`pow(m,e,n)==c`) | **GUARD/FAIL** |
| #1 | `INPUT_GUARD` | HI | `e=0, n=0, c=0` | `capacity_or_input_guard` (0p) | None | `None (Root)` | list index out of range | **GUARD/FAIL** |

## 1. Multi-Cycle Progression (Strictly Sealed Test Vault)
| Cycle | Digits | Unseen Keys | ML R² | Blind Acc | ML+Math Acc | ML Lift | Probes (Blind->ML) | Gemini | Promoted | Escalated | Methods |
|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|---|
| #1 | 3 | 29 | 0.824 | 0.0% | **0.0%** | `+0.0%` | `128.0->128.0` | Yes | - | - | `{}` |

## 2. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Practice/Test)
> **Protocol Proof:** `OPEN_BOOK_TRAIN` uses `(p, q, d, m)` to train ML. In `BLIND_PRACTICE` and `BLIND_FINAL_TEST`, secrets are locked behind `vault_hash` BEFORE inference; the solver subprocess receives ONLY `(e, n, c)` and unseals the vault AFTER outputting `(recovered_m, recovered_d)`.

| Cycle | Phase | Public Sent `(e, n, c)` | ML Hint (From Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run `(p*q, d_true, m_true)` | Audit |
|---:|---|---|---|---|---|---|---|
| #1 | `OPEN_BOOK_TRAIN` | `(11, 377, 45)` | Targets learned: q/p=2.23, a_mod12=9, kd=9 | `open_book_fit` (0p) | `m=24, d=275` | `[OPEN (Tr]` `13*29, d=275, m=24` | **OK** |

## 3. Verified Pattern & Hypothesis Ledger
| Digits | Source | Pattern | Formula / Rule | Practice Lift | Blind Test Lift | Status |
|---:|---|---|---|---:|---:|:---:|
| 3 | `python_ml` | Open-Book->Blind Transfer (`n_mod_3`) | Trained on private (p,q,d,phi); predicted blind totient jump & 4uvn multipliers (n_mod_3 imp=0.484, saved 0.0 probes) | `+0.0%` | `+0.0%` | **REJECTED** |

## 5. Latest Gemini Code Audit (Call #1 — REJECTED/SKIPPED)
- **Rationale:** API/Parse Guard caught error: JSON parse failed (status=incomplete, thought_tokens=24576): Empty response text (model output was truncated or blank). (`26796` tokens, `24576` thinking)

## 6. Active Solver (`src/active_solver.py`)
```python
import math
from probe_budget import ProbeBudget


def _exact_eth_root(val: int, e: int, budget: ProbeBudget) -> int | None:
    if val < 0 or e <= 0:
        return None
    if val in (0, 1):
        return val
    lo = 1 << ((val.bit_length() - 1) // e)
    hi = lo << 1
    while lo <= hi:
        budget.step()
        mid = (lo + hi) // 2
        p = pow(mid, e)
        if p == val:
            return mid
        if p < val:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def _derive_private_and_decrypt(p: int, n: int, e: int, c: int) -> tuple[int | None, int | None]:
    q = n // p
    if p <= 1 or q <= 1 or p * q != n:
        return None, None
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        return None, None
    d = pow(e, -1, phi)
    m = pow(c, d, n)
    return m, d


def crack_public_key(
    e: int,
    n: int,
    c: int,
    ml_hints: dict | None,
    budget: ProbeBudget,
) -> tuple[int | None, int | None, str]:
    """
    Strictly blind public-key cracker. Receives ONLY (e, n, c) and public ML hints.
    Every loop MUST call budget.step().
    Returns (recovered_m, derived_private_d_or_None, method_tag).
    """
    hints = ml_hints or {}
    g = math.gcd(c, n)
    if 1 < g < n:
        m, d = _derive_private_and_decrypt(g, n, e, c)
        return m, d, "gcd_shared"

    # Stage 1: ML Ciphertext Low-Lap Root (recovers m directly WITHOUT needing private key d)
    if e <= 17:
        for k in hints.get("cand_laps", [0, 1])[:4]:
            budget.step()
            if k < 0:
                continue
            m_cand = _exact_eth_root(c + k * n, e, budget)
            if m_cand is not None and 1 < m_cand < n and pow(m_cand, e, n) == c:
                return m_cand, None, "ml_cipher_lap_root"

    # Stage 2: Tiny prime filter (6 steps)
    for sp in (3, 5, 7, 11, 13, 17):
        budget.step()
        if sp < n and n % sp == 0:
            m, d = _derive_private_and_decrypt(sp, n, e, c)
            return m, d, "tiny_prime"

    # Stage 3: ML Direct Totient / Prime-Sum Jump (from ML's learned q/p -> phi(n) estimate)
    a_est = hints.get("pred_a_center", 0)
    valid_mod12 = set(hints.get("valid_a_mod12", range(12)))
    min_a = math.isqrt(n - 1) + 1
    if a_est >= min_a:
        for delta in range(16):
            budget.step()
            for cand_a in (a_est + delta, a_est - delta):
                if cand_a >= min_a and (cand_a % 12) in valid_mod12:
                    b2 = cand_a * cand_a - n
                    if (b2 & 63) in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
                        b = math.isqrt(b2)
                        if b * b == b2 and 1 < (cand_a - b) < n:
                            m, d = _derive_private_and_decrypt(cand_a - b, n, e, c)
                            return m, d, "ml_totient_jump"

    # Stage 4: ML Warped Lehman-Fermat (4*u*v*n = A^2 - B^2 from continued-fraction quantiles)
    for k in hints.get("lehman_multipliers", [1])[:18]:
        budget.step()
        kn4 = 4 * k * n
        a_start = math.isqrt(kn4 - 1) + 1
        for offset in range(3):
            budget.step()
            a = a_start + offset
            b2 = a * a - kn4
            if (b2 & 63) not in (0, 1, 4, 9, 16, 17, 25, 33, 36, 41, 49, 57):
                continue
            b = math.isqrt(b2)
            if b * b == b2:
                f = math.gcd(a - b, n)
                if 1 < f < n:
                    m, d = _derive_private_and_decrypt(f, n, e, c)
                    return m, d, "ml_lehman_warp"

    # Stage 5: ML Residue-Sieved Fermat on (p + q) mod 24
    a = min_a
    while budget.used < budget.limit:
        budget.step()
        if (a % 12) in valid_mod12:
            b2 = a * a - n
            b = math.isqrt(b2)
            if b * b == b2 and 1 < (a - b) < n:
                m, d = _derive_private_and_decrypt(a - b, n, e, c)
                return m, d, "ml_residue_fermat"
        a += 1

    return None, None, "budget_exhausted"
```
