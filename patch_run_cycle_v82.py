"""
Autonomous v8.3 Self-Healing & Anti-Loop Patcher for src/run_cycle.py.
Drop-in replacement for `patch_run_cycle_v82.py` (no workflow YAML edit needed!).
Safely upgrades BOTH v8.2-patched and unpatched `src/run_cycle.py`, verifies full
Python AST syntax before saving, and is 100% idempotent.
"""
import ast
from pathlib import Path

TARGET = Path("src/run_cycle.py")
V83_MARKER = "# [v8.3-auto-patched]"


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
    """Replaces lines from start_anchor (inclusive) up to end_anchor (exclusive), matching start_anchor's indent."""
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
    if V83_MARKER in orig:
        print("src/run_cycle.py is already patched (v8.3).")
        return False

    src = orig

    # 1. Import v8.3 local_evolution hooks (including check_and_rollback_genome)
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

    # 2a & 2b. Attach evolved genome in both decrypt modes (idempotent if v8.2 already added)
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

    # 3. Attach evolved genome to practice & blind test hints in run_single_cycle
    src = _insert_after_once(
        src,
        "_attach_sim_priors(test_hints, sim_report)",
        """active_genome = load_genome()
attach_genome_to_hints(prac_hints, active_genome)
attach_genome_to_hints(test_hints, active_genome)""",
        marker="active_genome = load_genome()",
    )

    # 4. Upgrade Local Evo Tournament block with Hall-of-Fame + Blind Anti-Overfit Gate + Self-Healing Rollback
    v83_evo_block = """local_promoted = False
if prac_ml["ok"] and test_ml["accuracy"] < 0.90:
    hard_vault, hard_hints = None, None
    if replay_rows and len(replay_rows) >= 4:
        try:
            hard_vault = SealedChallengeVault(replay_rows[:24])
            hard_hints, _ = predict_hints_from_public_only(models, hard_vault.public_challenges)
            _attach_sim_priors(hard_hints, sim_report)
        except Exception:
            hard_vault, hard_hints = None, None
    print(f"[LOCAL EVO v8.3] Running £0.00 architectural tournament for {bits}-bit (stall={active_genome.get('stall_count', 0)})...", flush=True)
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
        summary = f"Local Evo v8.3 Gen#{active_genome['generation']} ({loc_res['best_label']}) -> {test_ml['accuracy']*100:.1f}% ({test_ml['avg_probes']:.1f}p)"
        print(f"[LOCAL EVO PROMOTED] {summary}", flush=True)
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO hypothesis_ledger (bits, digits, source, title, formula_or_rule, practice_gain, test_gain, verified) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    bits, approx_digits, "python_local_evo",
                    f"Auto-Genome Gen#{active_genome['generation']}: {loc_res['best_label']}",
                    f"L{active_genome.get('lucas_wheel',630)}x{active_genome.get('lucas_streams',5)}/E{active_genome.get('ecm_wheel',420)}, b1={active_genome['lucas_b1_chunks']}, lk={active_genome['lucas_k_max']}, w3={active_genome['ecm_wave3_chunks']}",
                    prac_ml["accuracy"] - prac_blind["accuracy"],
                    test_ml["accuracy"] - test_blind["accuracy"],
                    1,
                ),
            )
    else:
        active_genome = loc_res["new_genome"]
        print(f"[LOCAL EVO v8.3] Checked {loc_res['evaluated']} arch mutations in {loc_res['elapsed_s']}s -> kept Gen#{active_genome['generation']} (stall={active_genome.get('stall_count', 0)}).", flush=True)
active_genome, did_rb, rb_msg = check_and_rollback_genome(active_genome, test_ml["accuracy"], test_blind["accuracy"], bits)
if did_rb:
    print(f"[SELF-HEAL] {rb_msg}", flush=True)
    summary = f"{summary} | {rb_msg}"
"""

    if "local_promoted = False" in src:
        src = _replace_block_between(
            src,
            "local_promoted = False",
            'if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):',
            v83_evo_block,
        )
    else:
        src = _insert_before_once(
            src,
            'if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):',
            v83_evo_block,
            marker="run_local_genome_tournament(",
        )

    # 5. UCB1 curve & architecture bandit + out-of-sample public formula discovery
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

    # 6. Return local_promoted flag so main() loop knows when evolution fired
    if "return next_bits, bool(used_gemini), run_spent_gbp, run_api_calls, sim_report" in src:
        src = _replace_once(
            src,
            "return next_bits, bool(used_gemini), run_spent_gbp, run_api_calls, sim_report",
            "return next_bits, bool(used_gemini or local_promoted), run_spent_gbp, run_api_calls, sim_report",
        )

    # 7. FIX DUPLICATE SEED COLLISION BUG + ALLOW 2 EXPLORATION CYCLES PER WORKFLOW RUN!
    src = _replace_once(
        src,
        'bits, 7000 + int(get_state()["total_cycles"]) + step, run_spent_gbp, run_api_calls',
        'bits, 7000 + int(get_state()["total_cycles"]) * 13 + step * 3, run_spent_gbp, run_api_calls',
    )
    src = _insert_before_once(
        src,
        "for step in range(args.max_cycles):",
        "no_progress_steps = 0",
        marker="no_progress_steps = 0",
    )
    if "if bits == prev and not used_api:" in src:
        src = _replace_block_between(
            src,
            "if bits == prev and not used_api:",
            'final_bits = int(get_state()["current_bits"])',
            """if bits == prev and not used_api:
    no_progress_steps += 1
    if no_progress_steps >= 2:
        break
else:
    no_progress_steps = 0""",
        )

    # 8. Attach live genome to post-level-up snapshot in main()
    src = _insert_after_once(
        src,
        "th, _ = predict_hints_from_public_only(mods, tv.public_challenges)",
        "attach_genome_to_hints(th)",
        marker="attach_genome_to_hints(th)",
    )

    # 9. Upgrade CHAT_REPORT.md header to display v8.3 dual-wheel architecture + stall counter
    v83_report_block = """g_live = load_genome()
lines.append(
    f"- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#{g_live.get('generation', 0)}` "
    f"| arch=`L{g_live.get('lucas_wheel', 630)}x{g_live.get('lucas_streams', 5)} / E{g_live.get('ecm_wheel', 420)}` "
    f"| order=`{g_live.get('phase_order')}` | `b1_ch={g_live.get('lucas_b1_chunks')}` "
    f"| `lk={g_live.get('lucas_k_max')}` | `w3={g_live.get('ecm_wave3_chunks')}` "
    f"| extra_b=`{g_live.get('ecm_max_extra_batches')}` | `stall={g_live.get('stall_count', 0)}`"
)"""

    if "g_live = load_genome()" in src:
        src = _replace_block_between(
            src,
            "g_live = load_genome()",
            'lines.append("")',
            v83_report_block,
        )
    else:
        src = _insert_after_once(
            src,
            'lines.append(f"- **Latest £0.00 Compression & Algebraic Simulation (`{latest_sim[\'corpus_size\']}` hard keys):** {sim_line}")',
            v83_report_block,
            marker="Autonomous Local ML Genome",
        )

    # Stamp v8.3 marker at end of file
    src = src.rstrip() + f"\n\n{V83_MARKER}\n"

    # Full Python AST verification before saving!
    ast.parse(src)
    path.write_text(src, encoding="utf-8")
    print("SUCCESS: Upgraded src/run_cycle.py to v8.3 (Anti-Loop Seed Fix + Hall-of-Fame + Self-Healing Rollback) & verified AST!")
    return True


if __name__ == "__main__":
    apply_patch()
