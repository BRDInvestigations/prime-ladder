import argparse
import difflib
import json
import os
from pathlib import Path
import numpy as np

from db import init_db, get_conn, get_state, update_state
from message_codec import (
    get_stage_capacity,
    encode_user_message,
    try_decode_base42,
    parse_public_bundle,
    sync_workflow_and_readme_capacity,
)
from ml_engine import (
    SealedChallengeVault,
    generate_disjoint_splits,
    generate_single_keypair_for_message,
    train_open_book_models,
    predict_hints_from_public_only,
    run_blind_subprocess,
    evaluate_blind_vault,
)
from gemini_evolver import propose_upgrade, GeminiEvolutionError

SOLVER_PATH = Path("src/active_solver.py")
REPORT_PATH = Path("reports/CHAT_REPORT.md")
PROBE_LIMIT = 128


def execute_user_decrypt_box(digits: int, user_message: str, user_public_bundle: str) -> None:
    """Runs the user's custom workflow test in strict Public-Key-Only mode ($0 API credits)."""
    try:
        train_records, _, _ = generate_disjoint_splits(digits=digits, target_unique_n=240, seed=777)
        models = train_open_book_models(train_records)
        solver_code = SOLVER_PATH.read_text()

        if user_public_bundle.strip():
            parsed = parse_public_bundle(user_public_bundle, digits)
            pub_challenge = [{"id": 0, "e": parsed["e"], "n": parsed["n"], "c": parsed["c"]}]
            hints, _ = predict_hints_from_public_only(models, pub_challenge)
            sub = run_blind_subprocess(solver_code, pub_challenge, hints, probe_limit=PROBE_LIMIT)
            out = (
                sub["outputs"][0]
                if sub["ok"] and sub["outputs"]
                else {"m": None, "d": None, "tag": sub.get("error", "err"), "probes": PROBE_LIMIT}
            )

            m_rec, d_rec = out["m"], out["d"]
            pub_verified = 1 if (m_rec is not None and pow(m_rec, parsed["e"], parsed["n"]) == parsed["c"]) else 0
            decoded = try_decode_base42(m_rec) if pub_verified and m_rec else None
            h = hints[0]
            hint_str = f"pred_q/p={h['pred_ratio_q50']:.2f}, a_est={h['pred_a_center']}, lehman_k={h['lehman_multipliers'][:4]}"

            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO user_decrypt_runs (mode, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used, probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        "EXTERNAL_PUBLIC_ONLY",
                        digits,
                        f"Raw bundle: ({parsed['e']}, {parsed['n']}, {parsed['c']})",
                        parsed["e"],
                        parsed["n"],
                        parsed["c"],
                        hint_str,
                        out["tag"],
                        out["probes"],
                        m_rec,
                        decoded,
                        d_rec,
                        "NONE (External Key)",
                        None,
                        None,
                        pub_verified,
                    ),
                )
        elif user_message.strip():
            enc = encode_user_message(user_message, digits)
            full_key = generate_single_keypair_for_message(digits=digits, m_val=enc["m"])
            vault = SealedChallengeVault([full_key])
            hints, _ = predict_hints_from_public_only(models, vault.public_challenges)
            res = evaluate_blind_vault(solver_code, vault, hints, probe_limit=PROBE_LIMIT)
            tr = res["audit_traces"][0]
            decoded = try_decode_base42(tr["recovered_m"]) if tr["recovered_m"] else None

            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO user_decrypt_runs (mode, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used, probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        "USER_MESSAGE_VAULT",
                        digits,
                        f"{enc['mode']}: '{enc['original']}'",
                        tr["e"],
                        tr["n"],
                        tr["c"],
                        tr["ml_hint_summary"],
                        tr["method_used"],
                        tr["probes_used"],
                        tr["recovered_m"],
                        decoded,
                        tr["recovered_d"],
                        tr["vault_hash"],
                        tr["unsealed_d"],
                        tr["unsealed_m"],
                        tr["verified_match"],
                    ),
                )
    except Exception as exc:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO user_decrypt_runs (mode, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used, probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    "INPUT_GUARD",
                    digits,
                    user_public_bundle.strip() or user_message.strip(),
                    0,
                    0,
                    0,
                    str(exc)[:180],
                    "capacity_or_input_guard",
                    0,
                    None,
                    None,
                    None,
                    "SKIPPED",
                    None,
                    None,
                    0,
                ),
            )


def run_single_cycle(digits: int, cycle_seed: int, allow_gemini: bool) -> tuple[int, bool]:
    # 1. Generate Open-Book Train + Sealed Disjoint Practice & Final-Test Vaults
    train_records, prac_records, test_records = generate_disjoint_splits(digits=digits, target_unique_n=360, seed=cycle_seed)
    prac_vault = SealedChallengeVault(prac_records)
    test_vault = SealedChallengeVault(test_records)

    # 2. ROOM 1 (Open Book): Train ML using (p, q, d, phi, m) on Train ONLY
    models = train_open_book_models(train_records)
    top_feats = models["top_features"]

    # 3. ROOM 2 (Blind): Predict hints from public (e, n, c) ONLY
    prac_hints, _ = predict_hints_from_public_only(models, prac_vault.public_challenges)
    test_hints, test_pred_log_r = predict_hints_from_public_only(models, test_vault.public_challenges)

    y_true_r = np.array([r["log_ratio"] for r in test_records])
    ss_res = float(np.sum((y_true_r - test_pred_log_r) ** 2))
    ss_tot = float(np.sum((y_true_r - np.mean(y_true_r)) ** 2)) or 1.0
    ml_r2 = 1.0 - (ss_res / ss_tot)

    current_code = SOLVER_PATH.read_text()

    # 4. Blind Practice & Final-Test Ablation (With ML Hints vs. Blind No-Hints)
    prac_blind = evaluate_blind_vault(current_code, prac_vault, None, PROBE_LIMIT)
    prac_ml = evaluate_blind_vault(current_code, prac_vault, prac_hints, PROBE_LIMIT)
    test_blind = evaluate_blind_vault(current_code, test_vault, None, PROBE_LIMIT)
    test_ml = evaluate_blind_vault(current_code, test_vault, test_hints, PROBE_LIMIT)

    prac_lift = prac_ml["accuracy"] - prac_blind["accuracy"]
    test_lift = test_ml["accuracy"] - test_blind["accuracy"]
    probe_saving = test_blind["avg_probes"] - test_ml["avg_probes"]
    ml_verified = 1 if (prac_lift > 0.01 or probe_saving > 3.0) and (test_lift >= 0.0 or probe_saving > 3.0) else 0

    with get_conn() as conn:
        top_f = top_feats[0]
        conn.execute(
            "INSERT INTO hypothesis_ledger (digits, source, title, formula_or_rule, practice_gain, test_gain, verified) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                digits,
                "python_ml",
                f"Open-Book->Blind Transfer (`{top_f['name']}`)",
                f"Trained on private (p,q,d,phi); predicted blind totient jump & 4uvn multipliers ({top_f['name']} imp={top_f['importance']:.3f}, saved {probe_saving:.1f} probes)",
                prac_lift,
                test_lift,
                ml_verified,
            ),
        )

    used_gemini, promoted = 0, 0
    state = get_state()
    summary = f"Blind test solved {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f} probes)"

    # 5. Cost Gate: Call Gemini Hydrogen ONLY if blind test accuracy < 90% (Crash-Proofed)
    if test_ml["accuracy"] < 0.90 and allow_gemini:
        used_gemini = 1
        try:
            proposal, tok = propose_upgrade(digits, current_code, prac_ml, top_feats, prac_ml["failures"])
            cand_code = proposal["candidate_code"]

            cand_prac = evaluate_blind_vault(cand_code, prac_vault, prac_hints, PROBE_LIMIT)
            cand_test = evaluate_blind_vault(cand_code, test_vault, test_hints, PROBE_LIMIT)

            improves_prac = cand_prac["ok"] and (
                cand_prac["accuracy"] > prac_ml["accuracy"] + 0.01
                or (cand_prac["accuracy"] >= prac_ml["accuracy"] and cand_prac["avg_probes"] < prac_ml["avg_probes"] * 0.90)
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

            prac_gain = cand_prac["accuracy"] - prac_ml["accuracy"]
            test_gain = cand_test["accuracy"] - test_ml["accuracy"]

            if improves_prac and improves_test:
                SOLVER_PATH.write_text(cand_code)
                promoted = 1
                prac_ml, test_ml = cand_prac, cand_test
                summary = f"Promoted Hydrogen upgrade: {proposal['rationale'][:65]}"
            else:
                err = cand_prac.get("error") or f"prac={cand_prac['accuracy']*100:.1f}%, test={cand_test['accuracy']*100:.1f}%"
                summary = f"Rejected unverified edit ({err})"

            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO api_ledger (digits, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, promoted, rationale, diff_text) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        digits,
                        tok["model"],
                        tok["input_tokens"],
                        tok["thought_tokens"],
                        tok["cached_tokens"],
                        tok["output_tokens"],
                        tok["total_tokens"],
                        promoted,
                        proposal["rationale"],
                        diff_text[:4000],
                    ),
                )
                for pat in proposal.get("discovered_patterns", []):
                    conn.execute(
                        "INSERT INTO hypothesis_ledger (digits, source, title, formula_or_rule, practice_gain, test_gain, verified) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (digits, "gemini_hydrogen", pat["title"], pat["formula_or_rule"], prac_gain, test_gain, promoted),
                    )
        except Exception as exc:
            tok = getattr(exc, "token_stats", None) or {
                "model": "gemini-4-hydrogen",
                "input_tokens": 0,
                "thought_tokens": 0,
                "cached_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
            }
            err_msg = str(exc)[:220]
            summary = f"Kept Python solver (Gemini skipped: {err_msg[:70]})"
            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO api_ledger (digits, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, promoted, rationale, diff_text) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        digits,
                        tok["model"],
                        tok["input_tokens"],
                        tok["thought_tokens"],
                        tok["cached_tokens"],
                        tok["output_tokens"],
                        tok["total_tokens"],
                        0,
                        f"API/Parse Guard caught error: {err_msg}",
                        "",
                    ),
                )
        update_state(api_calls_made=int(state["api_calls_made"]) + 1)
    else:
        update_state(api_calls_saved=int(state["api_calls_saved"]) + 1)

    escalated = 1 if test_ml["accuracy"] >= 0.90 else 0
    next_digits = digits + 1 if escalated else digits

    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO cycle_runs (digits, unique_test_n, ml_r2, blind_acc, ml_acc, ml_lift_acc, blind_probes, ml_probes, method_breakdown, used_gemini, code_promoted, escalated, summary) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                digits,
                len(test_records),
                ml_r2,
                test_blind["accuracy"],
                test_ml["accuracy"],
                test_ml["accuracy"] - test_blind["accuracy"],
                test_blind["avg_probes"],
                test_ml["avg_probes"],
                json.dumps(test_ml["methods"]),
                used_gemini,
                promoted,
                escalated,
                summary,
            ),
        )
        cycle_id = cur.lastrowid

        tr0 = train_records[0]
        conn.execute(
            "INSERT INTO blind_audit_logs (cycle_id, phase, digits, e, n, c, ml_hint_summary, method_used, probes_used, recovered_m, recovered_d, vault_hash, unsealed_p, unsealed_q, unsealed_d, unsealed_m, verified_match) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                cycle_id,
                "OPEN_BOOK_TRAIN",
                digits,
                tr0["e"],
                tr0["n"],
                tr0["c"],
                f"Targets learned: q/p={tr0['q']/tr0['p']:.2f}, a_mod12={tr0['a_mod12']}, kd={tr0['kd_wrap']}",
                "open_book_fit",
                0,
                tr0["m"],
                tr0["d"],
                "OPEN (Train Phase)",
                tr0["p"],
                tr0["q"],
                tr0["d"],
                tr0["m"],
                1,
            ),
        )
        for phase_label, traces in [
            ("BLIND_PRACTICE", prac_ml["audit_traces"][:2]),
            ("BLIND_FINAL_TEST", test_ml["audit_traces"][:2]),
        ]:
            for t in traces:
                conn.execute(
                    "INSERT INTO blind_audit_logs (cycle_id, phase, digits, e, n, c, ml_hint_summary, method_used, probes_used, recovered_m, recovered_d, vault_hash, unsealed_p, unsealed_q, unsealed_d, unsealed_m, verified_match) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        cycle_id,
                        phase_label,
                        digits,
                        t["e"],
                        t["n"],
                        t["c"],
                        t["ml_hint_summary"],
                        t["method_used"],
                        t["probes_used"],
                        t["recovered_m"],
                        t["recovered_d"],
                        t["vault_hash"],
                        t["unsealed_p"],
                        t["unsealed_q"],
                        t["unsealed_d"],
                        t["unsealed_m"],
                        t["verified_match"],
                    ),
                )
        for fail in test_ml["failures"][:3]:
            conn.execute(
                "INSERT INTO failure_forensics (cycle_id, digits, e, n, c, true_p, true_q, true_ratio, pred_ratio_q50, probes_used, reason) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    cycle_id,
                    digits,
                    fail["e"],
                    fail["n"],
                    fail["c"],
                    fail["true_p"],
                    fail["true_q"],
                    fail["true_ratio"],
                    fail["pred_ratio_q50"],
                    fail["probes_used"],
                    fail["reason"],
                ),
            )

    latest_state = get_state()
    update_state(
        current_digits=next_digits,
        best_accuracy=test_ml["accuracy"],
        best_avg_probes=test_ml["avg_probes"],
        total_cycles=int(latest_state["total_cycles"]) + 1,
    )
    return next_digits, bool(used_gemini)


def build_chat_report() -> str:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    state = get_state()
    cur_digits = int(state["current_digits"])
    cap = get_stage_capacity(cur_digits)

    with get_conn() as conn:
        user_runs = conn.execute("SELECT * FROM user_decrypt_runs ORDER BY test_id DESC LIMIT 5").fetchall()
        cycles = conn.execute("SELECT * FROM cycle_runs ORDER BY cycle_id DESC LIMIT 10").fetchall()
        audits = conn.execute("SELECT * FROM blind_audit_logs ORDER BY audit_id DESC LIMIT 10").fetchall()
        hyps = conn.execute("SELECT * FROM hypothesis_ledger ORDER BY hyp_id DESC LIMIT 10").fetchall()
        fails = conn.execute("SELECT * FROM failure_forensics ORDER BY fail_id DESC LIMIT 5").fetchall()
        apis = conn.execute("SELECT * FROM api_ledger ORDER BY call_id DESC LIMIT 3").fetchall()
        tok_sum = conn.execute(
            "SELECT COALESCE(SUM(input_tokens),0) AS inp, COALESCE(SUM(thought_tokens),0) AS th, "
            "COALESCE(SUM(output_tokens),0) AS outp, COALESCE(SUM(total_tokens),0) AS tot FROM api_ledger"
        ).fetchone()

    lines = [
        "# RSA ML Evolver — Blind-Vault & Live Decryptor Chat Report",
        f"- **Verified Solver Stage:** `{cur_digits}` digits | **Interactive Decrypt Limit:** `<= {cap['max_chars']}` char(s) text OR integer `<= {cap['max_safe_m']:,}` (`n <= {cap['max_n']:,}`)",
        f"- **Stage Blind Benchmark:** `{state['best_accuracy']*100:.1f}%` accuracy | `{state['best_avg_probes']:.1f}` avg probes/key (Cap: `{PROBE_LIMIT}`)",
        f"- **Cost Ledger:** `{int(state['api_calls_made'])}` Gemini calls vs. `{int(state['api_calls_saved'])}` local **$0.00** cycles | Tokens: `{tok_sum['tot']}` (`{tok_sum['th']}` thinking)",
        "",
    ]

    if user_runs:
        lines += [
            "## 0. Interactive User Decrypt Box Results (Public-Key-Only Execution)",
            "| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Solver Method & Probes | Recovered `m` (Decoded) | Derived Private `d` | Vault Unsealed After (`d_true`, `m_true`) | Verified |",
            "|---:|---|---|---|---|---|---|---|---|",
        ]
        for u in user_runs:
            dec = f"{u['recovered_m']} (`'{u['decoded_text']}'`)" if u["decoded_text"] else f"{u['recovered_m']}"
            d_der = f"`{u['recovered_d']}`" if u["recovered_d"] else "`None (Root)`"
            if u["mode"] == "INPUT_GUARD":
                vault_after = u["ml_hint_summary"]
            elif u["unsealed_m"] is not None:
                vault_after = f"Seal `{u['vault_hash'][:8]}` -> `d={u['unsealed_d']}, m={u['unsealed_m']}`"
            else:
                vault_after = "External (`pow(m,e,n)==c`)"
            lines.append(
                f"| #{u['test_id']} | `{u['mode']}` | {u['input_desc']} | `e={u['e']}, n={u['n']}, c={u['c']}` | "
                f"`{u['method_used']}` ({u['probes_used']}p) | {dec} | {d_der} | {vault_after} | **{'PASS' if u['verified'] else 'GUARD/FAIL'}** |"
            )
        lines.append("")

    lines += [
        "## 1. Multi-Cycle Progression (Strictly Sealed Test Vault)",
        "| Cycle | Digits | Unseen Keys | ML R² | Blind Acc | ML+Math Acc | ML Lift | Probes (Blind->ML) | Gemini | Promoted | Escalated | Methods |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|:---:|---|",
    ]
    for r in cycles:
        lines.append(
            f"| #{r['cycle_id']} | {r['digits']} | {r['unique_test_n']} | {r['ml_r2']:.3f} | "
            f"{r['blind_acc']*100:.1f}% | **{r['ml_acc']*100:.1f}%** | `{r['ml_lift_acc']*100:+.1f}%` | "
            f"`{r['blind_probes']:.1f}->{r['ml_probes']:.1f}` | {'Yes' if r['used_gemini'] else 'Saved'} | "
            f"{'Yes' if r['code_promoted'] else '-'} | {'UP!' if r['escalated'] else '-'} | `{r['method_breakdown']}` |"
        )

    lines += [
        "",
        "## 2. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Practice/Test)",
        "> **Protocol Proof:** `OPEN_BOOK_TRAIN` uses `(p, q, d, m)` to train ML. In `BLIND_PRACTICE` and `BLIND_FINAL_TEST`, secrets are locked behind `vault_hash` BEFORE inference; the solver subprocess receives ONLY `(e, n, c)` and unseals the vault AFTER outputting `(recovered_m, recovered_d)`.",
        "",
        "| Cycle | Phase | Public Sent `(e, n, c)` | ML Hint (From Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run `(p*q, d_true, m_true)` | Audit |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for a in audits:
        lines.append(
            f"| #{a['cycle_id']} | `{a['phase']}` | `({a['e']}, {a['n']}, {a['c']})` | {a['ml_hint_summary']} | "
            f"`{a['method_used']}` ({a['probes_used']}p) | `m={a['recovered_m']}, d={a['recovered_d']}` | "
            f"`[{a['vault_hash'][:8]}]` `{a['unsealed_p']}*{a['unsealed_q']}, d={a['unsealed_d']}, m={a['unsealed_m']}` | "
            f"**{'OK' if a['verified_match'] else 'MISS'}** |"
        )

    lines += [
        "",
        "## 3. Verified Pattern & Hypothesis Ledger",
        "| Digits | Source | Pattern | Formula / Rule | Practice Lift | Blind Test Lift | Status |",
        "|---:|---|---|---|---:|---:|:---:|",
    ]
    for h in hyps:
        lines.append(
            f"| {h['digits']} | `{h['source']}` | {h['title']} | {h['formula_or_rule']} | "
            f"`{h['practice_gain']*100:+.1f}%` | `{h['test_gain']*100:+.1f}%` | **{'VERIFIED' if h['verified'] else 'REJECTED'}** |"
        )

    if fails:
        lines += [
            "",
            "## 4. Failure Forensics (Hardest Uncracked Keys)",
            "| Cycle | Digits | Public `(e, n, c)` | Unsealed `q/p` | ML Pred `q/p` | Probes | Stop Reason |",
            "|---:|---:|---|---:|---:|---:|---|",
        ]
        for f in fails:
            lines.append(
                f"| #{f['cycle_id']} | {f['digits']} | `({f['e']}, {f['n']}, {f['c']})` | "
                f"`{f['true_ratio']:.3f}` | `{f['pred_ratio_q50']:.3f}` | {f['probes_used']} | `{f['reason']}` |"
            )

    if apis:
        ap = apis[0]
        lines += [
            "",
            f"## 5. Latest Gemini Code Audit (Call #{ap['call_id']} — {'PROMOTED' if ap['promoted'] else 'REJECTED/SKIPPED'})",
            f"- **Rationale:** {ap['rationale']} (`{ap['total_tokens']}` tokens, `{ap['thought_tokens']}` thinking)",
        ]
        if ap["diff_text"]:
            lines += ["```diff", ap["diff_text"].strip(), "```"]

    lines += ["", "## 6. Active Solver (`src/active_solver.py`)", "```python", SOLVER_PATH.read_text().strip(), "```"]
    report_md = "\n".join(lines) + "\n"
    REPORT_PATH.write_text(report_md)

    summary_env = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_env:
        Path(summary_env).write_text(report_md)
    return report_md


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["learn_and_evolve", "decrypt_only", "learn_plus_decrypt"], default="learn_and_evolve")
    parser.add_argument("--use-gemini", action="store_true")
    parser.add_argument("--max-cycles", type=int, default=4)
    parser.add_argument("--force-digits", type=int, default=0)
    parser.add_argument("--user-message", type=str, default="")
    parser.add_argument("--user-public-bundle", type=str, default="")
    args = parser.parse_args()

    init_db()
    state = get_state()
    digits = args.force_digits if args.force_digits >= 3 else max(3, int(state["current_digits"]))

    if args.mode in ("learn_and_evolve", "learn_plus_decrypt"):
        gemini_left = 1 if args.use_gemini else 0
        start_digits = digits
        for step in range(args.max_cycles):
            prev = digits
            digits, used_api = run_single_cycle(digits, 5000 + int(state["total_cycles"]) + step, gemini_left > 0)
            if used_api:
                gemini_left -= 1
            if digits == prev and gemini_left == 0:
                break

        final_digits = int(get_state()["current_digits"])
        if final_digits != start_digits:
            tr, _, te = generate_disjoint_splits(digits=final_digits, target_unique_n=160, seed=88888)
            mods = train_open_book_models(tr)
            tv = SealedChallengeVault(te)
            th, _ = predict_hints_from_public_only(mods, tv.public_challenges)
            snap = evaluate_blind_vault(SOLVER_PATH.read_text(), tv, th, PROBE_LIMIT)
            update_state(best_accuracy=snap["accuracy"], best_avg_probes=snap["avg_probes"])

    active_digits = int(get_state()["current_digits"])
    if args.mode in ("decrypt_only", "learn_plus_decrypt") and (args.user_message.strip() or args.user_public_bundle.strip()):
        execute_user_decrypt_box(active_digits, args.user_message, args.user_public_bundle)

    sync_workflow_and_readme_capacity(active_digits)
    build_chat_report()
    print(f"Run complete! Current verified stage: {active_digits} digits.")


if __name__ == "__main__":
    main()
