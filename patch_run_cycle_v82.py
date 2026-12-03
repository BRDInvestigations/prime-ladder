"""
Autonomous v10.1 Continuous Checkpoint, Remote STOP Switch & Auto-Stall Patcher for src/run_cycle.py.
Drop-in replacement for `patch_run_cycle_v82.py`.
Upgrades v8.2, v8.3, OR unpatched `src/run_cycle.py`, verifies Python AST syntax, and is 100% idempotent.
"""
import ast
from pathlib import Path

TARGET = Path("src/run_cycle.py")
V101_MARKER = "# [v10.1-auto-patched]"


def _insert_after_once(src: str, anchor: str, block: str, marker: str, occurrence: int = 1) -> str:
    if marker in src:
        return src
    lines = src.splitlines(keepends=True)
    hits = 0
    for idx, line in enumerate(lines):
        if line.strip() == anchor.strip():
            hits += 1
            if hits == occurrence:
                indent = line[: len(line) - len(line.lstrip(" "))]
                indented = "".join(
                    (indent + bl + "\n") if bl.strip() else "\n"
                    for bl in block.splitlines()
                )
                lines.insert(idx + 1, indented)
                return "".join(lines)
    raise RuntimeError(f"Could not find anchor #{occurrence}: {anchor!r}")


def _insert_before_once(src: str, anchor: str, block: str, marker: str, occurrence: int = 1) -> str:
    if marker in src:
        return src
    lines = src.splitlines(keepends=True)
    hits = 0
    for idx, line in enumerate(lines):
        if line.strip() == anchor.strip():
            hits += 1
            if hits == occurrence:
                indent = line[: len(line) - len(line.lstrip(" "))]
                indented = "".join(
                    (indent + bl + "\n") if bl.strip() else "\n"
                    for bl in block.splitlines()
                )
                lines.insert(idx, indented)
                return "".join(lines)
    raise RuntimeError(f"Could not find anchor #{occurrence}: {anchor!r}")


def _replace_block_between(src: str, start_anchor: str, end_anchor: str, new_block: str) -> str:
    lines = src.splitlines(keepends=True)
    s_idx = None
    e_idx = None
    for idx, line in enumerate(lines):
        if s_idx is None and line.strip() == start_anchor.strip():
            s_idx = idx
        elif s_idx is not None and line.strip() == end_anchor.strip():
            e_idx = idx
            break
    if s_idx is None or e_idx is None:
        raise RuntimeError(f"Could not locate block {start_anchor!r} .. {end_anchor!r}")
    indent = lines[s_idx][: len(lines[s_idx]) - len(lines[s_idx].lstrip(" "))]
    indented = "".join(
        (indent + bl + "\n") if bl.strip() else "\n"
        for bl in new_block.splitlines()
    )
    lines[s_idx:e_idx] = [indented]
    return "".join(lines)


def _replace_once(src: str, old: str, new: str) -> str:
    if new in src:
        return src
    if old not in src:
        raise RuntimeError(f"Could not find exact text to update: {old!r}")
    return src.replace(old, new, 1)


def apply_patch(path: Path = TARGET) -> bool:
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Run from your repository root.")
    orig = path.read_text(encoding="utf-8")
    if V101_MARKER in orig:
        print("src/run_cycle.py is already patched (v10.1).")
        return False

    src = orig

    # 1. Import local_evolution hooks + subprocess for live remote STOP check
    if "import subprocess" not in src:
        src = _insert_after_once(src, "import os", "import subprocess", marker="import subprocess")

    if "from local_evolution import (" in src:
        if "check_and_rollback_genome" not in src:
            src = _replace_once(
                src,
                "    attach_genome_to_hints,",
                "    attach_genome_to_hints,\n    check_and_rollback_genome,",
            )
    else:
        src = _insert_after_once(
            src,
            "from prime_atlas import legal_prime_pairs_mod210, prime_to_sequence_index, safe_log_ratio",
            """from local_evolution import (
    attach_genome_to_hints,
    check_and_rollback_genome,
    discover_public_formulas,
    load_genome,
    run_local_genome_tournament,
    save_genome,
    update_bandit_telemetry,
)""",
            marker="from local_evolution import",
        )

    # 2. Add remote Git STOP-switch helper (checks local AND live origin/main between every cycle!)
    stop_helper = """def _remote_stop_requested() -> tuple[bool, str]:
    \"\"\"Checks local files AND live origin/main for STOP / STOP.txt or CONTROL.txt == STOP.\"\"\"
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


def _write_chain_status(status: str) -> None:
    p = Path("data/auto_chain_status.txt")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(status.strip() + "\\n", encoding="utf-8")
"""
    src = _insert_before_once(src, "def main():", stop_helper, marker="def _remote_stop_requested()")

    # 3. Attach genome in decrypt modes & cycle hints (idempotent if v8.2/v8.3 already added)
    src = _insert_after_once(
        src,
        "hints, _ = predict_hints_from_public_only(models, pub_challenge)",
        "attach_genome_to_hints(hints)",
        marker="attach_genome_to_hints(hints)",
    )
    src = _insert_after_once(
        src,
        "hints, _ = predict_hints_from_public_only(models, vault.public_challenges)",
        "attach_genome_to_hints(hints)  # vault_genome",
        marker="# vault_genome",
    )
    src = _insert_after_once(
        src,
        "_attach_sim_priors(test_hints, sim_report)",
        """active_genome = load_genome()
attach_genome_to_hints(prac_hints, active_genome)
attach_genome_to_hints(test_hints, active_genome)""",
        marker="active_genome = load_genome()",
    )

    # 4. Ensure Local Evo + Hall-of-Fame + Self-Healing Rollback block exists
    evo_block = """local_promoted = False
if prac_ml["ok"] and test_ml["accuracy"] < 0.90:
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
                    f"mode={active_genome.get('qs_mode','siqs_adaptive')}, fb={active_genome.get('qs_fb_scale',1.0)}, w={active_genome.get('qs_width_scale',1.0)}, lp={active_genome.get('lp_mult',85)}",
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
"""
    if "local_promoted = False" in src:
        src = _replace_block_between(src, "local_promoted = False", 'if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):', evo_block)
    else:
        src = _insert_before_once(src, 'if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):', evo_block, marker="run_local_genome_tournament(")

    # 5. Bandit telemetry & formula discovery
    src = _insert_after_once(
        src,
        "record_number_discovery_batch(atlas_batch)",
        """norm_outs = [{"m": o.get("m"), "method": o.get("tag") or o.get("method"), "probes": o.get("probes")} for o in test_outputs]
update_bandit_telemetry(active_genome, norm_outs, test_ml.get("methods"))
with get_conn() as conn:
    recent_atlas = [dict(r) for r in conn.execute("SELECT * FROM number_discovery_atlas ORDER BY obs_id DESC LIMIT 1000").fetchall()]
recent_atlas.reverse()
f_hits = discover_public_formulas(recent_atlas, seed=cycle_seed)
if f_hits:
    active_genome["formula_findings"] = f_hits
save_genome(active_genome)""",
        marker="update_bandit_telemetry(",
    )

    if "return next_bits, bool(used_gemini), run_spent_gbp, run_api_calls, sim_report" in src:
        src = _replace_once(
            src,
            "return next_bits, bool(used_gemini), run_spent_gbp, run_api_calls, sim_report",
            "return next_bits, bool(used_gemini or local_promoted), run_spent_gbp, run_api_calls, sim_report",
        )

    # 6. Replace main() loop with Live Remote STOP Check + Configurable Auto-Stall + Chain Status Output
    v101_loop_block = """max_fail_streak = max(1, int(os.getenv("MAX_FAIL_STREAK", "3")))
no_progress_steps = 0
chain_status = "CONTINUE"
for step in range(args.max_cycles):
    stop_now, stop_why = _remote_stop_requested()
    if stop_now:
        print(f"[CONTROL] Remote STOP triggered ({stop_why}) — saving progress & stopping cleanly.", flush=True)
        chain_status = "STOP_MANUAL"
        break
    if step > 0 and args.time_budget_sec > 0 and (time.monotonic() - t_start) > args.time_budget_sec:
        print(f"[CHECKPOINT] Reached {args.time_budget_sec}s save-checkpoint after {step} cycles — committing & ready to continue.", flush=True)
        chain_status = "CONTINUE"
        break
    prev = bits
    bits, used_api, run_spent_gbp, run_api_calls, latest_sim = run_single_cycle(
        bits, 7000 + int(get_state()["total_cycles"]) * 13 + step * 3, run_spent_gbp, run_api_calls
    )
    if bits == prev and not used_api:
        no_progress_steps += 1
        print(f"[FAIL-SAFE] Below 90% without promotion ({no_progress_steps}/{max_fail_streak} consecutive misses at {bits}-bit).", flush=True)
        if no_progress_steps >= max_fail_streak:
            print(f"[FAIL-SAFE] Hit {max_fail_streak} consecutive misses at {bits}-bit — auto-stopping cleanly.", flush=True)
            chain_status = "STOP_STALLED"
            break
    else:
        no_progress_steps = 0
_write_chain_status(chain_status)
"""
    if "no_progress_steps = 0" in src:
        src = _replace_block_between(src, "no_progress_steps = 0", 'final_bits = int(get_state()["current_bits"])', v101_loop_block)
    else:
        src = _replace_block_between(src, "for step in range(args.max_cycles):", 'final_bits = int(get_state()["current_bits"])', v101_loop_block)

    src = _insert_after_once(
        src,
        "th, _ = predict_hints_from_public_only(mods, tv.public_challenges)",
        "attach_genome_to_hints(th)",
        marker="attach_genome_to_hints(th)",
    )

    # 7. Upgrade CHAT_REPORT.md header to display v10.0 SIQS parameters cleanly
    v101_report_block = """g_live = load_genome()
lines.append(
    f"- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#{g_live.get('generation', 0)}` "
    f"| mode=`{g_live.get('qs_mode', 'siqs_adaptive')}` "
    f"| `fb_scale={g_live.get('qs_fb_scale', 1.0)}` | `w_scale={g_live.get('qs_width_scale', 1.0)}` "
    f"| `lp_mult={g_live.get('lp_mult', 85)}` | `skip_ecm>={g_live.get('skip_ecm_above_bits', 100)}b` "
    f"| `stall={g_live.get('stall_count', 0)}`"
)"""
    if "g_live = load_genome()" in src:
        src = _replace_block_between(src, "g_live = load_genome()", 'lines.append("")', v101_report_block)
    else:
        src = _insert_after_once(
            src,
            'lines.append(f"- **Latest £0.00 Compression & Algebraic Simulation (`{latest_sim[\'corpus_size\']}` hard keys):** {sim_line}")',
            v101_report_block,
            marker="Autonomous Local ML Genome",
        )

    src = src.rstrip() + f"\n\n{V101_MARKER}\n"
    ast.parse(src)
    path.write_text(src, encoding="utf-8")
    print("SUCCESS: Upgraded src/run_cycle.py to v10.1 (Live Remote STOP + Auto-Stall + Checkpoint Chaining) & verified AST!")
    return True


if __name__ == "__main__":
    apply_patch()
