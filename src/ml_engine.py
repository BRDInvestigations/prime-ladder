import ast
import math
import random
import subprocess
import sys
import tempfile
import time
import json
import numpy as np
from sympy import isprime
from sklearn.ensemble import RandomForestRegressor

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
ALLOWED_IMPORTS = {"math"}

def generate_dataset(digits: int, count: int, e: int = 3, seed: int = 42):
    rng = random.Random(seed)
    low_n, high_n = 10 ** (digits - 1), (10 ** digits) - 1
    sqrt_high = max(5, math.isqrt(high_n))
    samples = []
    seen_n = set()

    while len(samples) < count:
        p = rng.randint(3, sqrt_high)
        if not isprime(p):
            continue
        q_min = max(3, (low_n + p - 1) // p)
        q_max = max(q_min, high_n // p)
        q = rng.randint(q_min, q_max)
        if p == q or not isprime(q):
            continue

        n = p * q
        if not (low_n <= n <= high_n):
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) != 1:
            continue
        d = pow(e, -1, phi)
        if d == e:
            continue

        m = rng.randint(2, n - 1)
        if math.gcd(m, n) != 1:
            continue

        c = pow(m, e, n)
        samples.append({
            "n": n, "e": e, "c": c, "m": m,
            "p": min(p, q), "q": max(p, q),
            "k_laps": (m ** e) // n,
        })
        seen_n.add(n)
    return samples

def extract_features(sample: dict, max_bits: int = 40):
    n, c = sample["n"], sample["c"]
    n_bits = [(n >> i) & 1 for i in range(max_bits)]
    n_mods = [n % sp for sp in SMALL_PRIMES]
    c_mods = [c % sp for sp in SMALL_PRIMES]
    extra = [math.isqrt(n), n - math.isqrt(n) ** 2, math.gcd(c, n)]
    return n_bits + n_mods + c_mods + extra

def feature_names(max_bits: int = 40):
    return (
        [f"n_bit_{i}" for i in range(max_bits)]
        + [f"n_mod_{sp}" for sp in SMALL_PRIMES]
        + [f"c_mod_{sp}" for sp in SMALL_PRIMES]
        + ["isqrt_n", "n_minus_isqrt_sq", "gcd_c_n"]
    )

def run_local_ml_pattern_mining(train_data: list, test_data: list):
    """Trains local Random Forest to predict p / sqrt(n) and returns top math features."""
    X_train = np.array([extract_features(s) for s in train_data])
    y_train = np.array([s["p"] / math.isqrt(s["n"]) for s in train_data])

    X_test = np.array([extract_features(s) for s in test_data])
    y_test = np.array([s["p"] / math.isqrt(s["n"]) for s in test_data])

    model = RandomForestRegressor(n_estimators=80, max_depth=12, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    r2_score = float(model.score(X_test, y_test))
    preds = model.predict(X_test)

    names = feature_names()
    top_idx = np.argsort(model.feature_importances_)[::-1][:5]
    top_patterns = [
        {
            "title": f"ML High-Signal Feature: {names[i]}",
            "formula_or_rule": f"Feature `{names[i]}` predicts p/isqrt(n) with importance {model.feature_importances_[i]:.4f}",
            "importance": float(model.feature_importances_[i]),
        }
        for i in top_idx
    ]
    ml_hints = [{"pred_p_est": max(3, int(preds[i] * math.isqrt(test_data[i]["n"])))} for i in range(len(test_data))]
    return r2_score, top_patterns, ml_hints

def validate_code_safety(code: str) -> tuple[bool, str]:
    """Blocks unsafe imports or exec/eval calls before running auto-edited code."""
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
                return False, f"Blocked builtin call: {node.func.id}"
    return True, "OK"

def benchmark_solver_code(code: str, test_data: list, ml_hints: list, timeout_s: int = 12):
    """Runs candidate solver in a subprocess sandbox on held-out unseen keys."""
    safe, reason = validate_code_safety(code)
    if not safe:
        return {"ok": False, "error": reason, "accuracy": 0.0, "avg_ms": 999999.0}

    harness = """
import json, sys, time
import candidate

payload = json.loads(sys.stdin.read())
solved = 0
t0 = time.perf_counter()
for item, hint in zip(payload["test"], payload["hints"]):
    try:
        out = candidate.crack_public_key(item["e"], item["n"], item["c"], hint)
        if out == item["m"]:
            solved += 1
    except Exception:
        pass
elapsed_ms = (time.perf_counter() - t0) * 1000.0
n_cases = max(1, len(payload["test"]))
print(json.dumps({"ok": True, "accuracy": solved / n_cases, "avg_ms": elapsed_ms / n_cases}))
"""
    with tempfile.TemporaryDirectory() as tmpdir:
        with open(f"{tmpdir}/candidate.py", "w") as f:
            f.write(code)
        with open(f"{tmpdir}/harness.py", "w") as f:
            f.write(harness)

        try:
            proc = subprocess.run(
                [sys.executable, f"{tmpdir}/harness.py"],
                input=json.dumps({"test": test_data, "hints": ml_hints}),
                text=True, capture_output=True, timeout=timeout_s
            )
            if proc.returncode != 0:
                return {"ok": False, "error": proc.stderr[-300:], "accuracy": 0.0, "avg_ms": 999999.0}
            return json.loads(proc.stdout.strip())
        except subprocess.TimeoutExpired:
            return {"ok": False, "error": f"Timeout > {timeout_s}s", "accuracy": 0.0, "avg_ms": 999999.0}
