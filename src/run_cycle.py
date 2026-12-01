import argparse
from pathlib import Path
from db import init_db, get_conn, get_state, update_state
from ml_engine import generate_dataset, run_local_ml_pattern_mining, benchmark_solver_code
from gemini_evolver import propose_upgrade

SOLVER_PATH = Path("src/active_solver.py")
REPORT_PATH = Path("reports/CHAT_REPORT.md")

def build_chat_report():
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    state = get_state()
    with get_conn() as conn:
        runs = conn.execute("SELECT * FROM runs ORDER BY run_id DESC LIMIT 10").fetchall()
        patterns = conn.execute("SELECT * FROM patterns ORDER BY pattern_id DESC LIMIT 12").fetchall()
        latest_ver = conn.execute("SELECT * FROM solver_versions ORDER BY version_id DESC LIMIT 1").fetchone()

    lines = [
        "# RSA ML Evolver — Chat Paste Report",
        f"- **Current Digit Level:** `{state['current_digits']}` digits",
        f"- **Total Automated Runs:** `{state['total_runs']}`",
        f"- **Best Accuracy (Current Stage):** `{state['best_accuracy']*100:.1f}%` ({state['best_avg_ms']:.3f} ms/key)",
        "",
        "## Recent Learning Runs",
        "| Run | Digits | ML R² | Solver Acc | Avg ms | Gemini Used | Promoted | Escalated | Notes |",
        "|---:|---:|---:|---:|---:|:---:|:---:|:---:|---|",
    ]
    for r in runs:
        lines.append(
            f"| #{r['run_id']} | {r['digits']} | {r['ml_feature_score']:.3f} | "
            f"{r['solver_accuracy']*100:.1f}% | {r['avg_solve_ms']:.3f} | "
            f"{'Yes' if r['used_gemini'] else 'No'} | {'Yes' if r['code_promoted'] else 'No'} | "
            f"{'UP!' if r['escalated'] else '-'} | {r['summary']} |"
        )

    lines += ["", "## Discovered Math & ML Patterns (Latest 12)",
              "| Digits | Source | Pattern | Rule / Formula |",
              "|---:|---|---|---|"]
    for p in patterns:
        lines.append(f"| {p['digits']} | `{p['source']}` | {p['title']} | {p['formula_or_rule']} |")

    lines += ["", "## Active Solver (`src/active_solver.py`)", "```python", SOLVER_PATH.read_text().strip(), "```"]
    if latest_ver and not latest_ver["promoted"]:
        lines += ["", f"> Last Gemini attempt (not promoted): {latest_ver['rationale']}"]

    REPORT_PATH.write_text("\n".join(lines) + "\n")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--use-gemini", action="store_true", help="Allow 1 Gemini 4 Hydrogen call if needed")
    parser.add_argument("--force-digits", type=int, default=0, help="Override current digit level")
    args = parser.parse_args()

    init_db()
    state = get_state()
    digits = args.force_digits if args.force_digits >= 2 else state["current_digits"]

    # 1. Generate separate train & unseen test datasets
    train_data = generate_dataset(digits=digits, count=400, seed=100 + state["total_runs"])
    test_data = generate_dataset(digits=digits, count=100, seed=9000 + state["total_runs"])

    # 2. Run FREE local Python ML pattern mining
    ml_r2, ml_patterns, ml_hints = run_local_ml_pattern_mining(train_data, test_data)
    with get_conn() as conn:
        for pat in ml_patterns[:2]:
            conn.execute(
                "INSERT INTO patterns (digits, source, title, formula_or_rule, importance, verified) VALUES (?, ?, ?, ?, ?, ?)",
                (digits, "python_ml", pat["title"], pat["formula_or_rule"], pat["importance"], 1)
            )

    # 3. Benchmark current active_solver.py
    current_code = SOLVER_PATH.read_text()
    base_res = benchmark_solver_code(current_code, test_data, ml_hints)
    best_acc, best_ms = base_res["accuracy"], base_res["avg_ms"]

    used_gemini, promoted = 0, 0
    summary = f"Baseline evaluated ({best_acc*100:.1f}%)"

    # 4. Call Gemini 4 Hydrogen ONLY if enabled AND solver has room to improve (< 95% or slow)
    if args.use_gemini and (best_acc < 0.95 or best_ms > 5.0):
        used_gemini = 1
        with get_conn() as conn:
            past = [dict(r) for r in conn.execute("SELECT digits, source, title, formula_or_rule FROM patterns").fetchall()]

        proposal = propose_upgrade(digits, current_code, base_res, ml_patterns, past)
        cand_code = proposal["candidate_code"]
        cand_res = benchmark_solver_code(cand_code, test_data, ml_hints)

        # Promote ONLY if accuracy improves, OR accuracy matches >=95% and speed improves by >10%
        better_acc = cand_res["ok"] and cand_res["accuracy"] > best_acc
        faster_same = cand_res["ok"] and cand_res["accuracy"] >= max(0.95, best_acc) and cand_res["avg_ms"] < best_ms * 0.9

        if better_acc or faster_same:
            SOLVER_PATH.write_text(cand_code)
            best_acc, best_ms = cand_res["accuracy"], cand_res["avg_ms"]
            promoted = 1
            summary = f"Promoted Hydrogen edit: {proposal['rationale'][:70]}"
        else:
            err = cand_res.get("error", f"acc={cand_res['accuracy']*100:.1f}%, ms={cand_res['avg_ms']:.2f}")
            summary = f"Rejected Hydrogen edit ({err})"

        with get_conn() as conn:
            conn.execute(
                "INSERT INTO solver_versions (digits, accuracy, avg_solve_ms, promoted, rationale, code) VALUES (?, ?, ?, ?, ?, ?)",
                (digits, cand_res["accuracy"], cand_res["avg_ms"], promoted, proposal["rationale"], cand_code)
            )
            for p in proposal.get("discovered_patterns", []):
                conn.execute(
                    "INSERT INTO patterns (digits, source, title, formula_or_rule, importance, verified) VALUES (?, ?, ?, ?, ?, ?)",
                    (digits, "gemini_hydrogen", p["title"], p["formula_or_rule"], 1.0 if promoted else 0.0, promoted)
                )

    # 5. Digit Escalation Gate
    escalated = 0
    next_digits = digits
    if best_acc >= 0.95 and best_ms < 20.0:
        next_digits = digits + 1
        escalated = 1
        summary += f" -> Escalated to {next_digits} digits!"

    with get_conn() as conn:
        conn.execute(
            "INSERT INTO runs (digits, ml_feature_score, solver_accuracy, avg_solve_ms, used_gemini, code_promoted, escalated, summary) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (digits, ml_r2, best_acc, best_ms, used_gemini, promoted, escalated, summary)
        )

    update_state(
        current_digits=next_digits,
        best_accuracy=0.0 if escalated else best_acc,
        best_avg_ms=999999.0 if escalated else best_ms,
        total_runs=state["total_runs"] + 1,
    )
    build_chat_report()
    print(f"Done! {summary}")

if __name__ == "__main__":
    main()
