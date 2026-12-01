import ast
import hashlib
import json
import math
import random
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from sympy import isprime, jacobi_symbol
from sklearn.ensemble import GradientBoostingRegressor, HistGradientBoostingClassifier

SMALL_ODD_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
EXPONENTS = (3, 5, 7, 11, 17, 257)
ALLOWED_IMPORTS = {"math", "probe_budget"}
FORBIDDEN_SECRET_KEYS = {"p", "q", "d", "phi", "m", "k_laps", "kd_wrap"}


class SealedChallengeVault:
    """
    Cryptographic blind referee: strips private keys (p, q, d, phi) and plaintext (m)
    BEFORE ML inference and solver execution, sealing them behind SHA-256 commitments.
    Only unseals AFTER the solver finishes its blind attempt.
    """
    def __init__(self, full_records: list[dict]):
        self.public_challenges: list[dict] = []
        self._private_vault: dict[int, dict] = {}

        for idx, rec in enumerate(full_records):
            seal_raw = f"{rec['p']}:{rec['q']}:{rec['d']}:{rec['m']}:{rec['n']}"
            seal_hash = hashlib.sha256(seal_raw.encode()).hexdigest()[:16]

            # Public packet contains ONLY (id, e, n, c)
            self.public_challenges.append({
                "id": idx,
                "e": rec["e"],
                "n": rec["n"],
                "c": rec["c"],
            })
            # Secret vault stays strictly in parent referee memory
            self._private_vault[idx] = {
                "p": rec["p"],
                "q": rec["q"],
                "phi": rec["phi"],
                "d": rec["d"],
                "m": rec["m"],
                "vault_hash": seal_hash,
            }

    def verify_after_decryption(self, solver_outputs: list[dict], hints_used: list[dict]) -> dict:
        """Unseals vault ONLY after solver subprocess has exited and committed its answers."""
        solved = 0
        total_probes = 0
        methods: dict[str, int] = {}
        failures: list[dict] = []
        audit_traces: list[dict] = []

        for out_row, pub, hint in zip(solver_outputs, self.public_challenges, hints_used):
            cid = pub["id"]
            secret = self._private_vault[cid]
            m_rec = out_row["m"]
            d_rec = out_row["d"]
            tag = out_row["tag"]
            used = out_row["probes"]

            total_probes += used
            # Public check (pow(m, e, n) == c) AND unsealed vault check (m == secret['m'])
            pub_ok = m_rec is not None and pow(m_rec, pub["e"], pub["n"]) == pub["c"]
            vault_ok = pub_ok and (m_rec == secret["m"]) and (d_rec is None or d_rec == secret["d"])

            methods[tag] = methods.get(tag, 0) + 1
            if vault_ok:
                solved += 1
            elif len(failures) < 5:
                failures.append({
                    "e": pub["e"], "n": pub["n"], "c": pub["c"],
                    "true_p": secret["p"], "true_q": secret["q"],
                    "true_ratio": round(secret["q"] / secret["p"], 4),
                    "pred_ratio_q50": round(hint.get("pred_ratio_q50", 1.0), 4),
                    "probes_used": used, "reason": tag,
                })

            if len(audit_traces) < 3:
                audit_traces.append({
                    "e": pub["e"], "n": pub["n"], "c": pub["c"],
                    "ml_hint_summary": (
                        f"pred_q/p={hint.get('pred_ratio_q50', 1.0):.2f}, "
                        f"a_est={hint.get('pred_a_center', 0)}, "
                        f"lehman_k={hint.get('lehman_multipliers', [1])[:4]}"
                    ),
                    "method_used": tag,
                    "probes_used": used,
                    "recovered_m": m_rec,
                    "recovered_d": d_rec,
                    "vault_hash": secret["vault_hash"],
                    "unsealed_p": secret["p"],
                    "unsealed_q": secret["q"],
                    "unsealed_d": secret["d"],
                    "unsealed_m": secret["m"],
                    "verified_match": 1 if vault_ok else 0,
                })

        n_cases = max(1, len(self.public_challenges))
        return {
            "ok": True,
            "accuracy": solved / n_cases,
            "avg_probes": total_probes / n_cases,
            "methods": methods,
            "failures": failures,
            "audit_traces": audit_traces,
        }


def generate_single_keypair_for_message(digits: int, m_val: int, seed: int | None = None) -> dict:
    """Generates a fresh random D-digit RSA keypair with n > m_val for blind user testing."""
    rng = random.Random(seed)
    low_n = max(10 ** (digits - 1), m_val + 2)
    high_n = (10 ** digits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    for _ in range(20000):
        p = rng.randint(3, sqrt_high) | 1
        if not isprime(p):
            continue
        q_min = max(p + 2, (low_n + p - 1) // p)
        q_max = high_n // p
        if q_min > q_max:
            continue
        q = rng.randint(q_min, q_max) | 1
        if p == q or not isprime(q):
            continue
        n = p * q
        if not (low_n <= n <= high_n) or math.gcd(m_val, n) != 1:
            continue
        phi = (p - 1) * (q - 1)
        valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
        if not valid_es:
            continue
        e = rng.choice(valid_es)
        d = pow(e, -1, phi)
        c = pow(m_val, e, n)
        return {
            "p": min(p, q), "q": max(p, q), "phi": phi,
            "e": e, "d": d, "n": n, "m": m_val, "c": c,
        }
    raise RuntimeError(f"Could not find {digits}-digit RSA modulus above m={m_val}.")


def generate_disjoint_splits(digits: int, target_unique_n: int = 360, seed: int = 42):
    """Generates Open-Book Train + Disjoint Practice & Final-Test sets (zero shared moduli n)."""
    rng = random.Random(seed + digits * 1009)
    low_n, high_n = 10 ** (digits - 1), (10 ** digits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    unique_pairs: dict[int, tuple[int, int]] = {}
    attempts = 0
    while len(unique_pairs) < target_unique_n and attempts < target_unique_n * 80:
        attempts += 1
        log_p = rng.uniform(math.log(3.0), math.log(sqrt_high))
        p_cand = max(3, int(round(math.exp(log_p))) | 1)
        p = next((p_cand + d for d in range(0, 40, 2) if p_cand + d <= sqrt_high and isprime(p_cand + d)), None)
        if p is None:
            continue
        q_min, q_max = max(p + 2, (low_n + p - 1) // p), high_n // p
        if q_min > q_max:
            continue
        q_cand = rng.randint(q_min, q_max) | 1
        q = next((q_cand + d for d in range(0, 60, 2) if q_cand + d <= q_max and isprime(q_cand + d)), None)
        if q is None or p == q:
            continue
        n = p * q
        if low_n <= n <= high_n:
            unique_pairs[n] = (min(p, q), max(p, q))

    moduli = list(unique_pairs.keys())
    rng.shuffle(moduli)
    i_train, i_val = int(len(moduli) * 0.60), int(len(moduli) * 0.80)

    def build_full_records(n_list: list[int], msgs_per_n: int):
        rows = []
        for n in n_list:
            p, q = unique_pairs[n]
            phi = (p - 1) * (q - 1)
            valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
            if not valid_es:
                continue
            for _ in range(msgs_per_n):
                e = rng.choice(valid_es)
                d = pow(e, -1, phi)
                if rng.random() < 0.20 and e <= 7:
                    max_m = max(3, int((20 * n) ** (1.0 / e)))
                    m = rng.randint(2, min(n - 1, max_m))
                else:
                    m = rng.randint(2, n - 1)
                if math.gcd(m, n) != 1:
                    continue
                c = pow(m, e, n)
                rows.append({
                    "n": n, "e": e, "c": c,
                    "p": p, "q": q, "phi": phi, "d": d, "m": m,
                    "log_ratio": math.log(q / p),
                    "a_mod12": ((p + q) // 2) % 12 if (p > 2 and q > 2) else 0,
                    "kd_wrap": (e * d - 1) // phi,
                    "low_lap": 1 if (e <= 7 and (m ** e) // n < 16) else 0,
                })
        return rows

    return (
        build_full_records(moduli[:i_train], msgs_per_n=2),
        build_full_records(moduli[i_train:i_val], msgs_per_n=1),
        build_full_records(moduli[i_val:], msgs_per_n=1),
    )


def extract_public_features(pub_packet: dict) -> list[float]:
    """
    Extracts scale-invariant features using ONLY public (e, n, c).
    Hard-crashes if any private key field exists in pub_packet during blind prediction.
    """
    leaked = FORBIDDEN_SECRET_KEYS.intersection(pub_packet.keys())
    if leaked:
        raise AssertionError(f"SECURITY VIOLATION: Private key field(s) {leaked} passed into public feature extractor!")

    n, e, c = pub_packet["n"], pub_packet["e"], pub_packet["c"]
    root = math.isqrt(n)
    bit_len = n.bit_length()

    mantissa = n / float(1 << bit_len)
    frac_above_sq = (n - root * root) / float(max(1, root))
    c_norm = c / float(n)
    c_res_pow = pow(c, n + 1, n) / float(n)

    mod_feats = [(n % sp) / float(sp) for sp in SMALL_ODD_PRIMES]
    jac_n = [float(jacobi_symbol(n % sp, sp)) for sp in SMALL_ODD_PRIMES]
    jac_c = [float(jacobi_symbol(c, n)) if n % 2 == 1 else 0.0]
    wheel_feats = [(n % 24) / 24.0, (n % 30) / 30.0, (n % 60) / 60.0, math.log(e + 1.0)]

    lap_signals = []
    for k in range(4):
        if e <= 17:
            approx = (c + k * n) ** (1.0 / e)
            lap_signals.append(abs(approx - round(approx)))
        else:
            lap_signals.append(0.5)

    return [mantissa, frac_above_sq, c_norm, c_res_pow] + mod_feats + jac_n + jac_c + wheel_feats + lap_signals


def feature_names() -> list[str]:
    return (
        ["mantissa_2", "frac_above_isqrt", "c_over_n", "euler_resonance_c_n1"]
        + [f"n_mod_{sp}" for sp in SMALL_ODD_PRIMES]
        + [f"legendre_n_{sp}" for sp in SMALL_ODD_PRIMES]
        + ["jacobi_c_n", "n_mod_24", "n_mod_30", "n_mod_60", "log_e"]
        + [f"lap_root_err_k{k}" for k in range(4)]
    )


def _ratio_quantiles_to_multipliers(q15: float, q50: float, q85: float, count: int = 18) -> list[int]:
    multipliers, seen = [], set()
    grid = np.linspace(max(0.0, q15), max(0.05, q85), 16).tolist()
    for lr in [max(0.0, q50)] + sorted(grid, key=lambda x: abs(x - q50)):
        ratio = math.exp(min(lr, 8.0))
        for max_den in (4, 9, 16):
            frac = Fraction(ratio).limit_denominator(max_den)
            k = frac.numerator * frac.denominator
            if 1 <= k <= 512 and k not in seen:
                seen.add(k)
                multipliers.append(k)
                if len(multipliers) >= count:
                    return multipliers
    if 1 not in seen:
        multipliers.insert(0, 1)
    return multipliers[:count]


def _exact_algebraic_a_mod12(n: int) -> list[int]:
    squares_mod24 = {0, 1, 4, 9, 12, 16}
    return [a for a in range(12) if ((a * a - n) % 24) in squares_mod24]


def train_open_book_models(train_records: list[dict]) -> dict:
    """
    ROOM 1 (OPEN BOOK): Uses private keys (p, q, d, phi) + messages (m) in train_records
    to learn mathematical mappings from public observables (e, n, c).
    """
    X_train = np.array([
        extract_public_features({"e": r["e"], "n": r["n"], "c": r["c"]})
        for r in train_records
    ])
    y_ratio = np.array([r["log_ratio"] for r in train_records])
    y_amod = np.array([r["a_mod12"] for r in train_records])
    y_lap = np.array([r["low_lap"] for r in train_records])

    reg_q50 = GradientBoostingRegressor(loss="squared_error", n_estimators=90, max_depth=4, random_state=42).fit(X_train, y_ratio)
    reg_q15 = GradientBoostingRegressor(loss="quantile", alpha=0.15, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    reg_q85 = GradientBoostingRegressor(loss="quantile", alpha=0.85, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    clf_amod = HistGradientBoostingClassifier(max_iter=60, max_depth=4, random_state=42).fit(X_train, y_amod)
    clf_lap = HistGradientBoostingClassifier(max_iter=50, max_depth=3, random_state=42).fit(X_train, y_lap) if len(set(y_lap.tolist())) > 1 else None

    names = feature_names()
    top_idx = np.argsort(reg_q50.feature_importances_)[::-1][:5]
    top_features = [{"name": names[i], "importance": float(reg_q50.feature_importances_[i])} for i in top_idx]

    return {
        "reg_q50": reg_q50, "reg_q15": reg_q15, "reg_q85": reg_q85,
        "clf_amod": clf_amod, "clf_lap": clf_lap,
        "top_features": top_features,
    }


def predict_hints_from_public_only(models: dict, public_challenges: list[dict]) -> tuple[list[dict], np.ndarray]:
    """
    ROOM 2 (BLIND): Takes ONLY public_challenges [{'e', 'n', 'c'}] with zero secret fields.
    Predicts hidden prime ratio, totient center a = (p+q)/2, Lehman multipliers, and lap counts.
    """
    X_pub = np.array([extract_public_features(pub) for pub in public_challenges])
    p15 = models["reg_q15"].predict(X_pub)
    p50 = models["reg_q50"].predict(X_pub)
    p85 = models["reg_q85"].predict(X_pub)
    amod_probs = models["clf_amod"].predict_proba(X_pub)
    amod_classes = list(models["clf_amod"].classes_)
    lap_probs = models["clf_lap"].predict_proba(X_pub)[:, 1] if models["clf_lap"] is not None else np.zeros(len(public_challenges))

    hints = []
    for i, pub in enumerate(public_challenges):
        r_est = math.exp(min(max(0.0, float(p50[i])), 8.0))
        # Direct totient / prime-sum center: a = (p + q)/2 = 0.5 * sqrt(n) * (sqrt(r) + 1/sqrt(r))
        a_center = int(round(0.5 * math.sqrt(pub["n"]) * (math.sqrt(r_est) + 1.0 / math.sqrt(r_est))))
        mults = _ratio_quantiles_to_multipliers(float(p15[i]), float(p50[i]), float(p85[i]))
        alg_valid = set(_exact_algebraic_a_mod12(pub["n"]))
        ranked_mod12 = sorted(
            alg_valid,
            key=lambda cls: float(amod_probs[i][amod_classes.index(cls)]) if cls in amod_classes else 0.0,
            reverse=True,
        )
        hints.append({
            "pred_ratio_q50": r_est,
            "pred_a_center": a_center,
            "lehman_multipliers": mults,
            "valid_a_mod12": ranked_mod12 if ranked_mod12 else list(alg_valid),
            "cand_laps": [0, 1, 2, 3] if float(lap_probs[i]) > 0.25 else [0],
        })
    return hints, p50


def _loop_calls_budget_step(loop_node: ast.AST) -> bool:
    for child in ast.walk(loop_node):
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute) and child.func.attr == "step":
            return True
    return False


def validate_code_safety(code: str) -> tuple[bool, str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc}"

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ALLOWED_IMPORTS:
                    return False, f"Blocked import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ALLOWED_IMPORTS:
                return False, f"Blocked import-from: {node.module}"
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"open", "eval", "exec", "__import__", "compile"}:
                return False, f"Blocked builtin: {node.func.id}"
        elif isinstance(node, (ast.For, ast.While)) and not _loop_calls_budget_step(node):
            return False, f"Loop at line {node.lineno} missing required `budget.step()` call"
    return True, "OK"


def run_blind_subprocess(code: str, public_challenges: list[dict], hints: list[dict], probe_limit: int = 128, timeout_s: int = 15) -> dict:
    """
    Executes solver code in a separate OS process receiving ONLY public_challenges [{'e', 'n', 'c'}] + hints.
    Private keys and messages do NOT exist in this process's memory.
    """
    safe, reason = validate_code_safety(code)
    if not safe:
        return {"ok": False, "error": reason, "outputs": []}

    for pub in public_challenges:
        if FORBIDDEN_SECRET_KEYS.intersection(pub.keys()):
            raise AssertionError("SECURITY VIOLATION: Secret fields detected in subprocess payload!")

    src_dir = str(Path("src").resolve())
    harness = f"""
import json, sys
sys.path.insert(0, {src_dir!r})
from probe_budget import ProbeBudget, BudgetExceeded
import candidate

payload = json.loads(sys.stdin.read())
outputs = []
for pub, hint in zip(payload["public"], payload["hints"]):
    budget = ProbeBudget(limit=payload["limit"])
    m_rec, d_rec, tag = None, None, "error"
    try:
        res = candidate.crack_public_key(pub["e"], pub["n"], pub["c"], hint, budget)
        if isinstance(res, tuple) and len(res) == 3:
            m_rec, d_rec, tag = res
        elif isinstance(res, tuple) and len(res) == 2:
            m_rec, tag = res
        else:
            m_rec, tag = res, "custom"
    except BudgetExceeded:
        tag = "budget_exceeded"
    except Exception as exc:
        tag = f"exc:{{type(exc).__name__}}"
    outputs.append({{"m": m_rec, "d": d_rec, "tag": tag, "probes": min(budget.used, payload["limit"])}})

print(json.dumps({{"ok": True, "outputs": outputs}}))
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        Path(f"{tmpdir}/candidate.py").write_text(code)
        Path(f"{tmpdir}/harness.py").write_text(harness)
        try:
            proc = subprocess.run(
                [sys.executable, f"{tmpdir}/harness.py"],
                input=json.dumps({"public": public_challenges, "hints": hints, "limit": probe_limit}),
                text=True, capture_output=True, timeout=timeout_s,
            )
            if proc.returncode != 0:
                return {"ok": False, "error": proc.stderr[-300:], "outputs": []}
            return json.loads(proc.stdout.strip())
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Timeout > {timeout_s}s", "outputs": []}


def evaluate_blind_vault(code: str, vault: SealedChallengeVault, hints: list[dict] | None, probe_limit: int = 128) -> dict:
    eff_hints = hints if hints is not None else [{} for _ in vault.public_challenges]
    sub = run_blind_subprocess(code, vault.public_challenges, eff_hints, probe_limit=probe_limit)
    if not sub["ok"]:
        return {
            "ok": False, "error": sub["error"], "accuracy": 0.0,
            "avg_probes": float(probe_limit), "methods": {}, "failures": [], "audit_traces": [],
        }
    return vault.verify_after_decryption(sub["outputs"], eff_hints)
