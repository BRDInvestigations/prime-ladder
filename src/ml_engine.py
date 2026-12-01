import ast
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


def generate_disjoint_splits(digits: int, target_unique_n: int = 360, seed: int = 42):
    """Generates Train / Practice-Val / Locked-Test splits with ZERO shared moduli n."""
    rng = random.Random(seed + digits * 1009)
    low_n, high_n = 10 ** (digits - 1), (10 ** digits) - 1
    sqrt_high = max(7, math.isqrt(high_n))

    unique_pairs: dict[int, tuple[int, int]] = {}
    attempts = 0
    max_attempts = target_unique_n * 80

    while len(unique_pairs) < target_unique_n and attempts < max_attempts:
        attempts += 1
        # Sample log-uniformly across factor sizes so balanced & unbalanced semiprimes both appear
        log_p = rng.uniform(math.log(3.0), math.log(sqrt_high))
        p_cand = max(3, int(round(math.exp(log_p))) | 1)
        p = None
        for delta in range(0, 40, 2):
            if p_cand + delta <= sqrt_high and isprime(p_cand + delta):
                p = p_cand + delta
                break
        if p is None:
            continue

        q_min = max(p + 2, (low_n + p - 1) // p)
        q_max = high_n // p
        if q_min > q_max:
            continue
        q_cand = rng.randint(q_min, q_max) | 1
        q = None
        for delta in range(0, 60, 2):
            if q_cand + delta <= q_max and isprime(q_cand + delta):
                q = q_cand + delta
                break
        if q is None or p == q:
            continue

        n = p * q
        if low_n <= n <= high_n:
            unique_pairs[n] = (min(p, q), max(p, q))

    moduli = list(unique_pairs.keys())
    rng.shuffle(moduli)
    n_total = len(moduli)
    i_train = int(n_total * 0.60)
    i_val = int(n_total * 0.80)

    def build_records(n_list: list[int], msgs_per_n: int):
        rows = []
        for n in n_list:
            p, q = unique_pairs[n]
            phi = (p - 1) * (q - 1)
            valid_es = [e for e in EXPONENTS if math.gcd(e, phi) == 1 and pow(e, -1, phi) != e]
            if not valid_es:
                continue
            for _ in range(msgs_per_n):
                e = rng.choice(valid_es)
                # Include ~20% smaller messages to let ML discover low-lap regimes
                if rng.random() < 0.20 and e <= 7:
                    max_m = max(3, int((20 * n) ** (1.0 / e)))
                    m = rng.randint(2, min(n - 1, max_m))
                else:
                    m = rng.randint(2, n - 1)
                if math.gcd(m, n) != 1:
                    continue
                c = pow(m, e, n)
                rows.append({
                    "n": n, "e": e, "c": c, "m": m,
                    "p": p, "q": q,
                    "log_ratio": math.log(q / p),
                    "a_mod12": ((p + q) // 2) % 12 if (p > 2 and q > 2) else 0,
                    "low_lap": 1 if (e <= 7 and (m ** e) // n < 16) else 0,
                })
        return rows

    return (
        build_records(moduli[:i_train], msgs_per_n=2),
        build_records(moduli[i_train:i_val], msgs_per_n=1),
        build_records(moduli[i_val:], msgs_per_n=1),
    )


def extract_scale_invariant_features(sample: dict) -> list[float]:
    """Scale-invariant algebraic, Jacobi-residue, and ciphertext features across any digit length."""
    n, e, c = sample["n"], sample["e"], sample["c"]
    root = math.isqrt(n)
    bit_len = n.bit_length()

    # 1. Scale-free geometry near sqrt(n) and power-of-2 mantissa
    mantissa = n / float(1 << bit_len)
    frac_above_sq = (n - root * root) / float(max(1, root))
    c_norm = c / float(n)
    c_res_pow = pow(c, n + 1, n) / float(n)  # Euler resonance: c^(n+1) == c^(p+q) mod n

    # 2. Normalized modular & Jacobi quadratic-residue fingerprints
    mod_feats = [(n % sp) / float(sp) for sp in SMALL_ODD_PRIMES]
    jac_n = [float(jacobi_symbol(n % sp, sp)) for sp in SMALL_ODD_PRIMES]
    jac_c = [float(jacobi_symbol(c, n)) if n % 2 == 1 else 0.0]

    # 3. Wheel / Fermat modular congruences
    wheel_feats = [(n % 24) / 24.0, (n % 30) / 30.0, (n % 60) / 60.0, math.log(e + 1.0)]

    # 4. Low-lap fractional root proximity signals for k = 0..3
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


def _ratio_quantiles_to_multipliers(q15: float, q50: float, q85: float, count: int = 20) -> list[int]:
    """Converts ML log(q/p) quantile interval into unique k = u*v Lehman multipliers via continued fractions."""
    multipliers = []
    seen = set()
    grid = np.linspace(max(0.0, q15), max(0.05, q85), 18).tolist()
    # Prioritize median prediction first
    ordered_logs = [max(0.0, q50)] + sorted(grid, key=lambda x: abs(x - q50))
    for lr in ordered_logs:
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
    """Exact modular sieve: keep only `a mod 12` where `a^2 - n` is a quadratic residue mod 24."""
    squares_mod24 = {0, 1, 4, 9, 12, 16}
    return [a for a in range(12) if ((a * a - n) % 24) in squares_mod24]


def train_and_build_hints(train_data: list, eval_splits: dict[str, list]):
    """Trains 3 local ML heads ($0 API cost) and builds per-key hints for Practice and Test splits."""
    X_train = np.array([extract_scale_invariant_features(s) for s in train_data])
    y_ratio = np.array([s["log_ratio"] for s in train_data])
    y_amod = np.array([s["a_mod12"] for s in train_data])
    y_lap = np.array([s["low_lap"] for s in train_data])

    reg_q50 = GradientBoostingRegressor(loss="squared_error", n_estimators=90, max_depth=4, random_state=42).fit(X_train, y_ratio)
    reg_q15 = GradientBoostingRegressor(loss="quantile", alpha=0.15, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)
    reg_q85 = GradientBoostingRegressor(loss="quantile", alpha=0.85, n_estimators=70, max_depth=3, random_state=42).fit(X_train, y_ratio)

    clf_amod = HistGradientBoostingClassifier(max_iter=60, max_depth=4, random_state=42).fit(X_train, y_amod)
    has_both_laps = len(set(y_lap.tolist())) > 1
    clf_lap = HistGradientBoostingClassifier(max_iter=50, max_depth=3, random_state=42).fit(X_train, y_lap) if has_both_laps else None

    names = feature_names()
    top_idx = np.argsort(reg_q50.feature_importances_)[::-1][:5]
    top_features = [
        {"name": names[i], "importance": float(reg_q50.feature_importances_[i])}
        for i in top_idx
    ]

    split_outputs = {}
    for split_name, rows in eval_splits.items():
        X_ev = np.array([extract_scale_invariant_features(s) for s in rows])
        y_ev = np.array([s["log_ratio"] for s in rows])
        r2 = float(reg_q50.score(X_ev, y_ev)) if len(rows) > 2 else 0.0

        p15, p50, p85 = reg_q15.predict(X_ev), reg_q50.predict(X_ev), reg_q85.predict(X_ev)
        amod_probs = clf_amod.predict_proba(X_ev)
        amod_classes = list(clf_amod.classes_)
        lap_probs = clf_lap.predict_proba(X_ev)[:, 1] if clf_lap is not None else np.zeros(len(rows))

        hints = []
        for i, row in enumerate(rows):
            mults = _ratio_quantiles_to_multipliers(float(p15[i]), float(p50[i]), float(p85[i]))
            alg_valid = set(_exact_algebraic_a_mod12(row["n"]))
            # Rank algebraically legal `a mod 12` residues by ML probability
            ranked = sorted(
                alg_valid,
                key=lambda cls: float(amod_probs[i][amod_classes.index(cls)]) if cls in amod_classes else 0.0,
                reverse=True,
            )
            cand_laps = [0, 1, 2, 3] if float(lap_probs[i]) > 0.25 else [0]
            hints.append({
                "lehman_multipliers": mults,
                "valid_a_mod12": ranked if ranked else list(alg_valid),
                "cand_laps": cand_laps,
                "pred_ratio_q50": float(math.exp(min(float(p50[i]), 8.0))),
            })
        split_outputs[split_name] = {"r2": r2, "hints": hints}

    return top_features, split_outputs


def _loop_calls_budget_step(loop_node: ast.AST) -> bool:
    for child in ast.walk(loop_node):
        if isinstance(child, ast.Call) and isinstance(child.func, ast.Attribute):
            if child.func.attr == "step":
                return True
    return False


def validate_code_safety(code: str) -> tuple[bool, str]:
    """AST Gate: blocks unsafe calls AND enforces budget.step() inside every loop so no solver can brute-force."""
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
        elif isinstance(node, (ast.For, ast.While)):
            if not _loop_calls_budget_step(node):
                return False, f"Loop at line {node.lineno} missing required `budget.step()` call"
    return True, "OK"


def benchmark_solver_code(code: str, dataset: list, hints: list | None, probe_limit: int = 128, timeout_s: int = 15):
    safe, reason = validate_code_safety(code)
    if not safe:
        return {"ok": False, "error": reason, "accuracy": 0.0, "avg_probes": float(probe_limit), "methods": {}, "failures": []}

    src_dir = str(Path("src").resolve())
    effective_hints = hints if hints is not None else [{} for _ in dataset]

    harness = f"""
import json, sys
sys.path.insert(0, {src_dir!r})
from probe_budget import ProbeBudget, BudgetExceeded
import candidate

payload = json.loads(sys.stdin.read())
solved = 0
total_probes = 0
methods = {{}}
failures = []

for item, hint in zip(payload["data"], payload["hints"]):
    budget = ProbeBudget(limit=payload["limit"])
    tag = "error"
    out = None
    try:
        res = candidate.crack_public_key(item["e"], item["n"], item["c"], hint, budget)
        out, tag = res if isinstance(res, tuple) else (res, "custom")
    except BudgetExceeded:
        tag = "budget_exceeded"
    except Exception as exc:
        tag = f"exc:{{type(exc).__name__}}"

    used = min(budget.used, payload["limit"])
    total_probes += used
    if out == item["m"]:
        solved += 1
        methods[tag] = methods.get(tag, 0) + 1
    else:
        methods[tag] = methods.get(tag, 0) + 1
        if len(failures) < 5:
            failures.append({{
                "e": item["e"], "n": item["n"], "c": item["c"],
                "true_p": item["p"], "true_q": item["q"],
                "true_ratio": round(item["q"] / item["p"], 4),
                "pred_ratio_q50": round(hint.get("pred_ratio_q50", 1.0), 4),
                "probes_used": used, "reason": tag,
            }})

n_cases = max(1, len(payload["data"]))
print(json.dumps({{
    "ok": True,
    "accuracy": solved / n_cases,
    "avg_probes": total_probes / n_cases,
    "methods": methods,
    "failures": failures,
}}))
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        Path(f"{tmpdir}/candidate.py").write_text(code)
        Path(f"{tmpdir}/harness.py").write_text(harness)
        try:
            proc = subprocess.run(
                [sys.executable, f"{tmpdir}/harness.py"],
                input=json.dumps({"data": dataset, "hints": effective_hints, "limit": probe_limit}),
                text=True, capture_output=True, timeout=timeout_s,
            )
            if proc.returncode != 0:
                return {"ok": False, "error": proc.stderr[-300:], "accuracy": 0.0, "avg_probes": float(probe_limit), "methods": {}, "failures": []}
            return json.loads(proc.stdout.strip())
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Timeout > {timeout_s}s", "accuracy": 0.0, "avg_probes": float(probe_limit), "methods": {}, "failures": []}
