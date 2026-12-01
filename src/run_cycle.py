import argparse
import difflib
import json
import math
import os
import time
from pathlib import Path

import numpy as np

from bit_codec import (
    encode_user_message,
    get_bit_capacity,
    parse_public_bundle,
    sync_workflow_and_readme_capacity,
    try_decode_base42,
)
from db import get_conn, get_state, get_top_evolved_equations, init_db, update_state
from equation_lab import (
    SealedChallengeVault,
    evaluate_blind_vault,
    evolve_public_equations,
    generate_bit_splits,
    generate_single_keypair_for_message,
    legal_prime_pairs_mod30,
    predict_hints_from_public_only,
    run_blind_subprocess,
    train_open_book_brain,
)
from gemini_evolver import propose_upgrade

SOLVER_PATH = Path("src/active_solver.py")
REPORT_PATH = Path("reports/CHAT_REPORT.md")
FULL_HISTORY_PATH = Path("reports/FULL_HISTORY.md")
PROBE_LIMIT = 128


def load_hard_replay_samples(bits: int, excluded_moduli: set[int], limit: int = 80) -> list[dict]:
    """Cross-run AI memory: replays past failed keys at this bit stage into Open-Book training."""
    replayed = []
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT DISTINCT e, n, c, true_p, true_q FROM failure_forensics WHERE bits = ? ORDER BY fail_id DESC LIMIT ?",
            (bits, limit),
        ).fetchall()

    for r in rows:
        n, e, c, p, q = int(r["n"]), int(r["e"]), int(r["c"]), int(r["true_p"]), int(r["true_q"])
        if n in excluded_moduli or p <= 2 or q <= 2 or p * q != n:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) != 1:
            continue
        d = pow(e, -1, phi)
        m = pow(c, d, n)
        _, elim_pct = legal_prime_pairs_mod30(n, e)
        replayed.append({
            "n": n, "e": e, "c": c,
            "p": min(p, q), "q": max(p, q), "phi": phi, "d": d, "m": m,
            "log_ratio": math.log(max(p, q) / min(p, q)),
            "a_mod12": ((p + q) // 2) % 12,
            "kd_wrap": (e * d - 1) // phi,
            "low_lap": 1 if (e <= 7 and (m ** e) // n < 16) else 0,
            "crossed_off_pct": elim_pct,
        })
    return replayed


def load_past_patterns(limit: int = 12) -> list[dict]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT bits, source, title, formula_or_rule, verified FROM hypothesis_ledger ORDER BY hyp_id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in reversed(rows)]


def execute_user_decrypt_box(bits: int, user_message: str, user_public_bundle: str) -> None:
    """Runs the user's custom workflow test in strict Public-Key-Only mode ($0 API credits)."""
    cap = get_bit_capacity(bits)
    try:
        print(f"[USER DECRYPT] Preparing {bits}-bit AI blind brain...", flush=True)
        train_records, _, _ = generate_bit_splits(bits=bits, target_unique_n=240, seed=777)
        models = train_open_book_brain(bits, train_records)
        solver_code = SOLVER_PATH.read_text()

        if user_public_bundle.strip():
            parsed = parse_public_bundle(user_public_bundle, bits)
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
            hint_str = (
                f"elim={h['crossed_off_pct']:.1f}%, beam_p={h['p_beam_candidates'][:3]}, "
                f"mod30={h['ranked_p_mod30'][:4]}"
            )

            with get_conn() as conn:
                conn.execute(
                    """
                    INSERT INTO user_decrypt_runs
                        (mode, bits_limit, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used,
                         probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        "EXTERNAL_PUBLIC_ONLY", bits, cap["approx_digits"],
                        f"Public bundle ({parsed['n_bits']}-bit): ({parsed['e']}, {parsed['n']}, {parsed['c']})",
                        parsed["e"], parsed["n"], parsed["c"], hint_str, out["tag"], out["probes"],
                        m_rec, decoded, d_rec, "NONE (External Key)", None, None, pub_verified,
                    ),
                )
            print(f"[USER DECRYPT] External crack -> m={m_rec} ('{decoded}'), verified={pub_verified}", flush=True)

        elif user_message.strip():
            enc = encode_user_message(user_message, bits)
            full_key = generate_single_keypair_for_message(bits=bits, m_val=enc["m"])
            vault = SealedChallengeVault([full_key])
            hints, _ = predict_hints_from_public_only(models, vault.public_challenges)
            res = evaluate_blind_vault(solver_code, vault, hints, probe_limit=PROBE_LIMIT)
            if not res["ok"] or not res["audit_traces"]:
                raise RuntimeError(f"Solver blocked: {res.get('error', 'No trace')}")
            tr = res["audit_traces"][0]
            decoded = try_decode_base42(tr["recovered_m"]) if tr["recovered_m"] else None

            with get_conn() as conn:
                conn.execute(
                    """
                    INSERT INTO user_decrypt_runs
                        (mode, bits_limit, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used,
                         probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        "USER_MESSAGE_VAULT", bits, cap["approx_digits"],
                        f"{enc['mode']}: '{enc['original']}'",
                        tr["e"], tr["n"], tr["c"], tr["ml_hint_summary"], tr["method_used"], tr["probes_used"],
                        tr["recovered_m"], decoded, tr["recovered_d"], tr["vault_hash"],
                        tr["unsealed_d"], tr["unsealed_m"], tr["verified_match"],
                    ),
                )
            print(f"[USER DECRYPT] Sealed message '{enc['original']}' -> recovered='{decoded}', verified={tr['verified_match']}", flush=True)
    except Exception as exc:
        print(f"[USER DECRYPT GUARD] {exc}", flush=True)
        with get_conn() as conn:
            conn.execute(
                """
                INSERT INTO user_decrypt_runs
                    (mode, bits_limit, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used,
                     probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    "INPUT_GUARD", bits, cap["approx_digits"],
                    user_public_bundle.strip() or user_message.strip(),
                    0, 0, 0, str(exc)[:180], "capacity_or_input_guard", 0,
                    None, None, None, "SKIPPED", None, None, 0,
                ),
            )


def run_single_cycle(bits: int, cycle_seed: int, allow_gemini: bool) -> tuple[int, bool]:
    cap = get_bit_capacity(bits)
    approx_digits = cap["approx_digits"]
    print(f"[CYCLE] === Starting {bits}-bit (~{approx_digits}d) cycle (seed={cycle_seed}) ===", flush=True)

    train_records, prac_records, test_records = generate_bit_splits(bits=bits, target_unique_n=360, seed=cycle_seed)
    held_out_n = {r["n"] for r in prac_records} | {r["n"] for r in test_records}
    replay_rows = load_hard_replay_samples(bits, held_out_n)
    if replay_rows:
        train_records = train_records + replay_rows
        print(f"[CYCLE] Replayed {len(replay_rows)} hard keys from SQLite into Open-Book training.", flush=True)

    # Out-of-the-box Genetic Equation Discovery ($0 API)
    evolved_eqs = evolve_public_equations(bits, train_records, prac_records, seed=cycle_seed)
    print(f"[GENETIC] Best equation: {evolved_eqs[0]['expression']} (val_corr={evolved_eqs[0]['test_score']})", flush=True)

    # ROOM 1 (Open Book): Learn bit-by-bit patterns + update Prime-Pair Elimination DB
    models = train_open_book_brain(bits, train_records)
    top_feats = models["top_features"]

    # ROOM 2 (Sealed Blind Vault): Strip private keys BEFORE prediction & solving
    prac_vault = SealedChallengeVault(prac_records)
    test_vault = SealedChallengeVault(test_records)
    prac_hints, _ = predict_hints_from_public_only(models, prac_vault.public_challenges)
    test_hints, test_pred_log_r = predict_hints_from_public_only(models, test_vault.public_challenges)

    y_true_r = np.array([r["log_ratio"] for r in test_records])
    ss_res = float(np.sum((y_true_r - test_pred_log_r) ** 2))
    ss_tot = float(np.sum((y_true_r - np.mean(y_true_r)) ** 2)) or 1.0
    ml_r2 = 1.0 - (ss_res / ss_tot)

    current_code = SOLVER_PATH.read_text()
    prac_blind = evaluate_blind_vault(current_code, prac_vault, None, PROBE_LIMIT)
    prac_ml = evaluate_blind_vault(current_code, prac_vault, prac_hints, PROBE_LIMIT)
    test_blind = evaluate_blind_vault(current_code, test_vault, None, PROBE_LIMIT)
    test_ml = evaluate_blind_vault(current_code, test_vault, test_hints, PROBE_LIMIT)

    print(
        f"[CYCLE] {bits}-bit -> ML R²={ml_r2:.3f} | Elim={test_ml['avg_eliminated_pct']:.1f}% | "
        f"Blind={test_blind['accuracy']*100:.1f}% ({test_blind['avg_probes']:.1f}p) -> "
        f"AI={test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p, {test_ml['keys_per_sec']} keys/s)",
        flush=True,
    )

    prac_lift = prac_ml["accuracy"] - prac_blind["accuracy"]
    test_lift = test_ml["accuracy"] - test_blind["accuracy"]
    probe_saving = test_blind["avg_probes"] - test_ml["avg_probes"]
    ml_verified = 1 if (prac_lift > 0.01 or probe_saving > 2.5) and (test_lift >= 0.0 or probe_saving > 2.5) else 0

    with get_conn() as conn:
        top_f = top_feats[0]
        conn.execute(
            """
            INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                bits, approx_digits, "python_ml",
                f"Bit-Beam + Prime Elimination (`{top_f['name']}`)",
                f"Eliminated {test_ml['avg_eliminated_pct']:.1f}% prime pairs; trained {len(train_records)} keys ({len(replay_rows)} replayed); saved {probe_saving:.1f} probes",
                prac_lift, test_lift, ml_verified,
            ),
        )

    used_gemini, promoted = 0, 0
    state = get_state()
    summary = f"AI blind test {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p, {test_ml['keys_per_sec']} k/s)"

    # Cost Guard: NEVER call Gemini if baseline failed AST validation
    if not prac_ml["ok"]:
        summary = f"Baseline AST/Sandbox error (API skipped): {prac_ml.get('error', '')[:90]}"
        print(f"[COST GUARD] {summary}", flush=True)
        update_state(api_calls_saved=int(state["api_calls_saved"]) + 1)
    elif test_ml["accuracy"] < 0.90 and allow_gemini:
        used_gemini = 1
        print(f"[GEMINI] Calling gemini-4-hydrogen (medium thinking) for {bits}-bit breakthrough...", flush=True)
        try:
            past_pats = load_past_patterns()
            proposal, tok = propose_upgrade(
                bits, current_code, prac_ml, top_feats, prac_ml["failures"], evolved_eqs, past_pats
            )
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
                summary = f"Promoted Hydrogen edit: {proposal['rationale'][:65]}"
            else:
                err = cand_prac.get("error") or f"prac={cand_prac['accuracy']*100:.1f}%, test={cand_test['accuracy']*100:.1f}%"
                summary = f"Rejected unverified edit ({err})"

            print(f"[GEMINI] Finished -> promoted={promoted}, tokens={tok['total_tokens']} ({tok['thought_tokens']} thought)", flush=True)

            with get_conn() as conn:
                conn.execute(
                    """
                    INSERT INTO api_ledger
                        (bits, digits, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, promoted, rationale, diff_text)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        bits, approx_digits, tok["model"], tok["input_tokens"], tok["thought_tokens"],
                        tok["cached_tokens"], tok["output_tokens"], tok["total_tokens"],
                        promoted, proposal["rationale"], diff_text[:4000],
                    ),
                )
                for pat in proposal.get("discovered_patterns", []):
                    conn.execute(
                        """
                        INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (bits, approx_digits, "gemini_hydrogen", pat["title"], pat["formula_or_rule"], prac_gain, test_gain, promoted),
                    )
        except Exception as exc:
            tok = getattr(exc, "token_stats", None) or {
                "model": "gemini-4-hydrogen", "input_tokens": 0, "thought_tokens": 0,
                "cached_tokens": 0, "output_tokens": 0, "total_tokens": 0,
            }
            err_msg = str(exc)[:220]
            summary = f"Kept Python solver (Gemini guard: {err_msg[:65]})"
            print(f"[GEMINI GUARD] {err_msg}", flush=True)
            with get_conn() as conn:
                conn.execute(
                    """
                    INSERT INTO api_ledger
                        (bits, digits, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, promoted, rationale, diff_text)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        bits, approx_digits, tok["model"], tok["input_tokens"], tok["thought_tokens"],
                        tok["cached_tokens"], tok["output_tokens"], tok["total_tokens"],
                        0, f"API/Parse Guard caught error: {err_msg}", "",
                    ),
                )
        update_state(api_calls_made=int(state["api_calls_made"]) + 1)
    else:
        update_state(api_calls_saved=int(state["api_calls_saved"]) + 1)

    escalated = 1 if test_ml["accuracy"] >= 0.90 else 0
    next_bits = bits + 1 if escalated else bits
    next_digits = get_bit_capacity(next_bits)["approx_digits"]
    if escalated:
        print(f"[LEVEL UP] {bits}-bit cleared >= 90%! Unlocking {next_bits}-bit RSA!", flush=True)

    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO cycle_runs
                (bits, digits, unique_test_n, ml_r2, blind_acc, ml_acc, ml_lift_acc,
                 blind_probes, ml_probes, keys_per_sec, eliminated_pct, bit_accuracy_map,
                 method_breakdown, used_gemini, code_promoted, escalated, summary)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                bits, approx_digits, len(test_records), ml_r2,
                test_blind["accuracy"], test_ml["accuracy"], test_ml["accuracy"] - test_blind["accuracy"],
                test_blind["avg_probes"], test_ml["avg_probes"], test_ml["keys_per_sec"],
                test_ml["avg_eliminated_pct"], json.dumps(test_ml["bit_accuracy_map"]),
                json.dumps(test_ml["methods"]), used_gemini, promoted, escalated, summary,
            ),
        )
        cycle_id = cur.lastrowid

        tr0 = train_records[0]
        conn.execute(
            """
            INSERT INTO blind_audit_logs
                (cycle_id, phase, bits, digits, e, n, c, ml_hint_summary, method_used, probes_used,
                 recovered_m, recovered_d, vault_hash, unsealed_p, unsealed_q, unsealed_d, unsealed_m, verified_match)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                cycle_id, "OPEN_BOOK_TRAIN", bits, approx_digits, tr0["e"], tr0["n"], tr0["c"],
                f"Learned: p%30={tr0['p']%30}, q%30={tr0['q']%30}, q/p={tr0['q']/tr0['p']:.2f}",
                "open_book_fit", 0, tr0["m"], tr0["d"], "OPEN (Train Phase)",
                tr0["p"], tr0["q"], tr0["d"], tr0["m"], 1,
            ),
        )
        for phase_label, traces in [
            ("BLIND_PRACTICE", prac_ml["audit_traces"][:2]),
            ("BLIND_FINAL_TEST", test_ml["audit_traces"][:2]),
        ]:
            for t in traces:
                conn.execute(
                    """
                    INSERT INTO blind_audit_logs
                        (cycle_id, phase, bits, digits, e, n, c, ml_hint_summary, method_used, probes_used,
                         recovered_m, recovered_d, vault_hash, unsealed_p, unsealed_q, unsealed_d, unsealed_m, verified_match)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        cycle_id, phase_label, bits, approx_digits, t["e"], t["n"], t["c"],
                        t["ml_hint_summary"], t["method_used"], t["probes_used"],
                        t["recovered_m"], t["recovered_d"], t["vault_hash"],
                        t["unsealed_p"], t["unsealed_q"], t["unsealed_d"], t["unsealed_m"], t["verified_match"],
                    ),
                )
        for fail in test_ml["failures"][:3]:
            conn.execute(
                """
                INSERT INTO failure_forensics
                    (cycle_id, bits, digits, e, n, c, true_p, true_q, true_ratio, pred_ratio_q50, probes_used, reason)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cycle_id, bits, approx_digits, fail["e"], fail["n"], fail["c"],
                    fail["true_p"], fail["true_q"], fail["true_ratio"],
                    fail["pred_ratio_q50"], fail["probes_used"], fail["reason"],
                ),
            )

    latest_state = get_state()
    update_state(
        current_bits=next_bits,
        current_digits=next_digits,
        best_accuracy=test_ml["accuracy"],
        best_avg_probes=test_ml["avg_probes"],
        best_keys_per_sec=test_ml["keys_per_sec"],
        total_cycles=int(latest_state["total_cycles"]) + 1,
    )
    return next_bits, bool(used_gemini)


def build_reports() -> str:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    state = get_state()
    cur_bits = int(state["current_bits"])
    cap = get_bit_capacity(cur_bits)

    with get_conn() as conn:
        all_user_runs = conn.execute("SELECT * FROM user_decrypt_runs ORDER BY test_id DESC").fetchall()
        all_cycles = conn.execute("SELECT * FROM cycle_runs ORDER BY cycle_id DESC").fetchall()
        elim_rows = conn.execute(
            "SELECT * FROM prime_elimination_table ORDER BY hits DESC, last_bits DESC LIMIT 10"
        ).fetchall()
        elim_total = conn.execute("SELECT COUNT(*) AS cnt, COALESCE(SUM(hits),0) AS tot FROM prime_elimination_table").fetchone()
        eq_rows = get_top_evolved_equations(8)
        audits = conn.execute("SELECT * FROM blind_audit_logs ORDER BY audit_id DESC LIMIT 10").fetchall()
        hyps = conn.execute("SELECT * FROM hypothesis_ledger ORDER BY hyp_id DESC LIMIT 12").fetchall()
        fails = conn.execute("SELECT * FROM failure_forensics ORDER BY fail_id DESC LIMIT 6").fetchall()
        apis = conn.execute("SELECT * FROM api_ledger ORDER BY call_id DESC LIMIT 3").fetchall()
        tok_sum = conn.execute(
            "SELECT COALESCE(SUM(input_tokens),0) AS inp, COALESCE(SUM(thought_tokens),0) AS th, "
            "COALESCE(SUM(output_tokens),0) AS outp, COALESCE(SUM(total_tokens),0) AS tot FROM api_ledger"
        ).fetchone()

    def render_user_table(rows):
        out = [
            "| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault Unsealed After | Verified |",
            "|---:|---|---|---|---|---|---|---|---|",
        ]
        for u in rows:
            dec = f"{u['recovered_m']} (`'{u['decoded_text']}'`)" if u["decoded_text"] else f"{u['recovered_m']}"
            d_der = f"`{u['recovered_d']}`" if u["recovered_d"] else "`None (Root)`"
            if u["mode"] == "INPUT_GUARD":
                vault_after = u["ml_hint_summary"]
            elif u["unsealed_m"] is not None:
                vault_after = f"Seal `{u['vault_hash'][:8]}` -> `d={u['unsealed_d']}, m={u['unsealed_m']}`"
            else:
                vault_after = "External (`pow(m,e,n)==c`)"
            out.append(
                f"| #{u['test_id']} | `{u['mode']}` | {u['input_desc']} | `({u['e']}, {u['n']}, {u['c']})` | "
                f"`{u['method_used']}` ({u['probes_used']}p) | {dec} | {d_der} | {vault_after} | **{'PASS' if u['verified'] else 'GUARD/FAIL'}** |"
            )
        return out

    def render_cycle_table(rows):
        out = [
            "| Cycle | Bits | Keys | ML R² | Elim % | Blind Acc | AI Acc | ML Lift | Probes | Speed | Gemini | Up? | Methods |",
            "|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|---|",
        ]
        for r in rows:
            out.append(
                f"| #{r['cycle_id']} | **{r['bits']}b** | {r['unique_test_n']} | {r['ml_r2']:.3f} | "
                f"{r['eliminated_pct']:.1f}% | {r['blind_acc']*100:.1f}% | **{r['ml_acc']*100:.1f}%** | "
                f"`{r['ml_lift_acc']*100:+.1f}%` | `{r['blind_probes']:.1f}->{r['ml_probes']:.1f}` | "
                f"`{r['keys_per_sec']:.0f} k/s` | {'Yes' if r['used_gemini'] else 'Saved'} | "
                f"{'UP!' if r['escalated'] else '-'} | `{r['method_breakdown']}` |"
            )
        return out

    latest_bit_map = all_cycles[0]["bit_accuracy_map"] if all_cycles else "{}"

    lines = [
        "# Prime Ladder v3 — Bit-by-Bit AI & Equation Discovery Report",
        f"- **Unlocked AI Stage:** **`{cur_bits}-bit` RSA** (`n <= {cap['max_n']:,}`, ~`{cap['approx_digits']}` digits) | **Interactive Decrypt Limit:** `{cap['char_note']}` OR integer `<= {cap['max_safe_m']:,}`",
        f"- **Active Stage Blind Score:** `{state['best_accuracy']*100:.1f}%` accuracy | `{state['best_avg_probes']:.1f}` avg probes (Cap: `{PROBE_LIMIT}`) | `{state['best_keys_per_sec']:.0f}` keys/sec",
        f"- **Latest Bit-by-Bit Prime Accuracy Map:** `{latest_bit_map}`",
        f"- **Permanent DB Memory (`data/rsa_lab.db`):** `{len(all_cycles)}` cycles | `{len(all_user_runs)}` user tests | `{elim_total['cnt']}` unique remainder->prime rules (`{elim_total['tot']}` observations) | Full archive: `reports/FULL_HISTORY.md`",
        f"- **Cost Optimization Ledger:** `{int(state['api_calls_made'])}` Gemini calls vs. `{int(state['api_calls_saved'])}` local **$0.00** cycles | Tokens: `{tok_sum['tot']}` (`{tok_sum['th']}` thinking)",
        "",
    ]

    if all_user_runs:
        lines += ["## 0. Interactive User Decrypt Box Results (Latest 15)"] + render_user_table(all_user_runs[:15]) + [""]

    lines += ["## 1. Bit-by-Bit Learning Progression (Latest 20 — Sealed Blind Vault)"] + render_cycle_table(all_cycles[:20])

    if elim_rows:
        lines += [
            "",
            "## 2. Reverse Remainder & Prime-Pair Elimination Table (Top 10 Learned Rules)",
            "| `n mod 30` | `e` | `Jacobi(c,n)` | Winning Prime Buckets `(p%30, q%30)` | Crossed Off % | Hits | Sample `(n, c) -> p * q` |",
            "|---:|---:|---:|---|---:|---:|---|",
        ]
        for er in elim_rows:
            lines.append(
                f"| `{er['n_mod_30']}` | `{er['e_val']}` | `{er['c_jacobi']}` | `({er['p_mod_30']}, {er['q_mod_30']})` | "
                f"{er['crossed_off_pct']:.1f}% | {er['hits']} | `({er['sample_n']}, {er['sample_c']}) -> {er['sample_p']}*{er['sample_q']}` |"
            )

    if eq_rows:
        lines += [
            "",
            "## 3. Out-of-the-Box Evolved Equations (Genetic Discovery — $0 API)",
            "| Bits | Source | Target | Discovered Public-Only Equation | Train Corr | Unseen Val Corr | Status |",
            "|---:|---|---|---|---:|---:|:---:|",
        ]
        for eq in eq_rows:
            lines.append(
                f"| {eq['bits']}b | `{eq['source']}` | `{eq['target_name']}` | `{eq['expression']}` | "
                f"{eq['train_score']:.3f} | **{eq['test_score']:.3f}** | **{'VERIFIED' if eq['verified'] else 'EXPLORED'}** |"
            )

    lines += [
        "",
        "## 4. Cryptographic Separation Audit (Open-Book Train vs. Sealed Blind Vault)",
        "| Cycle | Phase | Public Sent `(e, n, c)` | AI Hint (Public Only) | Method & Probes | Solver Output `(m, d)` | Vault Unsealed Post-Run | Audit |",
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
        "## 5. Hypothesis & Pattern Ledger (Latest 12)",
        "| Bits | Source | Pattern | Rule / Formula | Practice Lift | Blind Test Lift | Status |",
        "|---:|---|---|---|---:|---:|:---:|",
    ]
    for h in hyps:
        lines.append(
            f"| {h['bits']}b | `{h['source']}` | {h['title']} | {h['formula_or_rule']} | "
            f"`{h['practice_gain']*100:+.1f}%` | `{h['test_gain']*100:+.1f}%` | **{'VERIFIED' if h['verified'] else 'REJECTED'}** |"
        )

    if fails:
        lines += [
            "",
            "## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training)",
            "| Cycle | Bits | Public `(e, n, c)` | Unsealed `q/p` | AI Pred `q/p` | Probes | Stop Reason |",
            "|---:|---:|---|---:|---:|---:|---|",
        ]
        for f in fails:
            lines.append(
                f"| #{f['cycle_id']} | {f['bits']}b | `({f['e']}, {f['n']}, {f['c']})` | "
                f"`{f['true_ratio']:.3f}` | `{f['pred_ratio_q50']:.3f}` | {f['probes_used']} | `{f['reason']}` |"
            )

    if apis:
        ap = apis[0]
        lines += [
            "",
            f"## 7. Latest Gemini Code Audit (Call #{ap['call_id']} — {'PROMOTED' if ap['promoted'] else 'REJECTED/SKIPPED'})",
            f"- **Rationale:** {ap['rationale']} (`{ap['total_tokens']}` tokens, `{ap['thought_tokens']}` thinking)",
        ]
        if ap["diff_text"]:
            lines += ["```diff", ap["diff_text"].strip(), "```"]

    lines += ["", "## 8. Active Solver (`src/active_solver.py`)", "```python", SOLVER_PATH.read_text().strip(), "```"]
    report_md = "\n".join(lines) + "\n"
    REPORT_PATH.write_text(report_md)

    full_lines = [
        "# Prime Ladder v3 — Complete Permanent History (Never Truncated)",
        f"- Total Cycles: `{len(all_cycles)}` | Total User Decrypt Runs: `{len(all_user_runs)}` | Prime Elimination Rules: `{elim_total['cnt']}`",
        "",
        "## All Interactive User Decrypt Runs",
    ] + render_user_table(all_user_runs) + ["", "## All Learning Cycles"] + render_cycle_table(all_cycles)
    FULL_HISTORY_PATH.write_text("\n".join(full_lines) + "\n")

    summary_env = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_env:
        Path(summary_env).write_text(report_md)
    return report_md


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["learn_and_evolve", "decrypt_only", "learn_plus_decrypt"], default="learn_and_evolve")
    parser.add_argument("--use-gemini", action="store_true")
    parser.add_argument("--max-cycles", type=int, default=6)
    parser.add_argument("--time-budget-sec", type=int, default=180)
    parser.add_argument("--force-bits", type=int, default=0)
    parser.add_argument("--user-message", type=str, default="")
    parser.add_argument("--user-public-bundle", type=str, default="")
    args = parser.parse_args()

    init_db()
    state = get_state()
    bits = args.force_bits if args.force_bits >= 6 else max(6, int(state["current_bits"]))

    if args.mode in ("learn_and_evolve", "learn_plus_decrypt"):
        gemini_left = 1 if args.use_gemini else 0
        start_bits = bits
        t_start = time.monotonic()

        for step in range(args.max_cycles):
            if step > 0 and (time.monotonic() - t_start) > args.time_budget_sec:
                print(f"[LOOP] Reached {args.time_budget_sec}s time budget after {step} cycles.", flush=True)
                break
            prev = bits
            bits, used_api = run_single_cycle(bits, 5000 + int(state["total_cycles"]) + step, gemini_left > 0)
            if used_api:
                gemini_left -= 1
            if bits == prev and gemini_left == 0:
                break

        final_bits = int(get_state()["current_bits"])
        if final_bits != start_bits:
            tr, _, te = generate_bit_splits(bits=final_bits, target_unique_n=160, seed=88888)
            mods = train_open_book_brain(final_bits, tr)
            tv = SealedChallengeVault(te)
            th, _ = predict_hints_from_public_only(mods, tv.public_challenges)
            snap = evaluate_blind_vault(SOLVER_PATH.read_text(), tv, th, PROBE_LIMIT)
            update_state(
                best_accuracy=snap["accuracy"],
                best_avg_probes=snap["avg_probes"],
                best_keys_per_sec=snap["keys_per_sec"],
            )

    active_bits = int(get_state()["current_bits"])
    if args.mode in ("decrypt_only", "learn_plus_decrypt") and (args.user_message.strip() or args.user_public_bundle.strip()):
        execute_user_decrypt_box(active_bits, args.user_message, args.user_public_bundle)

    sync_workflow_and_readme_capacity(active_bits)
    build_reports()
    print(f"[DONE] Unlocked AI stage: {active_bits}-bit RSA.", flush=True)


if __name__ == "__main__":
    main()
