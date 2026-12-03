"""
One-time idempotent patcher for src/run_cycle.py (v8.2 Autonomous Local Evolution Hook).
Run once via: python patch_run_cycle.py
Verifies full Python AST syntax before overwriting src/run_cycle.py.
"""
import ast
from pathlib import Path

TARGET = Path("src/run_cycle.py")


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


def _replace_once(src: str, old: str, new: str) -> str:
    if new in src:
        return src
    if old not in src:
        raise RuntimeError(f"Could not find exact line to update: {old!r}")
    return src.replace(old, new, 1)


def apply_patch(path: Path = TARGET) -> bool:
    if not path.exists():
        raise FileNotFoundError(f"{path} not found. Run from your repository root.")
    orig = path.read_text(encoding="utf-8")
    src = orig

    # 1. Import local_evolution hooks
    src = _insert_after_once(
        src,
        "from prime_atlas import legal_prime_pairs_mod210, prime_to_sequence_index, safe_log_ratio",
        """from local_evolution import (
    attach_genome_to_hints,
    discover_public_formulas,
    load_genome,
    run_local_genome_tournament,
    save_genome,
    update_bandit_telemetry,
)""",
        marker="from local_evolution import",
    )

    # 2a. Attach evolved genome in DECRYPT_PUBLIC_KEY mode
    src = _insert_after_once(
        src,
        "hints, _ = predict_hints_from_public_only(models, pub_challenge)",
        "attach_genome_to_hints(hints)",
        marker="attach_genome_to_hints(hints)",
    )

    # 2b. Attach evolved genome in DECRYPT_BLIND_VAULT mode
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

    # 4. Run £0.00 autonomous local genome tournament before paid API guard
    src = _insert_before_once(
        src,
        'if (not prac_ml["ok"]) or (test_ml["accuracy"] < 0.90):',
        """local_promoted = False
if prac_ml["ok"] and test_ml["accuracy"] < 0.90:
    print(f"[LOCAL EVO] Running £0.00 autonomous genome tournament for {bits}-bit...", flush=True)
    loc_res = run_local_genome_tournament(
        current_solver, prac_vault, prac_hints, test_vault, test_hints,
        prac_ml, test_ml, evaluate_blind_vault, bits,
        discovery_insights=get_discovery_insights_for_gemini(bits),
        probe_limit=PROBE_LIMIT,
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
                    f"phase={active_genome['phase_order']}, b1_ch={active_genome['lucas_b1_chunks']}, lk={active_genome['lucas_k_max']}, w3={active_genome['ecm_wave3_chunks']}",
                    prac_ml["accuracy"] - prac_blind["accuracy"],
                    test_ml["accuracy"] - test_blind["accuracy"],
                    1,
                ),
            )
    else:
        print(f"[LOCAL EVO] Checked {loc_res['evaluated']} mutations in {loc_res['elapsed_s']}s -> kept Gen#{active_genome['generation']}.", flush=True)""",
        marker="run_local_genome_tournament(",
    )

    # 5. Update UCB1 curve bandit + run out-of-sample public formula discovery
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

    # 6. Allow main() loop to keep climbing automatically after a local promotion
    src = _replace_once(
        src,
        "return next_bits, bool(used_gemini), run_spent_gbp, run_api_calls, sim_report",
        "return next_bits, bool(used_gemini or local_promoted), run_spent_gbp, run_api_calls, sim_report",
    )

    # 7. Attach live genome to post-level-up snapshot in main()
    src = _insert_after_once(
        src,
        "th, _ = predict_hints_from_public_only(mods, tv.public_challenges)",
        "attach_genome_to_hints(th)",
        marker="attach_genome_to_hints(th)",
    )

    # 8. Show live local genome status in CHAT_REPORT.md header
    src = _insert_after_once(
        src,
        'lines.append(f"- **Latest £0.00 Compression & Algebraic Simulation (`{latest_sim[\'corpus_size\']}` hard keys):** {sim_line}")',
        """g_live = load_genome()
lines.append(
    f"- **Autonomous Local ML Genome (`data/solver_genome.json`):** Gen `#{g_live.get('generation', 0)}` "
    f"| order=`{g_live.get('phase_order')}` | `lucas_b1_chunks={g_live.get('lucas_b1_chunks')}` "
    f"| `lucas_k_max={g_live.get('lucas_k_max')}` | `ecm_w3={g_live.get('ecm_wave3_chunks')}` "
    f"| extra_batches=`{g_live.get('ecm_max_extra_batches')}`"
)""",
        marker="Autonomous Local ML Genome",
    )

    # Validate full AST before touching disk!
    ast.parse(src)
    if src == orig:
        print("src/run_cycle.py is already patched (v8.2).")
        return False
    path.write_text(src, encoding="utf-8")
    print("SUCCESS: Patched src/run_cycle.py with v8.2 Autonomous Local Evolution & verified Python AST!")
    return True


if __name__ == "__main__":
    apply_patch()