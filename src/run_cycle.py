import argparse
import difflib
import hashlib
import json
import math
import os
import subprocess
import re
import time
from pathlib import Path

import numpy as np
from sympy import jacobi_symbol

from algebra_sim import run_algebraic_simulations
from bit_codec import (
    encode_user_message,
    get_bit_capacity,
    sync_workflow_and_readme_capacity,
    try_decode_base42,
)
from db import (
    _ensure_columns,
    build_discovery_observation,
    export_discovery_dossier,
    get_conn,
    get_discovery_insights_for_gemini,
    get_state,
    get_top_evolved_equations,
    init_db,
    record_mod210_batch,
    record_number_discovery_batch,
    record_prime_elimination_batch,
    update_state,
)
from equation_lab import (
    SealedChallengeVault,
    evaluate_blind_vault,
    evolve_public_equations,
    generate_bit_splits,
    generate_single_keypair_for_message,
    legal_prime_pairs_mod30,
    load_strategy_functions,
    predict_hints_from_public_only,
    predict_single_key_formula_hints,
    run_blind_subprocess,
    train_open_book_brain,
    validate_code_safety,
)
from gemini_evolver import (
    FAIR_PROBE_LIMIT,
    MAX_PROJECT_BUDGET_GBP,
    MAX_RUN_BUDGET_GBP,
    PRE_CALL_BUFFER_GBP,
    estimate_cost_usd_gbp,
    propose_upgrade,
)
from prime_atlas import legal_prime_pairs_mod210, prime_to_sequence_index, safe_log_ratio
from local_evolution import (
    attach_genome_to_hints,
    auto_self_optimize,
    check_and_rollback_genome,
    discover_public_formulas,
    load_genome,
    run_local_genome_tournament,
    save_genome,
    update_bandit_telemetry,
)

SOLVER_PATH = Path("src/active_solver.py")
STRATEGY_PATH = Path("src/ml_strategies.py")
REPORT_PATH = Path("reports/CHAT_REPORT.md")
FULL_HISTORY_PATH = Path("reports/FULL_HISTORY.md")
PROBE_LIMIT = FAIR_PROBE_LIMIT
MAX_API_CALLS_PER_RUN = 2


def _init_v7_extensions() -> None:
    init_db()
    with get_conn() as conn:
        _ensure_columns(conn, "lab_state", {
            "total_spend_usd": "REAL NOT NULL DEFAULT 0.0",
            "total_spend_gbp": "REAL NOT NULL DEFAULT 0.0",
        })
        _ensure_columns(conn, "api_ledger", {
            "thinking_level": "TEXT DEFAULT 'high'",
            "cost_usd": "REAL DEFAULT 0.0",
            "cost_gbp": "REAL DEFAULT 0.0",
        })


def _backfill_historical_spend() -> None:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT call_id, model, input_tokens, thought_tokens, cached_tokens, output_tokens, total_tokens, cost_usd, cost_gbp FROM api_ledger"
        ).fetchall()
        for r in rows:
            if float(r["cost_gbp"] or 0.0) <= 0.0 and int(r["total_tokens"] or 0) > 0:
                u, g = estimate_cost_usd_gbp(
                    int(r["input_tokens"] or 0),
                    int(r["thought_tokens"] or 0),
                    int(r["cached_tokens"] or 0),
                    int(r["output_tokens"] or 0),
                    int(r["total_tokens"] or 0),
                    model=str(r["model"] or "gemini-4-hydrogen"),
                )
                conn.execute(
                    "UPDATE api_ledger SET cost_usd = ?, cost_gbp = ? WHERE call_id = ?",
                    (u, g, int(r["call_id"])),
                )
        sums = conn.execute(
            "SELECT COALESCE(SUM(cost_usd),0.0) AS u_sum, COALESCE(SUM(cost_gbp),0.0) AS g_sum FROM api_ledger"
        ).fetchone()
        state = get_state()
        if float(sums["g_sum"]) > float(state.get("total_spend_gbp", 0.0)):
            update_state(total_spend_usd=round(float(sums["u_sum"]), 6), total_spend_gbp=round(float(sums["g_sum"]), 6))


def _can_spend_gemini(run_spent_gbp: float, run_api_calls: int) -> tuple[bool, str]:
    if run_api_calls >= MAX_API_CALLS_PER_RUN:
        return False, f"per-run call limit ({MAX_API_CALLS_PER_RUN}) reached"
    state = get_state()
    proj_spent_gbp = float(state.get("total_spend_gbp", 0.0))
    proj_rem = MAX_PROJECT_BUDGET_GBP - PRE_CALL_BUFFER_GBP - proj_spent_gbp
    run_rem = MAX_RUN_BUDGET_GBP - PRE_CALL_BUFFER_GBP - run_spent_gbp
    if proj_rem <= 0.0:
        return False, f"project £{MAX_PROJECT_BUDGET_GBP:.2f} cap reached (spent £{proj_spent_gbp:.3f})"
    if run_rem <= 0.0:
        return False, f"per-run £{MAX_RUN_BUDGET_GBP:.2f} cap reached (spent £{run_spent_gbp:.3f})"
    return True, "OK"


def _pick_thinking_level(bits: int) -> str:
    """
    Uses deep `high` thinking automatically from 40-bit upward for original theory & compression
    discovery; below 40-bit starts at `medium` and escalates to `high` if a wall persists.
    """
    if bits >= 40:
        return "high"
    with get_conn() as conn:
        prior = conn.execute(
            "SELECT thinking_level FROM api_ledger WHERE bits = ? ORDER BY call_id DESC LIMIT 1",
            (bits,),
        ).fetchone()
    if prior and str(prior["thinking_level"]) == "medium":
        return "high"
    return "medium"


def _evaluate_blind_vault_with_outputs(
    code: str,
    vault: SealedChallengeVault,
    hints: list[dict] | None,
    probe_limit: int = PROBE_LIMIT,
) -> tuple[dict, list[dict]]:
    """Evaluates blind vault in one subprocess call and returns both summary metrics and per-key outputs."""
    eff_hints = hints if hints is not None else [{} for _ in vault.public_challenges]
    sub = run_blind_subprocess(code, vault.public_challenges, eff_hints, probe_limit=probe_limit)
    if not sub["ok"]:
        return (
            {
                "ok": False, "error": sub["error"], "accuracy": 0.0,
                "avg_probes": float(probe_limit), "keys_per_sec": 0.0,
                "avg_eliminated_pct": 0.0, "bit_accuracy_map": {},
                "methods": {}, "failures": [], "audit_traces": [],
            },
            [],
        )
    res = vault.verify_after_decryption(sub["outputs"], eff_hints, sub["elapsed_s"])
    return res, sub["outputs"]


def _attach_sim_priors(hints: list[dict], sim_report: dict | None) -> list[dict]:
    """Merges leak-free empirical multipliers from local algebraic simulation into public hints."""
    if not sim_report or not isinstance(sim_report, dict):
        return hints

    emp_ks = [int(k) for k in sim_report.get("empirical_lehman_top_k", []) if isinstance(k, (int, float)) and int(k) > 0]
    sq_ks = [
        int(k)
        for k in (sim_report.get("squfof_top_k") or sim_report.get("empirical_squfof_top_k") or [])
        if isinstance(k, (int, float)) and int(k) > 0
    ]
    for h in hints:
        if emp_ks:
            cur = list(h.get("lehman_multipliers", []))
            seen = set(cur)
            for k in emp_ks:
                if k not in seen:
                    cur.append(k)
                    seen.add(k)
            h["lehman_multipliers"] = cur[:24]
        if sq_ks:
            cur_sq = list(h.get("squfof_multipliers", []))
            seen_sq = set(cur_sq)
            for k in sq_ks:
                if k not in seen_sq:
                    cur_sq.append(k)
                    seen_sq.add(k)
            h["squfof_multipliers"] = cur_sq[:16]
    return hints


def _format_sim_summary(sim_report: dict | None) -> str:
    """Builds a crash-proof one-line summary of whichever metrics algebra_sim.py returned."""
    if not sim_report or not isinstance(sim_report, dict) or not sim_report.get("corpus_size"):
        return ""
    parts: list[str] = []
    skip_keys = {"corpus_size", "sample_hard_q_over_p_ratios", "number_discovery_atlas"}
    for key, val in sim_report.items():
        if key in skip_keys:
            continue
        if isinstance(val, dict):
            if "hit_rate" in val:
                rule = val.get("rule") or val.get("name") or ""
                lbl = f"{key}({rule})" if rule else key
                parts.append(f"`{lbl}`: `{float(val['hit_rate']) * 100:.1f}%`")
            elif "avg_steps" in val or "smooth_rate" in val:
                inner = ", ".join(f"{ik}={iv}" for ik, iv in list(val.items())[:3])
                parts.append(f"`{key}`: `{inner}`")
        elif isinstance(val, float) and ("rate" in key or "density" in key):
            parts.append(f"`{key}`: `{val * 100:.1f}%`")
        elif isinstance(val, list) and val and key.endswith("_k"):
            parts.append(f"`{key}`: `{val[:6]}`")
    return " | ".join(parts[:6])


def load_hard_replay_samples(bits: int, excluded_moduli: set[int], limit: int = 80) -> list[dict]:
    replayed = []
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT DISTINCT e, n, c, true_p, true_q FROM failure_forensics WHERE bits = ? ORDER BY fail_id DESC LIMIT ?",
            (bits, limit),
        ).fetchall()

    for r in rows:
        raw_vals = [str(r[k] or "").strip() for k in ("n", "e", "c", "true_p", "true_q")]
        if not all(v.isdigit() for v in raw_vals):
            continue
        n, e, c, p, q = (int(v) for v in raw_vals)
        if n in excluded_moduli or p <= 2 or q <= 2 or p * q != n:
            continue
        p, q = min(p, q), max(p, q)
        phi = (p - 1) * (q - 1)
        if math.gcd(e, phi) != 1:
            continue
        d = pow(e, -1, phi)
        m = pow(c, d, n)
        _, elim_pct = legal_prime_pairs_mod210(n, e)
        low_lap = 0
        if e <= 7 and (m.bit_length() * e) <= (n.bit_length() + 5):
            if (m ** e) // n < 16:
                low_lap = 1
        root = math.isqrt(n)
        p_seq_idx = prime_to_sequence_index(p)
        max_seq_idx = max(1, prime_to_sequence_index(root))
        p_idx_frac = math.log(p_seq_idx + 1.0) / max(1.0, math.log(max_seq_idx + 2.0))

        replayed.append({
            "n": n, "e": e, "c": c,
            "p": p, "q": q, "phi": phi, "d": d, "m": m,
            "log_ratio": safe_log_ratio(q, p),
            "p_idx_frac": min(1.0, max(0.0, p_idx_frac)),
            "a_mod12": ((p + q) // 2) % 12,
            "kd_wrap": (e * d - 1) // phi,
            "low_lap": low_lap,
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


def _parse_public_key_pair(public_key_str: str, max_bits: int) -> tuple[int, int]:
    """Accepts 'e, n', '(e, n)', 'e=65537 n=...', or 'e, n, c' cleanly."""
    parts = [p.strip() for p in re.split(r"[,;\s()=\[\]]+", public_key_str.strip()) if p.strip().isdigit()]
    if len(parts) not in (2, 3):
        raise ValueError("Public key must be 'e, n' (two integers, e.g. '65537, 8034...').")
    e, n = int(parts[0]), int(parts[1])
    if n.bit_length() > max_bits:
        raise ValueError(f"Modulus n={n} is {n.bit_length()}-bit; current unlocked stage is {max_bits}-bit.")
    if n < 15 or e < 3:
        raise ValueError("Invalid public key: require n >= 15 and e >= 3.")
    return e, n


def _resolve_expected_m(expected_str: str, n: int, e: int, c: int) -> tuple[int, str, bool]:
    """Checks expected factors `p*q`, standard UTF-8 (big/little endian), Base-42, or raw integer."""
    cleaned = expected_str.strip()
    fac_parts = [x.strip() for x in re.split(r"[*,;\s]+", cleaned) if x.strip()]
    if len(fac_parts) == 2 and all(x.isdigit() for x in fac_parts):
        p, q = int(fac_parts[0]), int(fac_parts[1])
        if p * q == n and p > 1 and q > 1:
            phi = p * (p - 1) if p == q else (p - 1) * (q - 1)
            d = pow(e, -1, phi)
            m_val = pow(c, d, n)
            return m_val, f"factors:{p}*{q}", (pow(m_val, e, n) == c)

    enc = encode_user_message(cleaned, max(6, n.bit_length()))
    m_val = enc["m"]
    if m_val < n and pow(m_val, e, n) == c:
        return m_val, f"{enc['mode']}:{enc['original']}", True

    # Also test little-endian UTF-8 and explicit Base-42 if big-endian UTF-8 did not match c
    if not cleaned.isdigit():
        m_le = int.from_bytes(cleaned.encode("utf-8"), "little")
        if 2 <= m_le < n and pow(m_le, e, n) == c:
            return m_le, f"text_utf8_le:{cleaned}", True
        try:
            enc_b42 = encode_user_message(f"B42:{cleaned}", max(6, n.bit_length()))
            if enc_b42["m"] < n and pow(enc_b42["m"], e, n) == c:
                return enc_b42["m"], f"text_base42:{enc_b42['original']}", True
        except Exception:
            pass
    return m_val, f"{enc['mode']}:{enc['original']}", False


def _learn_from_verified_decrypt(e: int, n: int, c: int, known_m: int, label: str, bits: int) -> None:
    found_p = None
    g = math.gcd(known_m, n)
    if 1 < g < n:
        found_p = g
    else:
        lim = min(math.isqrt(n), 10000)
        for cand in range(3, lim + 1, 2):
            if n % cand == 0:
                found_p = cand
                break

    if found_p is not None:
        p = min(found_p, n // found_p)
        q = max(found_p, n // found_p)
        _, elim30 = legal_prime_pairs_mod30(n, e)
        _, elim210 = legal_prime_pairs_mod210(n, e)
        c_jac = int(jacobi_symbol(c, n)) if (n & 1) == 1 else 0
        record_prime_elimination_batch([{
            "n_mod_30": n % 30, "e_val": e, "c_jacobi": c_jac,
            "p_mod_30": p % 30, "q_mod_30": q % 30,
            "sample_n": n, "sample_c": c, "sample_p": p, "sample_q": q,
            "crossed_off_pct": elim30, "last_bits": bits,
        }])
        record_mod210_batch([{
            "n_mod_210": n % 210, "e_val": e, "c_jacobi": c_jac,
            "p_mod_210": p % 210, "q_mod_210": q % 210,
            "crossed_off_pct": elim210, "last_bits": bits,
        }])

    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                bits, get_bit_capacity(bits)["approx_digits"], "user_taught",
                f"Verified Decrypt Sample ({label})",
                f"Learned from public ({e},{n},{c}) -> m={known_m}",
                0.0, 0.0, 1,
            ),
        )


def _run_decrypt_with_rescue(
    solver_code: str,
    pub_challenge: list[dict],
    hints: list[dict],
    e: int,
    n: int,
    c: int,
) -> dict:
    """
    2-Pass Interactive Blind Decryptor (keeps learn_and_evolve strictly at 2048p):
      - Pass 1: Live Hybrid Spectral-MDL Formula Shield up to 4,096 probes.
      - Pass 2 Rescue (only if Pass 1 misses): widens FB/M/2LP window up to 6,144 probes
        so even extreme hard-tail 200b-215b+ keys decrypt reliably with pow(m, e, n) == c.
    """
    decrypt_limit = max(4096, PROBE_LIMIT * 2)
    sub = run_blind_subprocess(solver_code, pub_challenge, hints, probe_limit=decrypt_limit)
    out = (
        sub["outputs"][0]
        if sub["ok"] and sub["outputs"]
        else {"m": None, "d": None, "tag": sub.get("error", "err"), "probes": decrypt_limit}
    )
    if out["m"] is not None and pow(out["m"], e, n) == c:
        return out

    print("[DECRYPT RESCUE] Pass 1 exhausted — launching Pass 2 Hard-Tail Rescue Shield (6144p)...", flush=True)
    rescue_hints = [dict(h) for h in hints]
    g = dict(rescue_hints[0].get("genome") or {})
    g["qs_fb_scale"] = round(min(1.90, float(g.get("qs_fb_scale", 1.28)) * 1.18), 2)
    g["qs_width_scale"] = round(min(2.30, float(g.get("qs_width_scale", 1.72)) * 1.28), 2)
    g["lp_mult"] = min(260, max(168, int(g.get("lp_mult", 136)) + 24))
    g["lp2_relax"] = 18
    rescue_hints[0]["genome"] = g
    rescue_limit = max(6144, PROBE_LIMIT * 3)
    sub2 = run_blind_subprocess(solver_code, pub_challenge, rescue_hints, probe_limit=rescue_limit)
    out2 = (
        sub2["outputs"][0]
        if sub2["ok"] and sub2["outputs"]
        else out
    )
    if out2["m"] is not None and pow(out2["m"], e, n) == c:
        out2["tag"] = f"{out2['tag']}_rescue"
        return out2
    return out


def _build_decrypt_hints(bits: int, pub_challenge: list[dict]) -> list[dict]:
    """
    For >=96-bit keys: skips the wasted 20s dummy GBDT fit and arms the solver directly
    with the live 3-Channel Hybrid Spectral-MDL Formula Shield (~1 ms).
    For <96-bit keys: keeps the Open-Book GBDT beam model intact.
    """
    n_target = int(pub_challenge[0]["n"])
    e_target = int(pub_challenge[0]["e"])
    if n_target.bit_length() >= 96:
        h = predict_single_key_formula_hints(n_target, e_target)
        hints = [h]
        attach_genome_to_hints(hints)
        return hints
    train_records, _, _ = generate_bit_splits(bits=bits, target_unique_n=240, seed=777)
    models = train_open_book_brain(bits, train_records, record_db=True)
    hints, _ = predict_hints_from_public_only(models, pub_challenge)
    attach_genome_to_hints(hints)
    return hints


RSA2048_AUTO_DB_PATH = Path("data/rsa2048_research_graph.db")
RSA2048_AUTO_STATS_PATH = Path("data/rsa2048_research_stats.json")


def _load_2048_auto_researcher_module():
    """Dynamically loads src/rsa2048_auto_researcher.py."""
    import importlib
    import importlib.util
    for mod_name in ("rsa2048_auto_researcher", "RSA2048_auto_researcher"):
        try:
            return importlib.import_module(mod_name)
        except Exception:
            pass
    for cand in (
        Path("src/rsa2048_auto_researcher.py"),
        Path("src/RSA2048_auto_researcher.py"),
        Path("rsa2048_auto_researcher.py"),
    ):
        if cand.exists():
            spec = importlib.util.spec_from_file_location("rsa2048_auto_researcher", str(cand))
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
    return None


def execute_research_2048_mode(time_budget_sec: int = 900, max_rounds: int = 8) -> dict:
    """
    Runs the Unified Autonomous 2048-Bit Research Brain (`src/rsa2048_auto_researcher.py`):
      - Combines Hunt + Link + Homomorphic MITM + Multi-Hop Cascade + Vandermonde-CRT 3D Rotation
      - Self-allocates compute via UCB1 Multi-Armed Bandits
      - Evolves & verifies out-of-sample mathematical laws on isolated healthy random 2048-bit norms
    """
    ar_mod = _load_2048_auto_researcher_module()
    if ar_mod is None:
        raise RuntimeError("Missing src/rsa2048_auto_researcher.py!")

    t_start = time.monotonic()
    rounds_done = 0
    last_rep: dict = {}

    for rnd in range(max(1, int(max_rounds))):
        stop_now, stop_why = _remote_stop_requested()
        if stop_now:
            print(f"[RESEARCH-2048] Remote STOP detected ({stop_why}) — saving & stopping cleanly.", flush=True)
            _write_chain_status("STOP_MANUAL")
            break
        elapsed = time.monotonic() - t_start
        if rnd > 0 and time_budget_sec > 0 and elapsed > time_budget_sec * 0.82:
            print(f"[RESEARCH-2048] Predictive checkpoint reached ({elapsed:.0f}s) after {rnd} round(s).", flush=True)
            break

        seed_r = 2048500 + int(time.time()) % 100000 + rnd * 97
        print(f"[RESEARCH-2048] Round #{rnd + 1}: running Unified Hunt+Link+Cascade+Rotation Brain (seed={seed_r})...", flush=True)
        rep = ar_mod.run_unified_2048_research_round(db_path=RSA2048_AUTO_DB_PATH, seed=seed_r, reset=False)
        last_rep = rep
        rounds_done += 1

        RSA2048_AUTO_STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
        prev = {}
        if RSA2048_AUTO_STATS_PATH.exists():
            try:
                prev = json.loads(RSA2048_AUTO_STATS_PATH.read_text(encoding="utf-8"))
            except Exception:
                prev = {}
        hist = list(prev.get("history") or [])
        hist.append(rep)
        dbt = rep.get("db_totals") or {}
        iso = rep.get("isolated_healthy_research") or {}
        payload = {
            "latest": rep,
            "total_rounds": int(prev.get("total_rounds", 0)) + 1,
            "unique_2048_moduli": int(dbt.get("unique_2048_moduli", 0)),
            "factored_2048_moduli": int(dbt.get("factored_2048_moduli", 0)),
            "total_encryptions": int(dbt.get("total_encryptions", 0)),
            "solved_encryptions": int(dbt.get("solved_encryptions", 0)),
            "discovered_links": int(dbt.get("discovered_links", 0)),
            "cofactor_shrink_factor": float(iso.get("cofactor_shrink_factor", 1.0)),
            "discovered_law": iso.get("discovered_law"),
            "history": hist[-25:],
        }
        RSA2048_AUTO_STATS_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(
            f"[RESEARCH-2048] Round #{rnd + 1} done in {rep.get('elapsed_ms', 0)} ms -> "
            f"solved={dbt.get('solved_encryptions')}/{dbt.get('total_encryptions')} | "
            f"shrink={iso.get('cofactor_shrink_factor')}x | law={iso.get('discovered_law')}",
            flush=True,
        )

    _write_chain_status("CONTINUE")
    return {"rounds": rounds_done, "latest": last_rep}

RSA2048_LINK_DB_PATH = Path("data/rsa2048_link_graph.db")
RSA2048_LINK_STATS_PATH = Path("data/rsa2048_link_stats.json")


def _load_2048_link_db_module():
    """Dynamically loads src/rsa2048_link_db.py (also accepts RSA_2048_link_db.py)."""
    import importlib
    import importlib.util
    for mod_name in ("rsa2048_link_db", "RSA_2048_link_db"):
        try:
            return importlib.import_module(mod_name)
        except Exception:
            pass
    for cand in (
        Path("src/rsa2048_link_db.py"),
        Path("src/RSA_2048_link_db.py"),
        Path("rsa2048_link_db.py"),
    ):
        if cand.exists():
            spec = importlib.util.spec_from_file_location("rsa2048_link_db", str(cand))
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
    return None


def execute_link_2048_mode(time_budget_sec: int = 900, max_rounds: int = 6) -> dict:
    """
    Runs the Persistent 2048-Bit Relational Link Knowledge Graph (data/rsa2048_link_graph.db):
      - Appends fresh healthy random 2048-bit moduli & linked encryptions across rounds
      - Executes Common-Modulus Bézout, Håstad Broadcast CRT, Franklin-Reiter,
        Known-Plaintext, Persistent Cross-Run Batch-GCD, and Degree-6 Base-m cataloging
      - Persists cumulative stats to data/rsa2048_link_stats.json
    """
    ldb_mod = _load_2048_link_db_module()
    if ldb_mod is None:
        raise RuntimeError("Missing src/rsa2048_link_db.py!")

    t_start = time.monotonic()
    last_rep: dict = {}
    rounds_done = 0

    for rnd in range(max(1, int(max_rounds))):
        stop_now, stop_why = _remote_stop_requested()
        if stop_now:
            print(f"[LINK-2048] Remote STOP detected ({stop_why}) — stopping cleanly.", flush=True)
            _write_chain_status("STOP_MANUAL")
            break
        elapsed = time.monotonic() - t_start
        if rnd > 0 and time_budget_sec > 0 and elapsed > time_budget_sec * 0.85:
            print(f"[LINK-2048] Predictive checkpoint reached ({elapsed:.0f}s) after {rnd} round(s).", flush=True)
            break

        seed_r = 2026000 + int(time.time()) % 100000 + rnd * 53
        print(f"[LINK-2048] Round #{rnd + 1}: appending healthy random 2048-bit link corpus (seed={seed_r})...", flush=True)
        try:
            rep = ldb_mod.run_healthy_2048_link_benchmark(db_path=RSA2048_LINK_DB_PATH, seed=seed_r, reset=False)
        except TypeError:
            rep = ldb_mod.run_healthy_2048_link_benchmark(db_path=RSA2048_LINK_DB_PATH, seed=seed_r)
        rep["seed"] = seed_r
        last_rep = rep
        rounds_done += 1

        RSA2048_LINK_STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
        prev = {}
        if RSA2048_LINK_STATS_PATH.exists():
            try:
                prev = json.loads(RSA2048_LINK_STATS_PATH.read_text(encoding="utf-8"))
            except Exception:
                prev = {}
        hist = list(prev.get("history") or [])
        hist.append(rep)
        dbt = rep.get("db_totals") or {}
        payload = {
            "latest": rep,
            "total_runs": int(prev.get("total_runs", 0)) + 1,
            "unique_2048_moduli": int(dbt.get("unique_2048_moduli", 0)),
            "total_encryptions": int(dbt.get("total_encryptions", 0)),
            "solved_encryptions": int(dbt.get("solved_encryptions", 0)),
            "discovered_links": int(dbt.get("discovered_links", 0)),
            "history": hist[-25:],
        }
        RSA2048_LINK_STATS_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(
            f"[LINK-2048] Round #{rnd + 1} done in {rep.get('elapsed_ms', 0)} ms -> "
            f"{rep.get('verified_by_family')} | totals={dbt}",
            flush=True,
        )

    _write_chain_status("CONTINUE")
    return {"rounds": rounds_done, "latest": last_rep}

RSA2048_STATS_PATH = Path("data/rsa2048_hunter_stats.json")


def _load_2048_hunter_module():
    """Dynamically loads src/rsa2048_hunter.py (also accepts RSA_2048_hunter.py or rsa_2048_hunter.py)."""
    import importlib
    import importlib.util
    for mod_name in ("rsa2048_hunter", "RSA_2048_hunter", "rsa_2048_hunter"):
        try:
            return importlib.import_module(mod_name)
        except Exception:
            pass
    for cand in (
        Path("src/rsa2048_hunter.py"),
        Path("src/RSA_2048_hunter.py"),
        Path("src/rsa_2048_hunter.py"),
        Path("rsa2048_hunter.py"),
        Path("RSA_2048_hunter.py"),
    ):
        if cand.exists():
            spec = importlib.util.spec_from_file_location("rsa2048_hunter", str(cand))
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                return mod
    return None


def _crack_2048_single_via_hunter(hunter_mod, e: int, n: int, c: int) -> tuple[int | None, int | None, str]:
    """Routes a single >active_bits (up to 2048-bit) public key through the structural hunter."""
    def _derive(p_val: int, tag: str):
        q_val = n // p_val
        if p_val <= 1 or q_val <= 1 or p_val * q_val != n:
            return None
        phi_v = (p_val - 1) * (q_val - 1)
        if math.gcd(e, phi_v) != 1:
            return None
        d_val = pow(e, -1, phi_v)
        m_val = pow(c, d_val, n)
        return (m_val, d_val, tag) if pow(m_val, e, n) == c else None

    if hasattr(hunter_mod, "crack_single_2048_fast"):
        return hunter_mod.crack_single_2048_fast(e, n, c)

    if hasattr(hunter_mod, "solve_low_exp_root_2048"):
        mr = hunter_mod.solve_low_exp_root_2048(e, n, c)
        if mr is not None:
            return mr, None, "low_exp_root_2048"
    if hasattr(hunter_mod, "solve_wiener_2048"):
        pr = hunter_mod.solve_wiener_2048(e, n)
        if pr > 1:
            hit = _derive(pr, "wiener_cf_2048")
            if hit:
                return hit
    if hasattr(hunter_mod, "solve_lehman_ratio_2048"):
        pr = hunter_mod.solve_lehman_ratio_2048(n)
        if pr > 1:
            hit = _derive(pr, "lehman_ratio_2048")
            if hit:
                return hit
    if hasattr(hunter_mod, "solve_pollard_pm1_2048"):
        pr = hunter_mod.solve_pollard_pm1_2048(n)
        if pr > 1:
            hit = _derive(pr, "pollard_pm1_2048")
            if hit:
                return hit
    return None, None, "unresolved_healthy_2048"


def execute_hunt_2048_mode(
    n_healthy: int = 12,
    n_per_weak: int = 6,
    time_budget_sec: int = 900,
    max_rounds: int = 10,
) -> dict:
    """
    Runs crash-safe 2048-bit synthetic corpus collection, Batch-GCD tree, ML structural triage,
    and multi-vector recovery in bounded rounds, saving cumulative stats to SQLite + JSON.
    """
    hunter = _load_2048_hunter_module()
    if hunter is None:
        raise RuntimeError("Missing src/rsa2048_hunter.py (or src/RSA_2048_hunter.py)!")

    t_start = time.monotonic()
    total_audited = 0
    total_solved = 0
    rounds_done = 0
    last_rep: dict = {}

    for rnd in range(max(1, int(max_rounds))):
        stop_now, stop_why = _remote_stop_requested()
        if stop_now:
            print(f"[HUNT-2048] Remote STOP detected ({stop_why}) — saving & stopping cleanly.", flush=True)
            _write_chain_status("STOP_MANUAL")
            break
        elapsed = time.monotonic() - t_start
        if rnd > 0 and time_budget_sec > 0 and elapsed > time_budget_sec * 0.85:
            print(f"[HUNT-2048] Predictive checkpoint reached ({elapsed:.0f}s) after {rnd} round(s).", flush=True)
            break

        seed_r = 204800 + int(time.time()) % 100000 + rnd * 37
        print(f"[HUNT-2048] Round #{rnd + 1}: collecting {n_healthy} healthy + {n_per_weak}x5 weak 2048-bit keys (seed={seed_r})...", flush=True)
        t_g0 = time.perf_counter()
        corpus = hunter.collect_2048_corpus(n_healthy=n_healthy, n_per_weak=n_per_weak, seed=seed_r)
        gen_s = round(time.perf_counter() - t_g0, 2)
        try:
            rep = hunter.run_2048_corpus_audit(corpus, persist=False)
        except TypeError:
            rep = hunter.run_2048_corpus_audit(corpus)
        rep["corpus_gen_s"] = gen_s
        rep["seed"] = seed_r
        ldb_mod = _load_2048_link_db_module()
        if ldb_mod is not None:
            try:
                ldb = ldb_mod.RSA2048LinkDB(RSA2048_LINK_DB_PATH)
                for row_k in corpus:
                    ldb.ingest_encryption(
                        int(row_k["e"]), int(row_k["n"]), int(row_k["c"]),
                        tag=str(row_k.get("family", "hunt_2048")), compute_gnfs_proj=False,
                    )
                lrep = ldb.run_all_link_engines()
                rep["link_db_totals"] = lrep.get("db_totals", {})
                rep["link_db_new"] = lrep.get("newly_solved", {})
            except Exception as l_exc:
                print(f"[LINK-DB SYNC SKIP] {l_exc}", flush=True)
        last_rep = rep
        rounds_done += 1
        total_audited += int(rep.get("total_keys", 0))
        total_solved += int(rep.get("solved_keys", 0))

        # Persist to data/rsa2048_hunter_stats.json & SQLite table rsa2048_hunter_runs
        RSA2048_STATS_PATH.parent.mkdir(parents=True, exist_ok=True)
        prev = {}
        if RSA2048_STATS_PATH.exists():
            try:
                prev = json.loads(RSA2048_STATS_PATH.read_text(encoding="utf-8"))
            except Exception:
                prev = {}
        hist = list(prev.get("history") or [])
        hist.append(rep)
        payload = {
            "latest": rep,
            "total_runs": int(prev.get("total_runs", 0)) + 1,
            "total_2048_keys_audited": int(prev.get("total_2048_keys_audited", 0)) + int(rep.get("total_keys", 0)),
            "total_2048_keys_cracked": int(prev.get("total_2048_keys_cracked", 0)) + int(rep.get("solved_keys", 0)),
            "history": hist[-25:],
        }
        RSA2048_STATS_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

        with get_conn() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS rsa2048_hunter_runs (
                    run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    total_keys INTEGER,
                    solved_keys INTEGER,
                    elapsed_s REAL,
                    by_family_json TEXT
                )
                """
            )
            conn.execute(
                "INSERT INTO rsa2048_hunter_runs (total_keys, solved_keys, elapsed_s, by_family_json) VALUES (?, ?, ?, ?)",
                (
                    int(rep.get("total_keys", 0)),
                    int(rep.get("solved_keys", 0)),
                    float(rep.get("elapsed_s", 0.0)),
                    json.dumps(rep.get("by_family", {})),
                ),
            )
        print(
            f"[HUNT-2048] Round #{rnd + 1} done in {rep.get('elapsed_s', 0)}s (gen {gen_s}s) -> "
            f"solved={rep.get('solved_keys')}/{rep.get('total_keys')} | {rep.get('by_family')}",
            flush=True,
        )

    _write_chain_status("CONTINUE")
    return {"rounds": rounds_done, "audited": total_audited, "solved": total_solved, "latest": last_rep}


def execute_decrypt_request(
    bits: int,
    public_key_input: str,
    message_input: str,
    expected_answer_input: str = "",
) -> None:
    cap = get_bit_capacity(bits)
    pub_raw = public_key_input.strip()
    msg_raw = message_input.strip()
    exp_raw = expected_answer_input.strip()

    try:
        print(f"[DECRYPT] Preparing {bits}-bit v17.0 AVX2-SIMD Auto-Ensemble Decryptor (£0.00 API)...", flush=True)
        solver_code = SOLVER_PATH.read_text()

        if pub_raw and msg_raw:
            hunter_2048 = _load_2048_hunter_module()
            max_decrypt_bits = 2048 if (hunter_2048 is not None or _load_2048_auto_researcher_module() is not None) else bits
            e, n = _parse_public_key_pair(pub_raw, max_decrypt_bits)
            c_clean = re.sub(r"[^0-9]", "", msg_raw) if msg_raw.strip().isdigit() else ""
            if not c_clean:
                raise ValueError("When providing public_key 'e, n', `message` must be ciphertext integer `c`.")
            c = int(c_clean)
            if c <= 1 or c >= n:
                raise ValueError(f"Ciphertext c={c} must satisfy 1 < c < n ({n}).")

            pub_challenge = [{"id": 0, "e": e, "n": n, "c": c}]
            ar_2048 = _load_2048_auto_researcher_module()
            if n.bit_length() > bits and (ar_2048 is not None or hunter_2048 is not None):
                t_h0 = time.perf_counter()
                m_h, d_h, tag_h = None, None, "unresolved_healthy_2048"
                if ar_2048 is not None:
                    eng_u = ar_2048.UnifiedRSA2048Researcher(RSA2048_AUTO_DB_PATH)
                    m_h, d_h, tag_h = eng_u.ingest_and_try_all_single(e, n, c, tag="decrypt_2048")
                elif hunter_2048 is not None:
                    m_h, d_h, tag_h = _crack_2048_single_via_hunter(hunter_2048, e, n, c)
                hints = [{"crossed_off_pct": 0.0, "hunter_ms": round((time.perf_counter() - t_h0) * 1000.0, 1)}]
                out = {"m": m_h, "d": d_h, "tag": tag_h, "probes": 1}
            else:
                hints = _build_decrypt_hints(bits, pub_challenge)
                out = _run_decrypt_with_rescue(solver_code, pub_challenge, hints, e, n, c)

            m_rec, d_rec = out["m"], out["d"]
            cipher_ok = (m_rec is not None) and (pow(m_rec, e, n) == c)
            decoded = try_decode_base42(m_rec) if cipher_ok and m_rec else None

            verified_flag = 1 if cipher_ok else 0
            note = "External (pow(m,e,n)==c)"
            if exp_raw:
                exp_m, exp_label, exp_cipher_ok = _resolve_expected_m(exp_raw, n, e, c)
                if not exp_cipher_ok:
                    note = f"Expected '{exp_label}' mismatch with c"
                    verified_flag = 0
                elif m_rec == exp_m:
                    _learn_from_verified_decrypt(e, n, c, exp_m, exp_label, bits)
                    note = f"Matched '{exp_label}' + Learned!"
                    verified_flag = 1
                else:
                    note = f"Expected m={exp_m} vs got {m_rec}"
                    verified_flag = 0

            h = hints[0]
            hint_str = (
                f"elim={h.get('crossed_off_pct', 0.0):.1f}%, "
                f"comp_z={float(h.get('compression_z', 0.0)):+.2f}, tail_z={float(h.get('tail_risk_z', 0.0)):+.2f}"
                if "compression_z" in h
                else f"elim={h.get('crossed_off_pct', 0.0):.1f}%, sq_k={h.get('squfof_multipliers', [])[:3]}"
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
                        "DECRYPT_PUBLIC_KEY", bits, cap["approx_digits"],
                        f"key=({e},{n}), c={c}" + (f", exp='{exp_raw}'" if exp_raw else ""),
                        str(e), str(n), str(c), hint_str, out["tag"], out["probes"],
                        str(m_rec) if m_rec is not None else None,
                        decoded,
                        str(d_rec) if d_rec is not None else None,
                        note, None, None, verified_flag,
                    ),
                )
            print(f"[DECRYPT] Result -> m={m_rec} ('{decoded}'), method={out['tag']} ({out['probes']}p), verified={verified_flag}", flush=True)

        elif msg_raw and not pub_raw:
            enc = encode_user_message(msg_raw, bits)
            full_key = generate_single_keypair_for_message(bits=bits, m_val=enc["m"])
            vault = SealedChallengeVault([full_key])
            hints = _build_decrypt_hints(bits, vault.public_challenges)
            pub0 = vault.public_challenges[0]
            out = _run_decrypt_with_rescue(solver_code, vault.public_challenges, hints, pub0["e"], pub0["n"], pub0["c"])
            res = vault.verify_after_decryption([out], hints, 1.0)
            if not res["ok"] or not res["audit_traces"]:
                raise RuntimeError(f"Solver blocked: {res.get('error', 'No trace')}")
            tr = res["audit_traces"][0]
            decoded = try_decode_base42(tr["recovered_m"], preferred_mode=enc["mode"]) if tr["recovered_m"] else None
            verified_flag = tr["verified_match"]
            vault_note = f"Seal {tr['vault_hash'][:8]} -> d={tr['unsealed_d']}, m={tr['unsealed_m']}"

            if exp_raw:
                exp_m, exp_label, _ = _resolve_expected_m(exp_raw, tr["n"], tr["e"], tr["c"])
                if tr["recovered_m"] == exp_m and verified_flag:
                    _learn_from_verified_decrypt(tr["e"], tr["n"], tr["c"], exp_m, exp_label, bits)
                    vault_note = f"Verified '{exp_label}' + Learned!"
                else:
                    verified_flag = 0
                    vault_note = f"Expected '{exp_label}' mismatch"

            with get_conn() as conn:
                conn.execute(
                    """
                    INSERT INTO user_decrypt_runs
                    (mode, bits_limit, digits_limit, input_desc, e, n, c, ml_hint_summary, method_used,
                     probes_used, recovered_m, decoded_text, recovered_d, vault_hash, unsealed_d, unsealed_m, verified)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        "DECRYPT_BLIND_VAULT", bits, cap["approx_digits"],
                        f"{enc['mode']}: '{enc['original']}'",
                        str(tr["e"]), str(tr["n"]), str(tr["c"]), tr["ml_hint_summary"], tr["method_used"], tr["probes_used"],
                        str(tr["recovered_m"]) if tr["recovered_m"] is not None else None,
                        decoded,
                        str(tr["recovered_d"]) if tr["recovered_d"] is not None else None,
                        vault_note,
                        str(tr["unsealed_d"]) if tr["unsealed_d"] is not None else None,
                        str(tr["unsealed_m"]) if tr["unsealed_m"] is not None else None,
                        verified_flag,
                    ),
                )
            print(f"[DECRYPT] Vault crack -> recovered='{decoded}', method={tr['method_used']} ({tr['probes_used']}p), verified={verified_flag}", flush=True)
        else:
            raise ValueError("Provide `message` (or both `public_key` 'e, n' and ciphertext `message` 'c').")
    except Exception as exc:
        print(f"[DECRYPT GUARD] {exc}", flush=True)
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
                    f"pub='{pub_raw}' msg='{msg_raw}'",
                    "0", "0", "0", str(exc)[:180], "input_guard", 0,
                    None, None, None, "SKIPPED", None, None, 0,
                ),
            )


def _record_optional_learn_seed(public_key_input: str, message_input: str, expected_answer_input: str, bits: int) -> None:
    if not expected_answer_input.strip():
        return
    try:
        if public_key_input.strip() and message_input.strip().isdigit():
            e, n = _parse_public_key_pair(public_key_input, max(bits, 2048))
            c = int(message_input.strip())
            exp_m, exp_label, ok = _resolve_expected_m(expected_answer_input, n, e, c)
            if ok:
                _learn_from_verified_decrypt(e, n, c, exp_m, exp_label, bits)
                print(f"[LEARN SEED] Added verified sample '{exp_label}' into DB.", flush=True)
    except Exception as exc:
        print(f"[LEARN SEED SKIP] {exc}", flush=True)


def run_single_cycle(
    bits: int,
    cycle_seed: int,
    run_spent_gbp: float,
    run_api_calls: int,
) -> tuple[int, bool, float, int, dict]:
    cap = get_bit_capacity(bits)
    approx_digits = cap["approx_digits"]
    print(f"[CYCLE] === {bits}-bit (~{approx_digits}d) v17.0 AVX2-SIMD Auto-Ensemble & Self-Optimizing cycle (seed={cycle_seed}, cap={PROBE_LIMIT}p) ===", flush=True)

    train_records, prac_records, test_records = generate_bit_splits(bits=bits, target_unique_n=360, seed=cycle_seed)
    held_out_n = {r["n"] for r in prac_records} | {r["n"] for r in test_records}
    replay_rows = load_hard_replay_samples(bits, held_out_n)
    if replay_rows:
        train_records = train_records + replay_rows
        print(f"[CYCLE] Replayed {len(replay_rows)} exact hard keys into Open-Book training.", flush=True)

    # Gate dead low-bit B1<=97 algebraic simulation to bits < 120 (saves ~15s/cycle at 200b+)
    sim_report = run_algebraic_simulations(bits, train_records, held_out_n) if bits < 120 else {}
    sim_line = _format_sim_summary(sim_report)
    if sim_line:
        print(f"[SIMBOX] {sim_report.get('corpus_size', 0)} keys -> {sim_line.replace('`', '')}", flush=True)

    evolved_eqs = evolve_public_equations(bits, train_records, prac_records, seed=cycle_seed)
    eq0 = evolved_eqs[0]
    r2_note = f", oos_R2={eq0['oos_r2']:.3f}" if "oos_r2" in eq0 else ""
    print(f"[GENETIC] Best equation: {eq0['expression']} (val_corr={eq0['test_score']}{r2_note})", flush=True)

    models = train_open_book_brain(bits, train_records, record_db=True)
    top_feats = models["top_features"]

    prac_vault = SealedChallengeVault(prac_records)
    test_vault = SealedChallengeVault(test_records)
    prac_hints, _ = predict_hints_from_public_only(models, prac_vault.public_challenges)
    test_hints, test_pred_log_r = predict_hints_from_public_only(models, test_vault.public_challenges)
    _attach_sim_priors(prac_hints, sim_report)
    _attach_sim_priors(test_hints, sim_report)
    active_genome = load_genome()
    attach_genome_to_hints(prac_hints, active_genome)
    attach_genome_to_hints(test_hints, active_genome)

    y_true_r = np.array([r["log_ratio"] for r in test_records])
    ss_res = float(np.sum((y_true_r - test_pred_log_r) ** 2))
    ss_tot = float(np.sum((y_true_r - np.mean(y_true_r)) ** 2)) or 1.0
    ml_r2 = 1.0 - (ss_res / ss_tot)

    current_solver = SOLVER_PATH.read_text()
    current_strategy = STRATEGY_PATH.read_text()

    # v16.1 1.83x Speedup: Full 72-key unseen AI test + stratified 16-key Blind baseline for >=180b!
    test_ml, test_outputs = _evaluate_blind_vault_with_outputs(current_solver, test_vault, test_hints, PROBE_LIMIT)
    if bits >= 180 and len(test_records) >= 32:
        step_b = max(1, len(test_records) // 16)
        blind_vault = SealedChallengeVault(test_records[::step_b][:16])
        test_blind = evaluate_blind_vault(current_solver, blind_vault, None, PROBE_LIMIT)
    else:
        test_blind = evaluate_blind_vault(current_solver, test_vault, None, PROBE_LIMIT)

    if bits >= 156 and test_ml["ok"] and test_ml["accuracy"] >= 0.90:
        # Full 72-key unseen blind test cleared >=90%: run lean 4-key practice audit trace
        prac_vault_fast = SealedChallengeVault(prac_records[:4])
        prac_hints_fast = prac_hints[:len(prac_vault_fast.public_challenges)]
        prac_ml = evaluate_blind_vault(current_solver, prac_vault_fast, prac_hints_fast, PROBE_LIMIT)
        prac_blind = test_blind
    else:
        prac_blind = evaluate_blind_vault(current_solver, prac_vault, None, PROBE_LIMIT)
        prac_ml = evaluate_blind_vault(current_solver, prac_vault, prac_hints, PROBE_LIMIT)

    print(
        f"[CYCLE] {bits}-bit -> ML R²={ml_r2:.3f} | Blind={test_blind['accuracy']*100:.1f}% ({test_blind['avg_probes']:.1f}p) "
        f"-> AI={test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p, {test_ml['keys_per_sec']} k/s)",
        flush=True,
    )

    prac_lift = prac_ml["accuracy"] - prac_blind["accuracy"]
    test_lift = test_ml["accuracy"] - test_blind["accuracy"]
    probe_saving = test_blind["avg_probes"] - test_ml["avg_probes"]
    ml_verified = 1 if (prac_lift > 0.01 or probe_saving > 5.0) and (test_lift >= 0.0 or probe_saving > 5.0) else 0

    with get_conn() as conn:
        top_f = top_feats[0]
        conn.execute(
            """
            INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                bits, approx_digits, "python_ml",
                f"Compression + ECM + Lucas + Atlas (`{top_f['name']}`)",
                f"Eliminated {test_ml['avg_eliminated_pct']:.1f}% Mod-210 pairs; trained {len(train_records)} keys; saved {probe_saving:.1f} probes",
                prac_lift, test_lift, ml_verified,
            ),
        )

    used_gemini, promoted = 0, 0
    state = get_state()
    summary = f"AI blind test {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p, {test_ml['keys_per_sec']} k/s)"

    if not prac_ml["ok"]:
        summary = f"Baseline AST/runtime guard: {prac_ml.get('error', '')[:80]}"
        print(f"[SOLVER GUARD] {summary}", flush=True)

    local_promoted = False
    need_proactive_evo = (bits >= 200) and (test_ml["accuracy"] >= 0.90) and (float(test_ml.get("avg_probes", 0.0)) > 1480.0)
    if prac_ml["ok"] and (test_ml["accuracy"] < 0.90 or need_proactive_evo):
        if need_proactive_evo:
            print(f"[PROACTIVE EVO] Avg probes {test_ml['avg_probes']:.1f}p > 1480p at {bits}-bit — optimizing proactively BEFORE stalling!", flush=True)
        hard_vault, hard_hints = None, None
        if replay_rows and len(replay_rows) >= 4:
            try:
                hard_vault = SealedChallengeVault(replay_rows[:24])
                hard_hints, _ = predict_hints_from_public_only(models, hard_vault.public_challenges)
                _attach_sim_priors(hard_hints, sim_report)
            except Exception:
                hard_vault, hard_hints = None, None
        print(f"[LOCAL EVO] Running £0.00 SIQS/hybrid tournament for {bits}-bit (stall={active_genome.get('stall_count', 0)})...", flush=True)
        loc_res = run_local_genome_tournament(
            current_solver, prac_vault, prac_hints, test_vault, test_hints,
            prac_ml, test_ml, evaluate_blind_vault, bits,
            discovery_insights=get_discovery_insights_for_gemini(bits),
            probe_limit=PROBE_LIMIT,
            blind_test=test_blind,
            hard_vault=hard_vault,
            hard_hints=hard_hints,
            cycle_seed=cycle_seed,
        )
        if loc_res["promoted"] and loc_res["new_test"] is not None:
            local_promoted = True
            promoted = 1
            active_genome = loc_res["new_genome"]
            prac_ml = loc_res["new_prac"]
            attach_genome_to_hints(test_hints, active_genome)
            test_ml, test_outputs = _evaluate_blind_vault_with_outputs(current_solver, test_vault, test_hints, PROBE_LIMIT)
            summary = f"Local Evo Gen#{active_genome['generation']} ({loc_res['best_label']}) -> {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p)"
            print(f"[LOCAL EVO PROMOTED] {summary}", flush=True)
            with get_conn() as conn:
                conn.execute(
                    "INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        bits, approx_digits, "python_local_evo",
                        f"Auto-Genome Gen#{active_genome['generation']}: {loc_res['best_label']}",
                        f"mode={active_genome.get('qs_mode','siqs_i192')}, fb={active_genome.get('qs_fb_scale',1.28)}, w={active_genome.get('qs_width_scale',1.72)}, lp={active_genome.get('lp_mult',136)}",
                        prac_ml["accuracy"] - prac_blind["accuracy"],
                        test_ml["accuracy"] - test_blind["accuracy"],
                        1,
                    ),
                )
        else:
            active_genome = loc_res["new_genome"]
            print(f"[LOCAL EVO] Checked {loc_res['evaluated']} mutations in {loc_res['elapsed_s']}s -> kept Gen#{active_genome['generation']} (stall={active_genome.get('stall_count', 0)}).", flush=True)

    active_genome, did_rb, rb_msg = check_and_rollback_genome(active_genome, test_ml["accuracy"], test_blind["accuracy"], bits)
    if did_rb:
        print(f"[SELF-HEAL] {rb_msg}", flush=True)
        summary = f"{summary} | {rb_msg}"

    if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):
        allowed, guard_reason = _can_spend_gemini(run_spent_gbp, run_api_calls)
        if not allowed:
            summary = f"Local Python only ({guard_reason})"
            print(f"[BUDGET GUARD] {summary}", flush=True)
            update_state(api_calls_saved=int(state["api_calls_saved"]) + 1)
        else:
            used_gemini = 1
            run_api_calls += 1
            level = _pick_thinking_level(bits)
            print(f"[GEMINI] Auto-calling gemini-4-hydrogen ({level} thinking, Optimizer vs Theorist) for {bits}-bit...", flush=True)
            try:
                past_pats = load_past_patterns()
                gemini_sim_bundle = dict(sim_report or {})
                gemini_sim_bundle["number_discovery_atlas"] = get_discovery_insights_for_gemini(bits)
                proposal, tok = propose_upgrade(
                    bits, current_solver, current_strategy, prac_ml, top_feats,
                    prac_ml["failures"], evolved_eqs, past_pats,
                    sim_report=gemini_sim_bundle, thinking_level=level,
                )
                run_spent_gbp += float(tok["cost_gbp"])

                cand_strategy = proposal.get("candidate_strategy_code")
                solver_a = proposal.get("candidate_solver_code")
                solver_b = proposal.get("alt_solver_code")

                # 1. Validate optional ML strategy upgrade
                strategy_changed = False
                eff_strategy = current_strategy
                cand_prac_hints, cand_test_hints = prac_hints, test_hints
                if cand_strategy and cand_strategy != current_strategy:
                    try:
                        load_strategy_functions(cand_strategy)
                        cand_models = train_open_book_brain(bits, train_records, strategy_code=cand_strategy, record_db=False)
                        cand_prac_hints, _ = predict_hints_from_public_only(cand_models, prac_vault.public_challenges)
                        cand_test_hints, _ = predict_hints_from_public_only(cand_models, test_vault.public_challenges)
                        _attach_sim_priors(cand_prac_hints, sim_report)
                        _attach_sim_priors(cand_test_hints, sim_report)
                        eff_strategy = cand_strategy
                        strategy_changed = True
                    except Exception as s_exc:
                        print(f"[GEMINI STRATEGY SKIPPED] {s_exc}", flush=True)

                # 2. Optimizer vs. Wildcard Theorist Head-to-Head Tournament
                raw_variants: list[tuple[str, str, str]] = []
                if solver_a:
                    raw_variants.append(("Variant-A(Optimizer)", solver_a, proposal["rationale"]))
                if solver_b and solver_b != solver_a:
                    raw_variants.append(("Variant-B(Theorist)", solver_b, proposal.get("alt_rationale") or proposal["rationale"]))
                if not raw_variants and strategy_changed:
                    raw_variants.append(("Strategy-Only", current_solver, proposal["rationale"]))

                tournament_entries = []
                reject_reasons = []
                for v_label, v_solver, v_rat in raw_variants:
                    safe, reason = validate_code_safety(v_solver)
                    if not safe:
                        reject_reasons.append(f"{v_label}: {reason}")
                        print(f"[TOURNAMENT AST REJECT] {v_label} -> {reason}", flush=True)
                        continue
                    p_eval = evaluate_blind_vault(v_solver, prac_vault, cand_prac_hints, PROBE_LIMIT)
                    if p_eval["ok"]:
                        print(
                            f"[TOURNAMENT ENTRY] {v_label} -> prac={p_eval['accuracy']*100:.1f}% ({p_eval['avg_probes']:.1f}p)",
                            flush=True,
                        )
                        tournament_entries.append((v_label, v_solver, eff_strategy, cand_prac_hints, cand_test_hints, p_eval, v_rat))
                    if strategy_changed and v_solver != current_solver:
                        p_eval_base = evaluate_blind_vault(v_solver, prac_vault, prac_hints, PROBE_LIMIT)
                        if p_eval_base["ok"]:
                            tournament_entries.append((f"{v_label}[base-ML]", v_solver, current_strategy, prac_hints, test_hints, p_eval_base, v_rat))

                audit_rationale = proposal["rationale"]
                if tournament_entries:
                    base_prac_acc = prac_ml["accuracy"] if prac_ml["ok"] else 0.0
                    base_test_acc = test_ml["accuracy"] if test_ml["ok"] else 0.0

                    tournament_entries.sort(key=lambda item: (item[5]["accuracy"], -item[5]["avg_probes"]), reverse=True)
                    win_label, win_solver, win_strategy, _, win_test_hints, cand_prac, win_rat = tournament_entries[0]
                    cand_test, cand_test_outputs = _evaluate_blind_vault_with_outputs(
                        win_solver, test_vault, win_test_hints, PROBE_LIMIT
                    )
                    audit_rationale = f"[{win_label}] {win_rat}"
                    print(
                        f"[TOURNAMENT WINNER] {win_label} -> prac={cand_prac['accuracy']*100:.1f}% ({cand_prac['avg_probes']:.1f}p), "
                        f"test={cand_test['accuracy']*100:.1f}% ({cand_test['avg_probes']:.1f}p)",
                        flush=True,
                    )

                    improves_prac = (not prac_ml["ok"]) or (
                        cand_prac["accuracy"] > prac_ml["accuracy"] + 0.01
                        or (cand_prac["accuracy"] >= prac_ml["accuracy"] and cand_prac["avg_probes"] < prac_ml["avg_probes"] * 0.90)
                    )
                    improves_test = (not test_ml["ok"]) or (
                        cand_test["accuracy"] > test_ml["accuracy"]
                        or (cand_test["accuracy"] >= test_ml["accuracy"] and cand_test["avg_probes"] < test_ml["avg_probes"] * 0.92)
                    )

                    prac_gain = cand_prac["accuracy"] - base_prac_acc
                    test_gain = cand_test["accuracy"] - base_test_acc
                    diff_chunks = []

                    if improves_prac and improves_test:
                        if win_strategy != current_strategy:
                            diff_chunks.append("".join(difflib.unified_diff(
                                current_strategy.splitlines(keepends=True), win_strategy.splitlines(keepends=True),
                                fromfile="a/src/ml_strategies.py", tofile="b/src/ml_strategies.py",
                            )))
                            STRATEGY_PATH.write_text(win_strategy)
                        if win_solver != current_solver:
                            diff_chunks.append("".join(difflib.unified_diff(
                                current_solver.splitlines(keepends=True), win_solver.splitlines(keepends=True),
                                fromfile="a/src/active_solver.py", tofile="b/src/active_solver.py",
                            )))
                            SOLVER_PATH.write_text(win_solver)
                        promoted = 1
                        prac_ml, test_ml, test_outputs = cand_prac, cand_test, cand_test_outputs
                        summary = f"Promoted {win_label} ({level}): {win_rat[:55]}"
                    else:
                        summary = (
                            f"Kept current ({win_label} [{level}] prac={cand_prac['accuracy']*100:.1f}%, "
                            f"test={cand_test['accuracy']*100:.1f}%)"
                        )
                    diff_text = "".join(diff_chunks)
                else:
                    diff_text, prac_gain, test_gain = "", 0.0, 0.0
                    rej_str = "; ".join(reject_reasons)[:90] or "No valid variant"
                    summary = f"Rejected by Path-B AST gate ({rej_str})"
                    audit_rationale = f"AST Rejected ({rej_str}) | {proposal['rationale']}"

                print(f"[GEMINI] Done ({level}) -> promoted={promoted}, cost=£{tok['cost_gbp']:.4f} (${tok['cost_usd']:.4f})", flush=True)

                with get_conn() as conn:
                    conn.execute(
                        """
                        INSERT INTO api_ledger
                        (bits, digits, model, thinking_level, input_tokens, thought_tokens, cached_tokens,
                         output_tokens, total_tokens, cost_usd, cost_gbp, promoted, rationale, diff_text)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            bits, approx_digits, tok["model"], level, tok["input_tokens"], tok["thought_tokens"],
                            tok["cached_tokens"], tok["output_tokens"], tok["total_tokens"],
                            tok["cost_usd"], tok["cost_gbp"], promoted, audit_rationale[:1200], diff_text[:4000],
                        ),
                    )
                    for pat in proposal.get("discovered_patterns", []):
                        if isinstance(pat, dict) and pat.get("title") and pat.get("formula_or_rule"):
                            conn.execute(
                                """
                                INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified)
                                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                                """,
                                (bits, approx_digits, "gemini_hydrogen", str(pat["title"]), str(pat["formula_or_rule"]), prac_gain, test_gain, promoted),
                            )
            except Exception as exc:
                tok = getattr(exc, "token_stats", None) or {
                    "model": "gemini-4-hydrogen", "thinking_level": level, "input_tokens": 0,
                    "thought_tokens": 0, "cached_tokens": 0, "output_tokens": 0, "total_tokens": 0,
                    "cost_usd": 0.0, "cost_gbp": 0.0,
                }
                run_spent_gbp += float(tok.get("cost_gbp", 0.0))
                err_msg = str(exc)[:220]
                summary = f"Kept Python ({level} guard: {err_msg[:55]})"
                print(f"[GEMINI GUARD] {err_msg}", flush=True)
                with get_conn() as conn:
                    conn.execute(
                        """
                        INSERT INTO api_ledger
                        (bits, digits, model, thinking_level, input_tokens, thought_tokens, cached_tokens,
                         output_tokens, total_tokens, cost_usd, cost_gbp, promoted, rationale, diff_text)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            bits, approx_digits, tok["model"], tok.get("thinking_level", level),
                            tok["input_tokens"], tok["thought_tokens"], tok["cached_tokens"],
                            tok["output_tokens"], tok["total_tokens"], tok.get("cost_usd", 0.0),
                            tok.get("cost_gbp", 0.0), 0, f"Guard caught: {err_msg}", "",
                        ),
                    )

            cur_st = get_state()
            update_state(
                api_calls_made=int(cur_st["api_calls_made"]) + 1,
                total_spend_usd=round(float(cur_st.get("total_spend_usd", 0.0)) + float(tok.get("cost_usd", 0.0)), 6),
                total_spend_gbp=round(float(cur_st.get("total_spend_gbp", 0.0)) + float(tok.get("cost_gbp", 0.0)), 6),
            )
    else:
        update_state(api_calls_saved=int(state["api_calls_saved"]) + 1)

    escalated = 1 if test_ml["accuracy"] >= 0.90 else 0
    next_bits = bits + 1 if escalated else bits
    next_digits = get_bit_capacity(next_bits)["approx_digits"]
    if escalated:
        print(f"[LEVEL UP] {bits}-bit cleared >= 90% honestly! Advancing to {next_bits}-bit RSA!", flush=True)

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
                cycle_id, "OPEN_BOOK_TRAIN", bits, approx_digits, str(tr0["e"]), str(tr0["n"]), str(tr0["c"]),
                f"Learned: p%210={tr0['p']%210}, q%210={tr0['q']%210}, ln(q/p)={tr0['log_ratio']:.2f}",
                "open_book_fit", 0, str(tr0["m"]), str(tr0["d"]), "OPEN (Train Phase)",
                str(tr0["p"]), str(tr0["q"]), str(tr0["d"]), str(tr0["m"]), 1,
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
                        cycle_id, phase_label, bits, approx_digits, str(t["e"]), str(t["n"]), str(t["c"]),
                        t["ml_hint_summary"], t["method_used"], t["probes_used"],
                        str(t["recovered_m"]) if t["recovered_m"] is not None else None,
                        str(t["recovered_d"]) if t["recovered_d"] is not None else None,
                        t["vault_hash"],
                        str(t["unsealed_p"]), str(t["unsealed_q"]), str(t["unsealed_d"]), str(t["unsealed_m"]),
                        t["verified_match"],
                    ),
                )
        for fail in test_ml["failures"][:5]:
            conn.execute(
                """
                INSERT INTO failure_forensics
                (cycle_id, bits, digits, e, n, c, true_p, true_q, true_ratio, pred_ratio_q50, probes_used, reason)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cycle_id, bits, approx_digits, str(fail["e"]), str(fail["n"]), str(fail["c"]),
                    str(fail["true_p"]), str(fail["true_q"]), fail["true_ratio"],
                    fail["pred_ratio_q50"], fail["probes_used"], fail["reason"],
                ),
            )

    # Record ALL exact unseen blind test keys into the permanent Number Discovery Atlas
    if test_outputs and len(test_outputs) == len(test_records):
        atlas_batch = []
        for rec, out_row in zip(test_records, test_outputs):
            m_rec, d_rec = out_row["m"], out_row["d"]
            ok_sol = (
                m_rec is not None
                and pow(m_rec, rec["e"], rec["n"]) == rec["c"]
                and m_rec == rec["m"]
                and (d_rec is None or d_rec == rec["d"])
            )
            atlas_batch.append(
                build_discovery_observation(
                    cycle_id=int(cycle_id),
                    bits=bits,
                    outcome="SOLVED" if ok_sol else "FAILED",
                    method_used=str(out_row["tag"]),
                    probes_used=int(out_row["probes"]),
                    e=rec["e"], n=rec["n"], c=rec["c"], p=rec["p"], q=rec["q"],
                )
            )
        record_number_discovery_batch(atlas_batch)
        norm_outs = [{"m": o.get("m"), "method": o.get("tag") or o.get("method"), "probes": o.get("probes")} for o in test_outputs]
        update_bandit_telemetry(active_genome, norm_outs, test_ml.get("methods"), bits=bits)
        with get_conn() as conn:
            recent_atlas = [dict(r) for r in conn.execute("SELECT * FROM number_discovery_atlas ORDER BY obs_id DESC LIMIT 1000").fetchall()]
        recent_atlas.reverse()
        f_hits = discover_public_formulas(recent_atlas, seed=cycle_seed)
        if f_hits:
            active_genome["formula_findings"] = f_hits
        opt_snap = auto_self_optimize(active_genome, recent_atlas, bits, norm_outs)
        print(
            f"[AUTOLOOP v17.0] N={opt_snap['n_pure']} pure | r_inv={opt_snap['r_inv']:+.3f} | "
            f"m8_gap={opt_snap['gap_m8']:+.1f}p | P90={opt_snap['p90']:.0f}p / max={opt_snap['max_p']:.0f}p -> {opt_snap['actions']}",
            flush=True,
        )
        print(f"[DISCOVERY ATLAS] Cataloged {len(atlas_batch)} exact {bits}-bit numbers & shadows into SQLite.", flush=True)

    latest_state = get_state()
    update_state(
        current_bits=next_bits,
        current_digits=next_digits,
        best_accuracy=test_ml["accuracy"],
        best_avg_probes=test_ml["avg_probes"],
        best_keys_per_sec=test_ml["keys_per_sec"],
        total_cycles=int(latest_state["total_cycles"]) + 1,
    )
    return next_bits, bool(used_gemini or local_promoted), run_spent_gbp, run_api_calls, sim_report


def build_reports(run_spent_gbp: float = 0.0, latest_sim: dict | None = None) -> str:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    export_discovery_dossier()
    state = get_state()
    cur_bits = int(state["current_bits"])
    cap = get_bit_capacity(cur_bits)

    proj_gbp = float(state.get("total_spend_gbp", 0.0))
    proj_usd = float(state.get("total_spend_usd", 0.0))
    proj_rem = max(0.0, MAX_PROJECT_BUDGET_GBP - proj_gbp)
    run_rem = max(0.0, MAX_RUN_BUDGET_GBP - run_spent_gbp)

    with get_conn() as conn:
        all_user_runs = conn.execute("SELECT * FROM user_decrypt_runs ORDER BY test_id DESC").fetchall()
        all_cycles = conn.execute("SELECT * FROM cycle_runs ORDER BY cycle_id DESC").fetchall()
        elim_rows = conn.execute(
            "SELECT * FROM prime_elimination_table ORDER BY hits DESC, last_bits DESC LIMIT 10"
        ).fetchall()
        elim_total = conn.execute("SELECT COUNT(*) AS cnt, COALESCE(SUM(hits),0) AS tot FROM prime_elimination_table").fetchone()
        atlas210_total = conn.execute("SELECT COUNT(*) AS cnt, COALESCE(SUM(hits),0) AS tot FROM prime_atlas_mod210").fetchone()
        disc_total = conn.execute("SELECT COUNT(*) AS cnt FROM number_discovery_atlas").fetchone()
        eq_rows = get_top_evolved_equations(10)
        audits = conn.execute("SELECT * FROM blind_audit_logs ORDER BY audit_id DESC LIMIT 10").fetchall()
        hyps = conn.execute("SELECT * FROM hypothesis_ledger ORDER BY hyp_id DESC LIMIT 12").fetchall()
        fails = conn.execute("SELECT * FROM failure_forensics ORDER BY fail_id DESC LIMIT 6").fetchall()
        apis = conn.execute("SELECT * FROM api_ledger ORDER BY call_id DESC LIMIT 5").fetchall()
        tok_sum = conn.execute(
            "SELECT COALESCE(SUM(input_tokens),0) AS inp, COALESCE(SUM(thought_tokens),0) AS th, "
            "COALESCE(SUM(output_tokens),0) AS outp, COALESCE(SUM(total_tokens),0) AS tot FROM api_ledger"
        ).fetchone()

    def render_user_table(rows):
        out = [
            "| Test | Mode | User Input | Public Key `(e, n)` & Cipher `c` | Method & Probes | Recovered `m` (Decoded) | Derived `d` | Vault / Status | Verified |",
            "|---:|---|---|---|---|---|---|---|---|",
        ]
        for u in rows:
            dec = f"{u['recovered_m']} (`'{u['decoded_text']}'`)" if u["decoded_text"] else f"{u['recovered_m']}"
            d_der = f"`{u['recovered_d']}`" if u["recovered_d"] else "`None (Root)`"
            if u["mode"] == "INPUT_GUARD":
                vault_after = u["ml_hint_summary"]
            elif u["unsealed_m"] is not None:
                vault_after = u["vault_hash"] or f"Seal `{str(u['vault_hash'])[:8]}` -> `d={u['unsealed_d']}, m={u['unsealed_m']}`"
            else:
                vault_after = u["vault_hash"] or "External (`pow(m,e,n)==c`)"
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
        "# Prime Ladder v17.0 (Path B) — Autonomous Self-Optimizing ML, AVX2-SIMD & 4M Runway Report",
        f"- **Unlocked AI Stage:** **`{cur_bits}-bit` RSA** (`n <= {cap['max_n']:,}`, ~`{cap['approx_digits']}` digits) | **Interactive Decrypt Limit:** `{cap['char_note']}` OR integer `<= {cap['max_safe_m']:,}`",
        f"- **Active Stage Blind Score:** `{state['best_accuracy']*100:.1f}%` accuracy | `{state['best_avg_probes']:.1f}` avg fair probes (Cap: `{PROBE_LIMIT}`, anti-unroll & anti-primorial enforced) | `{state['best_keys_per_sec']:.1f}` keys/sec",
        f"- **Latest Bit-by-Bit Prime Accuracy Map:** `{latest_bit_map}`",
        f"- **Open Cost & Budget Ledger:** This run: **`£{run_spent_gbp:.4f}`** (cap `£{MAX_RUN_BUDGET_GBP:.2f}`, rem `£{run_rem:.2f}`) | Lifetime: **`£{proj_gbp:.4f}` / `${proj_usd:.4f}`** (cap `£{MAX_PROJECT_BUDGET_GBP:.2f}`, rem `£{proj_rem:.2f}`) | `{int(state['api_calls_made'])}` API calls vs `{int(state['api_calls_saved'])}` £0.00 local cycles | Tokens: `{tok_sum['tot']}` (`{tok_sum['th']}` thinking)",
        f"- **Permanent DB Memory (`data/rsa_lab.db`):** `{len(all_cycles)}` cycles | `{len(all_user_runs)}` user tests | `{disc_total['cnt']}` exact keys in Number Discovery Atlas (`reports/DISCOVERY_DOSSIER.md` + `reports/number_discovery_atlas.csv`) | `{atlas210_total['cnt']}` Mod-210 wheel rules (`{atlas210_total['tot']}` hits) | Full archive: `reports/FULL_HISTORY.md`",
    ]
    sim_line = _format_sim_summary(latest_sim)
    if sim_line:
        lines.append(f"- **Latest £0.00 Compression & Algebraic Simulation (`{latest_sim['corpus_size']}` hard keys):** {sim_line}")
    g_live = load_genome()
    lines.append(
        f"- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#{g_live.get('generation', 0)}` "
        f"| mode=`{g_live.get('qs_mode', 'siqs_i192')}` "
        f"| `fb={g_live.get('fb_anchor', 10665.7):.0f}*e^({g_live.get('fb_slope', 0.03672):.5f}*db)*{g_live.get('qs_fb_scale', 1.28):.2f}` "
        f"| `M={g_live.get('m_anchor', 29454.6):.0f}*e^({g_live.get('m_slope', 0.03781):.5f}*db)*{g_live.get('qs_width_scale', 1.72):.2f}` "
        f"| `lp={g_live.get('lp_mult', 136)}` | `r2={g_live.get('lp2_relax', 16)}` | `tb={g_live.get('thresh_bias', 2)}` "
        f"| `fm={g_live.get('formula_m_gain', 0.24):.2f}` | `tr={g_live.get('tail_rescue_gain', 0.30):.2f}` | `bg={g_live.get('blindspot_gain', 0.09):.2f}`"
    )
    aef = g_live.get("active_evolved_formula")
    if isinstance(aef, dict) and aef.get("expression"):
        ew = aef.get("ensemble_weights") or {}
        ew_str = f" [weights sym={ew.get('sym',1.0):.2f}/ridge={ew.get('ridge',0.0):.2f}/stumps={ew.get('stumps',0.0):.2f}]" if ew else ""
        lines.append(
            f"- **Active v17.0 Auto-Ensemble ML Brain (`data/evolved_formula.json`):** "
            f"`effort={aef.get('expression')}` (**OOS R²=`{aef.get('oos_r2', 0.0):.3f}`**{ew_str}) | "
            f"`tail={aef.get('tail_expression', 'none')}` (`r={aef.get('tail_val_r', 0.0):.3f}`) | "
            f"`blind={aef.get('blindspot_expression', 'none')}` (`r={aef.get('blindspot_val_r', 0.0):.3f}`)"
        )
    alog = g_live.get("autoloop_log") or []
    if alog:
        al = alog[-1]
        lines.append(
            f"- **v17.0 Closed-Loop Self-Optimizer (Latest `{al.get('bits', cur_bits)}b`):** "
            f"`r_inv={float(al.get('r_inv', 0.0)):+.3f}` | `n%8 gap={float(al.get('gap_m8', 0.0)):+.1f}p` | "
            f"`P90={float(al.get('p90', 0.0)):.0f}p / max={float(al.get('max_p', 0.0)):.0f}p` | "
            f"`nt={g_live.get('neg_trim_scale', 0.14):.2f}`, `n37={g_live.get('m8_n37_boost', 0.06):.2f}` -> `{al.get('actions', 'ok')}`"
        )
    if RSA2048_AUTO_STATS_PATH.exists():
        try:
            ar_s = json.loads(RSA2048_AUTO_STATS_PATH.read_text(encoding="utf-8"))
            lat_ar = ar_s.get("latest") or {}
            dbt_ar = lat_ar.get("db_totals") or {}
            iso_ar = lat_ar.get("isolated_healthy_research") or {}
            law_ar = iso_ar.get("discovered_law") or {}
            if dbt_ar:
                lines.append(
                    f"- **Unified 2048-Bit Deep Research Graph (`data/rsa2048_research_graph.db`):** "
                    f"`{dbt_ar.get('solved_encryptions', 0)}/{dbt_ar.get('total_encryptions', 0)}` encryptions solved across "
                    f"`{dbt_ar.get('unique_2048_moduli', 0)}` unique 2048b moduli (`{dbt_ar.get('discovered_links', 0)}` graph links) | "
                    f"Isolated 2048b Vandermonde-CRT Rotation: **`{iso_ar.get('cofactor_shrink_factor', 1.0)}x`** smaller cofactors "
                    f"(`{iso_ar.get('avg_naive_bits_stripped', 0):.1f}b -> {iso_ar.get('avg_rot_bits_stripped', 0):.1f}b` stripped)"
                )
            if law_ar.get("formula"):
                lines.append(
                    f"- **Autonomous 2048-Bit Norm-Shrinkage Law (OOS R²=`{law_ar.get('oos_r2', 0.0):.3f}`, N=`{law_ar.get('n_samples', 0)}`):** "
                    f"`{law_ar.get('formula')}`"
                )
        except Exception:
            pass
    if RSA2048_LINK_STATS_PATH.exists():
        try:
            lk = json.loads(RSA2048_LINK_STATS_PATH.read_text(encoding="utf-8"))
            lat_lk = lk.get("latest") or {}
            dbt = lat_lk.get("db_totals") or {}
            if dbt:
                lines.append(
                    f"- **2048-Bit Relational Link DB (`data/rsa2048_link_graph.db`):** "
                    f"`{dbt.get('unique_2048_moduli', 0)}` unique 2048b moduli | "
                    f"`{dbt.get('solved_encryptions', 0)}/{dbt.get('total_encryptions', 0)}` encryptions solved via `{dbt.get('discovered_links', 0)}` links | "
                    f"`{lat_lk.get('verified_by_family', {})}`"
                )
        except Exception:
            pass
    if RSA2048_STATS_PATH.exists():
        try:
            h2048 = json.loads(RSA2048_STATS_PATH.read_text(encoding="utf-8"))
            lat2048 = h2048.get("latest") or {}
            if lat2048:
                lines.append(
                    f"- **2048-Bit Structural Hunter (`data/rsa2048_hunter_stats.json`):** "
                    f"Latest `{lat2048.get('solved_keys', 0)}/{lat2048.get('total_keys', 0)}` cracked in `{lat2048.get('elapsed_s', 0)}s` | "
                    f"Cumulative `{h2048.get('total_2048_keys_cracked', 0)}/{h2048.get('total_2048_keys_audited', 0)}` across `{h2048.get('total_runs', 0)}` runs | "
                    f"`{lat2048.get('by_family', {})}`"
                )
        except Exception:
            pass
    lines.append("")

    if all_user_runs:
        lines += ["## 0. Interactive Decrypt Box Results (Latest 15)"] + render_user_table(all_user_runs[:15]) + [""]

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
            "## 3. Evolved Equations & Simulated Compression Formulas (£0.00 Local Discovery)",
            "| Bits | Source | Target / Loop Family | Discovered Public Formula | Train / Sim Score | Unseen Val Score | Status |",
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
            f"`[{str(a['vault_hash'])[:8]}]` `{a['unsealed_p']}*{a['unsealed_q']}, d={a['unsealed_d']}, m={a['unsealed_m']}` | "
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
            "## 6. Failure Forensics (Replayed Into Next Cycle's Open-Book Training & Simulator)",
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
        lvl = ap["thinking_level"] if "thinking_level" in ap.keys() else "high"
        c_gbp = float(ap["cost_gbp"] or 0.0) if "cost_gbp" in ap.keys() else 0.0
        lines += [
            "",
            f"## 7. Latest Gemini Tournament Self-Edit Audit (Call #{ap['call_id']} [{lvl}] — {'PROMOTED' if ap['promoted'] else 'KEPT CURRENT'})",
            f"- **Rationale & Cost:** {ap['rationale']} (`{ap['total_tokens']}` tokens, `{ap['thought_tokens']}` thinking, **`£{c_gbp:.4f}`**)",
        ]
        if ap["diff_text"]:
            lines += ["```diff", ap["diff_text"].strip(), "```"]

    lines += ["", "## 8. Active Solver (`src/active_solver.py`)", "```python", SOLVER_PATH.read_text().strip(), "```"]
    report_md = "\n".join(lines) + "\n"
    REPORT_PATH.write_text(report_md)

    full_lines = [
        "# Prime Ladder v17.0 — Complete Permanent History (Never Truncated)",
        f"- Total Cycles: `{len(all_cycles)}` | Total Decrypt Runs: `{len(all_user_runs)}` | Discovery Atlas Keys: `{disc_total['cnt']}` | Lifetime Spend: `£{proj_gbp:.4f}` / `£{MAX_PROJECT_BUDGET_GBP:.2f}`",
        "",
        "## All Interactive Decrypt Runs",
    ] + render_user_table(all_user_runs) + ["", "## All Learning Cycles"] + render_cycle_table(all_cycles)
    FULL_HISTORY_PATH.write_text("\n".join(full_lines) + "\n")

    summary_env = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_env:
        Path(summary_env).write_text(report_md)
    return report_md


def _remote_stop_requested() -> tuple[bool, str]:
    """Checks local files AND live origin/main for STOP / STOP.txt or CONTROL.txt == STOP."""
    for fname in ("STOP", "STOP.txt"):
        if Path(fname).exists():
            return True, f"local file '{fname}' detected"
    ctrl_local = Path("CONTROL.txt")
    if ctrl_local.exists():
        try:
            txt = ctrl_local.read_text(encoding="utf-8", errors="ignore").strip().upper()
            if txt.startswith("STOP") or txt.startswith("PAUSE") or txt.startswith("HALT"):
                return True, f"local CONTROL.txt='{txt.splitlines()[0][:24]}'"
        except Exception:
            pass
    try:
        subprocess.run(
            ["git", "fetch", "origin", "main", "--depth=1"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10, check=False,
        )
        ls = subprocess.run(
            ["git", "ls-tree", "--name-only", "origin/main"],
            capture_output=True, text=True, timeout=5, check=False,
        )
        if ls.returncode == 0:
            names = {ln.strip() for ln in ls.stdout.splitlines()}
            if "STOP" in names or "STOP.txt" in names:
                return True, "remote STOP file pushed to origin/main"
            if "CONTROL.txt" in names:
                sh = subprocess.run(
                    ["git", "show", "origin/main:CONTROL.txt"],
                    capture_output=True, text=True, timeout=5, check=False,
                )
                if sh.returncode == 0:
                    rtxt = sh.stdout.strip().upper()
                    if rtxt.startswith("STOP") or rtxt.startswith("PAUSE") or rtxt.startswith("HALT"):
                        return True, f"remote CONTROL.txt='{rtxt.splitlines()[0][:24]}'"
    except Exception:
        pass
    return False, ""


FAIL_STREAK_PATH = Path("data/fail_streak.json")


def _solver_code_fingerprint() -> str:
    h = hashlib.sha256()
    for p in (SOLVER_PATH, Path("src/probe_budget.py"), Path("src/equation_lab.py")):
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()[:12]


def _load_fail_streak(bits: int, max_fail_streak: int) -> int:
    """Carries over consecutive misses across chained workers; auto-resets on bit advance, code upgrade, or post-stop restart."""
    if not FAIL_STREAK_PATH.exists():
        return 0
    try:
        data = json.loads(FAIL_STREAK_PATH.read_text(encoding="utf-8"))
        saved_bits = int(data.get("bits", -1))
        saved_streak = int(data.get("streak", 0))
        saved_hash = str(data.get("code_hash", ""))
        if saved_bits == bits and saved_hash == _solver_code_fingerprint() and 0 < saved_streak < max_fail_streak:
            return saved_streak
    except Exception:
        pass
    return 0


def _save_fail_streak(bits: int, streak: int) -> None:
    FAIL_STREAK_PATH.parent.mkdir(parents=True, exist_ok=True)
    FAIL_STREAK_PATH.write_text(
        json.dumps({"bits": int(bits), "streak": int(streak), "code_hash": _solver_code_fingerprint()}, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_chain_status(status: str) -> None:
    p = Path("data/auto_chain_status.txt")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(status.strip() + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["learn_and_evolve", "unified_all", "research_2048", "decrypt", "hunt_2048", "link_2048"], default="learn_and_evolve")
    parser.add_argument("--healthy-2048", type=int, default=10)
    parser.add_argument("--per-weak-2048", type=int, default=6)
    parser.add_argument("--max-cycles", type=int, default=6)
    parser.add_argument("--time-budget-sec", type=int, default=180)
    parser.add_argument("--public-key", type=str, default="")
    parser.add_argument("--message", type=str, default="")
    parser.add_argument("--expected-answer", type=str, default="")
    args = parser.parse_args()

    _init_v7_extensions()
    _backfill_historical_spend()

    state = get_state()
    bits = max(6, int(state["current_bits"]))
    run_spent_gbp = 0.0
    run_api_calls = 0
    latest_sim: dict | None = None

    if args.mode in ("learn_and_evolve", "unified_all"):
        _record_optional_learn_seed(args.public_key, args.message, args.expected_answer, bits)
        t_start = time.monotonic()
        max_fail_streak = max(1, int(os.getenv("MAX_FAIL_STREAK", "3")))
        no_progress_steps = _load_fail_streak(bits, max_fail_streak)
        if no_progress_steps > 0:
            print(f"[FAIL-SAFE] Resuming carried fail streak ({no_progress_steps}/{max_fail_streak} misses at {bits}-bit).", flush=True)
        chain_status = "CONTINUE"
        for step in range(args.max_cycles):
            stop_now, stop_why = _remote_stop_requested()
            if stop_now:
                print(f"[CONTROL] Remote STOP triggered ({stop_why}) — saving progress & stopping cleanly.", flush=True)
                chain_status = "STOP_MANUAL"
                break
            elapsed_s = time.monotonic() - t_start
            avg_cycle_s = elapsed_s / max(1, step)
            eff_siqs_budget = int(args.time_budget_sec * 0.75) if args.mode == 'unified_all' else args.time_budget_sec
            if step > 0 and eff_siqs_budget > 0 and (
                elapsed_s > eff_siqs_budget or (elapsed_s + avg_cycle_s) > eff_siqs_budget * 1.15
            ):
                print(
                    f"[CHECKPOINT] Reached predictive save-checkpoint ({elapsed_s:.0f}s elapsed, est next +{avg_cycle_s:.0f}s) "
                    f"after {step} cycles — committing cleanly before runner timeout.",
                    flush=True,
                )
                chain_status = "CONTINUE"
                break
            prev = bits
            bits, used_api, run_spent_gbp, run_api_calls, latest_sim = run_single_cycle(
                bits, 7000 + int(get_state()["total_cycles"]) * 13 + step * 3, run_spent_gbp, run_api_calls
            )
            if bits == prev and not used_api:
                no_progress_steps += 1
                _save_fail_streak(bits, no_progress_steps)
                print(f"[FAIL-SAFE] Below 90% without promotion ({no_progress_steps}/{max_fail_streak} consecutive misses at {bits}-bit).", flush=True)
                if no_progress_steps >= max_fail_streak:
                    print(f"[FAIL-SAFE] Hit {max_fail_streak} consecutive misses at {bits}-bit — auto-stopping cleanly.", flush=True)
                    chain_status = "STOP_STALLED"
                    break
            else:
                no_progress_steps = 0
                _save_fail_streak(bits, 0)
        _write_chain_status(chain_status)

    active_bits = int(get_state()["current_bits"])
    if args.mode == "research_2048":
        execute_research_2048_mode(
            time_budget_sec=args.time_budget_sec,
            max_rounds=min(12, max(1, args.max_cycles)),
        )
    if args.mode == "unified_all":
        execute_research_2048_mode(
            time_budget_sec=max(120, int(args.time_budget_sec * 0.25)),
            max_rounds=2,
        )
    if args.mode == "link_2048":
        execute_link_2048_mode(
            time_budget_sec=args.time_budget_sec,
            max_rounds=min(8, max(1, args.max_cycles)),
        )
    if args.mode == "hunt_2048":
        execute_hunt_2048_mode(
            n_healthy=args.healthy_2048,
            n_per_weak=args.per_weak_2048,
            time_budget_sec=args.time_budget_sec,
            max_rounds=min(12, max(1, args.max_cycles)),
        )
    if args.mode == "decrypt":
        execute_decrypt_request(active_bits, args.public_key, args.message, args.expected_answer)

    sync_workflow_and_readme_capacity(active_bits)
    build_reports(run_spent_gbp=run_spent_gbp, latest_sim=latest_sim)
    print(f"[DONE] Unlocked AI stage: {active_bits}-bit RSA | Run spend: £{run_spent_gbp:.4f}", flush=True)


if __name__ == "__main__":
    main()

# [v8.3-auto-patched]

# [v10.1-auto-patched]

# [v13.0-bucketed-td-upgrade]

# [v17.0-avx2-autoloop-3model-ensemble]