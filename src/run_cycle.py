import argparse
import difflib
import json
from pathlib import Path
from db import init_db, get_conn, get_state, update_state
from ml_engine import generate_disjoint_splits, train_and_build_hints, benchmark_solver_code
from gemini_evolver import propose_upgrade

SOLVER_PATH = Path("src/active_solver.py")
REPORT_PATH = Path("reports/CHAT_REPORT.md")
PROBE_LIMIT = 128


def build_chat_report():
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    state = get_state()
    with get_conn() as conn:
        cycles = conn.execute("SELECT * FROM cycle_runs ORDER BY cycle_id DESC LIMIT 12").fetchall()
        hyps = conn.execute("SELECT * FROM hypothesis_ledger ORDER BY hyp_id DESC LIMIT 12").fetchall()
        apis = conn.execute("SELECT * FROM api_ledger ORDER BY call_id DESC LIMIT 5").fetchall()
        fails = conn.execute("SELECT * FROM failure_forensics ORDER BY fail_id DESC LIMIT 5").fetchall()
        tok_sum = conn.execute(
            "SELECT COALESCE(SUM(input_tokens),0) AS inp, COALESCE(SUM(thought_tokens),0) AS th, "
            "COALESCE(SUM(output_tokens),0) AS outp, COALESCE(SUM(total_tokens),0) AS tot FROM api_ledger"
        ).fetchone()

    lines = [
        "# RSA ML Evolver v2 — Deep Diagnostic Chat Report",
        f"- **Active Target Stage:** `{state['current_digits']}` digits (Strict Cap: `{PROBE_LIMIT}` probes/key, Disjoint Unseen `n`)",
        f"- **Current Stage Benchmark:** `{state['best_accuracy']*100:.1f}%` accuracy | `{state['best_avg_probes']:.1f}` avg probes/key",
        f"- **Total Autonomous Cycles Run:** `{state['total_cycles']}`",
        f"- **Cost Optimization Ledger:** `{state['api_calls_made']}` Gemini calls used vs. `{state['api_calls_saved']}` cycles solved locally for **$0.00**",
        f"- **Cumulative API Tokens:** `{tok_sum['tot']}` total (`{tok_sum['inp']}` in / `{tok_sum['th']}` thought / `{tok_sum['outp']}` out)",
        "",
        "## 1. Multi-Cycle Learning & ML Lift Progression (Unseen Test Moduli)",
        "| Cycle | Digits | Test Keys | ML R² | Blind Acc | ML+Math Acc | ML Lift | Avg Probes (Blind->ML) | Gemini | Promoted | Escalated | Winning Methods |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|---|",
    ]
    for r in cycles:
        lines.append(
            f"| #{r['cycle_id']} | {r['digits']} | {r['unique_test_n']} | {r['ml_r2']:.3f} | "
            f"{r['blind_acc']*100:.1f}% | **{r['ml_acc']*100:.1f}%** | `{r['ml_lift_acc']*100:+.1f}%` | "
            f"`{r['blind_probes']:.1f} -> {r['ml_probes']:.1f}` | "
            f"{'Yes' if r['used_gemini'] else 'Saved'} | {'Yes' if r['code_promoted'] else '-'} | "
            f"{'UP!' if r['escalated'] else '-'} | `{r['method_breakdown']}` |"
        )

    lines += [
        "",
        "## 2. Practice -> Predict -> Verify Pattern Ledger",
        "| Digits | Source | Pattern / Hypothesis | Rule / Formula | Practice Lift | Unseen Test Lift | Status |",
        "|---:|---|---|---|---:|---:|:---:|",
    ]
    for h in hyps:
        status = "VERIFIED" if h["verified"] else "REJECTED"
        lines.append(
            f"| {h['digits']} | `{h['source']}` | {h['title']} | {h['formula_or_rule']} | "
            f"`{h['practice_gain']*100:+.1f}%` | `{h['test_gain']*100:+.1f}%` | **{status}** |"
        )

    if fails:
        lines += [
            "",
            "## 3. Hardest Uncracked Keys (Failure Forensics for Next Math Upgrade)",
            "| Cycle | Digits | e | Modulus `n` | Ciphertext `c` | True `q/p` | ML Pred `q/p` | Probes | Stop Reason |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for f in fails:
            lines.append(
                f"| #{f['cycle_id']} | {f['digits']} | {f['e']} | `{f['n']}` | `{f['c']}` | "
                f"`{f['true_ratio']:.3f}` | `{f['pred_ratio_q50']:.3f}` | {f['probes_used']} | `{f['reason']}` |"
            )

    if apis:
        latest_api = apis[0]
        lines += [
            "",
            f"## 4. Latest Gemini Code Evolution Audit (Call #{latest_api['call_id']} — {'PROMOTED' if latest_api['promoted'] else 'REJECTED'})",
            f"- **Rationale:** {latest_api['rationale']}",
            f"- **Tokens:** `{latest_api['total_tokens']}` (`{latest_api['thought_tokens']}` thinking)",
        ]
        if latest_api["diff_text"]:
            lines += ["```diff", latest_api["diff_text"].strip(), "```"]

    lines += ["", "## 5. Active Solver (`src/active_solver.py`)", "```python", SOLVER_PATH.read_text().strip(), "```"]
    REPORT_PATH.write_text("\n".join(lines) + "\n")


def run_single_cycle(digits: int, cycle_seed: int, allow_gemini: bool) -> tuple[int, bool]:
    train_data, val_data, test_data = generate_disjoint_splits(digits=digits, target_unique_n=360, seed=cycle_seed)
    top_feats, splits = train_and_build_hints(train_data, {"val": val_data, "test": test_data})
    val_hints, test_hints = splits["val"]["hints"], splits["test"]["hints"]
    ml_r2 = splits["test"]["r2"]

    current_code = SOLVER_PATH.read_text()

    # Step 1: Practice & Predict Ablation (ML-Guided vs. Blind on Practice-Val & Unseen Test)
    val_blind = benchmark_solver_code(current_code, val_data, None, PROBE_LIMIT)
    val_ml = benchmark_solver_code(current_code, val_data, val_hints, PROBE_LIMIT)
    test_blind = benchmark_solver_code(current_code, test_data, None, PROBE_LIMIT)
    test_ml = benchmark_solver_code(current_code, test_data, test_hints, PROBE_LIMIT)

    prac_lift = val_ml["accuracy"] - val_blind["accuracy"]
    test_lift = test_ml["accuracy"] - test_blind["accuracy"]
    probe_saving = test_blind["avg_probes"] - test_ml["avg_probes"]
    ml_verified = 1 if (prac_lift > 0.01 or probe_saving > 3.0) and (test_lift >= 0.0 or probe_saving > 3.0) else 0

    with get_conn() as conn:
        top_f = top_feats[0]
        conn.execute(
            "INSERT INTO hypothesis_ledger (digits, source, title, formula_or_rule, practice_gain, test_gain, verified) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                digits,
                "python_ml",
                f"3-Head Lehman Warp + Top Signal `{top_f['name']}`",
                f"Continued-fraction 4uvn multipliers from log(q/p) quantiles ({top_f['name']} imp={top_f['importance']:.3f}); saved {probe_saving:.1f} probes",
                prac_lift,
                test_lift,
                ml_verified,
            ),
        )

    used_gemini, promoted = 0, 0
    state = get_state()
    summary = f"Local ML+Math solved {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f} probes)"

    # Step 2: Cost Gate — Call Gemini ONLY if accuracy < 90% under strict 128-probe cap
    if test_ml["accuracy"] < 0.90 and allow_gemini:
        used_gemini = 1
        proposal, tok = propose_upgrade(digits, current_code, val_ml, top_feats, val_ml["failures"])
        cand_code = proposal["candidate_code"]

        # Practice -> Predict -> Verify candidate code on BOTH Practice-Val and Locked-Test
        cand_val = benchmark_solver_code(cand_code, val_data, val_hints, PROBE_LIMIT)
        cand_test = benchmark_solver_code(cand_code, test_data, test_hints, PROBE_LIMIT)

        improves_val = cand_val["ok"] and (
            cand_val["accuracy"] > val_ml["accuracy"] + 0.01
            or (cand_val["accuracy"] >= val_ml["accuracy"] and cand_val["avg_probes"] < val_ml["avg_probes"] * 0.90)
        )
        improves_test = cand_test["ok"] and (
            cand_test["accuracy"] > test_ml["accuracy"]
            or (cand_test["accuracy"] >= test_ml["accuracy"] and cand_test["avg_probes"] < test_ml["avg_probes"] * 0.92)
        )

        diff_text = "".join(
            difflib.unified_diff(
                current_code.splitlines(keepends=True),
                cand_code.splitlines(keepends=True),
                fromfile="a/src/active_solver.py",
                tofile="b/src/active_solver.py",
            )
        )

        if improves_val and improves_test:
            SOLVER_PATH.write_text(cand_code)
            promoted = 1
            prac_code_gain = cand_val["accuracy"] - val_ml["accuracy"]
            test_code_gain = cand_test["accuracy"] - test_ml["accuracy"]
            test_ml = cand_test
            summary = f"Promoted verified Hydrogen upgrade: {proposal['rationale'][:65]}"
        else:
            prac_code_gain = cand_val["accuracy"] - val_ml["accuracy"]
            test_code_gain = cand_test["accuracy"] - test_ml["accuracy"]
            err = cand_val.get("error") or f"val={cand_val['accuracy']*100:.1f}%, test={cand_test['accuracy']*100:.1f}%"
            summary = f"Rejected unverified edit ({err})"

        with get_conn() as conn:
            conn.execute(
                "INSERT INTO api_ledger (digits, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, promoted, rationale, diff_text) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (digits, tok["model"], tok["input_tokens"], tok["thought_tokens"], tok["cached_tokens"],
                 tok["output_tokens"], tok["total_tokens"], promoted, proposal["rationale"], diff_text[:4000]),
            )
            for pat in proposal.get("discovered_patterns", []):
                conn.execute(
                    "INSERT INTO hypothesis_ledger (digits, source, title, formula_or_rule, practice_gain, test_gain, verified) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (digits, "gemini_hydrogen", pat["title"], pat["formula_or_rule"], prac_code_gain, test_code_gain, promoted),
                )
        update_state(api_calls_made=state["api_calls_made"] + 1)
    else:
        update_state(api_calls_saved=state["api_calls_saved"] + 1)

    # Step 3: Escalate digit stage if verified >= 90% under strict 128-probe cap
    escalated = 1 if test_ml["accuracy"] >= 0.90 else 0
    next_digits = digits + 1 if escalated else digits

    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO cycle_runs (digits, unique_test_n, ml_r2, blind_acc, ml_acc, ml_lift_acc, blind_probes, ml_probes, method_breakdown, used_gemini, code_promoted, escalated, summary) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                digits, len(test_data), ml_r2, test_blind["accuracy"], test_ml["accuracy"],
                test_ml["accuracy"] - test_blind["accuracy"], test_blind["avg_probes"], test_ml["avg_probes"],
                json.dumps(test_ml["methods"]), used_gemini, promoted, escalated, summary,
            ),
        )
        cycle_id = cur.lastrowid
        for fail in test_ml["failures"][:3]:
            conn.execute(
                "INSERT INTO failure_forensics (cycle_id, digits, e, n, c, true_p, true_q, true_ratio, pred_ratio_q50, probes_used, reason) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (cycle_id, digits, fail["e"], fail["n"], fail["c"], fail["true_p"], fail["true_q"],
                 fail["true_ratio"], fail["pred_ratio_q50"], fail["probes_used"], fail["reason"]),
            )

    # Benchmark next stage baseline immediately so header metrics are never 0.0% / 999999
    latest_state = get_state()
    update_state(
        current_digits=next_digits,
        best_accuracy=test_ml["accuracy"],
        best_avg_probes=test_ml["avg_probes"],
        total_cycles=latest_state["total_cycles"] + 1,
    )
    return next_digits, bool(used_gemini)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--use-gemini", action="store_true", help="Allow at most 1 Gemini call if stuck < 90%")
    parser.add_argument("--max-cycles", type=int, default=4, help="Autonomous local cycles per GitHub Action run")
    parser.add_argument("--force-digits", type=int, default=0, help="Override starting digit level")
    args = parser.parse_args()

    init_db()
    state = get_state()
    digits = args.force_digits if args.force_digits >= 3 else max(3, state["current_digits"])
    gemini_budget_left = 1 if args.use_gemini else 0

    for step in range(args.max_cycles):
        prev_digits = digits
        digits, called_api = run_single_cycle(
            digits=digits,
            cycle_seed=5000 + state["total_cycles"] + step,
            allow_gemini=(gemini_budget_left > 0),
        )
        if called_api:
            gemini_budget_left -= 1
        # If stuck at the same digit level after attempting (or without) Gemini, pause cleanly for review
        if digits == prev_digits and gemini_budget_left == 0:
            break

    # Refresh header benchmark on the active target digit stage if we just escalated
    final_state = get_state()
    if final_state["current_digits"] != prev_digits:
        tr, va, te = generate_disjoint_splits(digits=final_state["current_digits"], target_unique_n=180, seed=99999)
        _, sp = train_and_build_hints(tr, {"test": te})
        snap = benchmark_solver_code(SOLVER_PATH.read_text(), te, sp["test"]["hints"], PROBE_LIMIT)
        update_state(best_accuracy=snap["accuracy"], best_avg_probes=snap["avg_probes"])

    build_chat_report()
    print(f"Completed multi-cycle run. Active stage: {get_state()['current_digits']} digits.")


if __name__ == "__main__":
    main()
