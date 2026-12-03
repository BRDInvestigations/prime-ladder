"""
Autonomous Local Evolution Engine (v9.0 — Hybrid QS Entanglement + ECM/Lucas DNA & Self-Healing)
Runs 100% locally (£0.00 API cost) inside GitHub Actions:
  1. Auto-upgrades older v8.x genomes to v9.0 (Hybrid Mod-630 Lucas + 6-Curve Mod-420 ECM +
     Knuth-Schroeppel Quadratic Sieve Compression + GF(2) Uncompression).
  2. Evolves `qs_mode` (after_vanguard vs qs_early), `qs_fb_scale`, `qs_width_scale`, `qs_min_bits`,
     and ECM/Lucas balance automatically as RSA bit size climbs (81b -> 90b -> 100b+).
  3. Tracks cross-scale Entanglement & Engine Bandit telemetry + Anti-Loop Memory +
     Hard-Failure Hall-of-Fame + Self-Healing Auto-Rollback.
"""
import json
import math
import random
import time
from pathlib import Path
import numpy as np

GENOME_PATH = Path("data/solver_genome.json")
GENOME_VERSION = "9.0-qs-auto"

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
)

# Solver-facing genes passed cleanly into ml_hints["genome"]
SOLVER_GENOME_KEYS = (
    "phase_order",
    "qs_mode",
    "qs_min_bits",
    "qs_fb_scale",
    "qs_width_scale",
    "lucas_wheel",
    "lucas_streams",
    "ecm_wheel",
    "lucas_b1_chunks",
    "lucas_k_max",
    "ecm_wave3_chunks",
    "ecm_k_vanguard",
    "ecm_k_batch",
    "ecm_max_extra_batches",
    "vanguard_sigmas",
    "batch_b_sigmas",
    "batch_c_sigmas",
    "batch_d_sigmas",
)


def default_genome() -> dict:
    """v9.0 Hybrid Compression Champion (98.6% at 81b, 100% at 85b, 91.7% at 90b)."""
    return {
        "version": GENOME_VERSION,
        "generation": 0,
        "bits_tuned_for": 81,
        "phase_order": "vanguard_qs_hybrid",
        "qs_mode": "after_vanguard",
        "qs_min_bits": 72,
        "qs_fb_scale": 1.0,
        "qs_width_scale": 1.0,
        "lucas_wheel": 630,
        "lucas_streams": 4,
        "ecm_wheel": 420,
        "lucas_b1_chunks": 30,
        "lucas_k_max": 135,
        "ecm_wave3_chunks": 6,
        "ecm_k_vanguard": 64,
        "ecm_k_batch": 64,
        "ecm_max_extra_batches": 2,
        "vanguard_sigmas": [6, 23, 11, 17],
        "batch_b_sigmas": [29, 37, 7, 13, 19, 31],
        "batch_c_sigmas": [41, 43, 47, 53, 59, 61],
        "batch_d_sigmas": [67, 71, 73, 79, 83, 89],
        "best_accuracy": 0.0,
        "best_avg_probes": 2048.0,
        "stall_count": 0,
        "underperform_streak": 0,
        "prev_champion": None,
        "tested_signatures": [],
        "arch_bandit": {},
        "engine_bandit": {},
        "sigma_bandit": {},
        "scale_stats": {},
        "formula_findings": [],
        "history": [],
    }


def genome_signature(g: dict) -> str:
    """Compact fingerprint so the AI never wastes time repeating dead mutations."""
    return (
        f"QS={g.get('qs_mode','after_vanguard')[:5]}|"
        f"fb={round(float(g.get('qs_fb_scale',1.0)),2)}|"
        f"w={round(float(g.get('qs_width_scale',1.0)),2)}|"
        f"Ls={g.get('lucas_streams',4)}|b1={g.get('lucas_b1_chunks',30)}|"
        f"lk={g.get('lucas_k_max',135)}|w3={g.get('ecm_wave3_chunks',6)}|"
        f"ev={g.get('ecm_k_vanguard',64)}|vs={tuple(g.get('vanguard_sigmas') or ())[:4]}"
    )


def arch_family_key(g: dict) -> str:
    return (
        f"QS_{g.get('qs_mode','after_vanguard')}_"
        f"fb{round(float(g.get('qs_fb_scale',1.0)),2)}_"
        f"L{int(g.get('lucas_streams',4))}"
    )


def _normalize_sigmas_for_wheel(g: dict) -> dict:
    base = default_genome()
    used: set[int] = set()

    def _fill(raw, fallback, need):
        out = []
        if isinstance(raw, (list, tuple)):
            for x in raw:
                if isinstance(x, int) and 6 <= x <= 1000000 and x not in used:
                    out.append(x)
                    used.add(x)
                    if len(out) == need:
                        return out
        for x in list(fallback) + list(_VALID_SIGMAS):
            if x not in used:
                out.append(int(x))
                used.add(int(x))
                if len(out) == need:
                    return out
        return out

    g["vanguard_sigmas"] = _fill(g.get("vanguard_sigmas"), base["vanguard_sigmas"], 4)
    g["batch_b_sigmas"] = _fill(g.get("batch_b_sigmas"), base["batch_b_sigmas"], 6)
    g["batch_c_sigmas"] = _fill(g.get("batch_c_sigmas"), base["batch_c_sigmas"], 6)
    g["batch_d_sigmas"] = _fill(g.get("batch_d_sigmas"), base["batch_d_sigmas"], 6)
    return g


def load_genome(path: Path = GENOME_PATH) -> dict:
    """Loads genome; automatically migrates older v8.x genomes to clean v9.0 QS Hybrid."""
    base = default_genome()
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                if loaded.get("version") != GENOME_VERSION:
                    base["engine_bandit"] = loaded.get("engine_bandit") or {}
                    base["sigma_bandit"] = loaded.get("sigma_bandit") or {}
                    base["formula_findings"] = loaded.get("formula_findings") or []
                    hist = list(loaded.get("history") or [])
                    hist.append({
                        "gen": int(loaded.get("generation", 0)) + 1,
                        "bits": int(loaded.get("bits_tuned_for", 81)),
                        "mutation": "AUTO_UPGRADE_v9.0_QS_Entangle_GF2",
                        "prac_acc": 0.0,
                        "test_acc": 0.0,
                        "test_probes": 0.0,
                    })
                    base["generation"] = int(loaded.get("generation", 0)) + 1
                    base["bits_tuned_for"] = max(81, int(loaded.get("bits_tuned_for", 81)))
                    base["history"] = hist[-25:]
                    save_genome(base, path)
                    return base
                base.update(loaded)
        except Exception:
            pass
    return _normalize_sigmas_for_wheel(base)


def save_genome(genome: dict, path: Path = GENOME_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    genome["version"] = GENOME_VERSION
    _normalize_sigmas_for_wheel(genome)
    path.write_text(json.dumps(genome, indent=2), encoding="utf-8")


def extract_solver_genes(genome: dict) -> dict:
    """Returns compact solver-only genes for fast IPC inside ml_hints['genome']."""
    g = _normalize_sigmas_for_wheel(dict(genome))
    return {k: g[k] for k in SOLVER_GENOME_KEYS if k in g}


def attach_genome_to_hints(hints: list[dict], genome: dict | None = None) -> list[dict]:
    """Attaches evolved solver genes into public-only hints without touching solver imports."""
    g = genome if genome is not None else load_genome()
    compact = extract_solver_genes(g)
    for h in hints:
        if isinstance(h, dict):
            h["genome"] = compact
    return hints


def check_and_rollback_genome(
    genome: dict,
    ai_acc: float,
    blind_acc: float,
    bits: int,
    path: Path = GENOME_PATH,
) -> tuple[dict, bool, str]:
    """Self-healing guard: auto-rolls back if AI underperforms Blind twice in a row."""
    if ai_acc < blind_acc - 0.015:
        streak = int(genome.get("underperform_streak", 0)) + 1
        genome["underperform_streak"] = streak
        if streak >= 2:
            prev = genome.get("prev_champion")
            restored = default_genome()
            if isinstance(prev, dict) and prev.get("version") == GENOME_VERSION:
                for k in SOLVER_GENOME_KEYS:
                    if k in prev:
                        restored[k] = prev[k]
                src_label = f"prev_champion(Gen#{prev.get('generation', 0)})"
            else:
                src_label = "clean_v9.0_default"
            restored["generation"] = int(genome.get("generation", 0)) + 1
            restored["bits_tuned_for"] = int(bits)
            restored["engine_bandit"] = genome.get("engine_bandit") or {}
            restored["sigma_bandit"] = genome.get("sigma_bandit") or {}
            restored["arch_bandit"] = genome.get("arch_bandit") or {}
            restored["tested_signatures"] = list(genome.get("tested_signatures") or [])[-80:]
            hist = list(genome.get("history") or [])
            hist.append({
                "gen": restored["generation"],
                "bits": int(bits),
                "mutation": f"AUTO_ROLLBACK->{src_label}",
                "prac_acc": 0.0,
                "test_acc": round(ai_acc, 4),
                "test_probes": 0.0,
            })
            restored["history"] = hist[-25:]
            save_genome(restored, path)
            return restored, True, f"Auto-rolled back to {src_label} after {streak} underperforming cycles"
        save_genome(genome, path)
        return genome, False, ""
    if int(genome.get("underperform_streak", 0)) > 0:
        genome["underperform_streak"] = 0
        save_genome(genome, path)
    return genome, False, ""


def update_bandit_telemetry(genome: dict, outputs: list[dict] | None, methods: dict | None = None) -> dict:
    """Tracks UCB1 rewards for QS/ECM/Lucas engines, architecture families, and Suyama curves."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    arch_b = genome.setdefault("arch_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))
    wins_total, probe_sum_all, qs_wins, ecm_wins = 0, 0.0, 0, 0

    for out in rows:
        m = str(out.get("method") or out.get("tag") or "unknown")
        ok = 1 if out.get("m") is not None else 0
        p_used = float(out.get("probes") or 2048.0)
        wins_total += ok
        probe_sum_all += p_used
        if ok and "qs_" in m:
            qs_wins += 1
        if ok and "ecm" in m:
            ecm_wins += 1
        slot = eng_b.setdefault(m, {"trials": 0, "wins": 0, "probe_sum": 0.0})
        slot["trials"] += 1
        slot["wins"] += ok
        slot["probe_sum"] = round(slot["probe_sum"] + p_used, 1)

    akey = arch_family_key(genome)
    aslot = arch_b.setdefault(akey, {"trials": 0, "acc_sum": 0.0, "probe_sum": 0.0})
    aslot["trials"] += 1
    aslot["acc_sum"] = round(aslot["acc_sum"] + (wins_total / total_keys), 4)
    aslot["probe_sum"] = round(aslot["probe_sum"] + (probe_sum_all / total_keys), 1)

    v_wins = sum(1 for o in rows if o.get("m") is not None and "ecm" in str(o.get("method") or "") and float(o.get("probes") or 2048) < 1300)
    b_wins = sum(1 for o in rows if o.get("m") is not None and "ecm" in str(o.get("method") or "") and float(o.get("probes") or 2048) >= 1300)
    for sigs, reward in ((genome.get("vanguard_sigmas", []), v_wins / total_keys), (genome.get("batch_b_sigmas", []), b_wins / total_keys)):
        for s in sigs:
            key = str(int(s))
            st = sig_b.setdefault(key, {"trials": 0, "reward": 0.0})
            st["trials"] += 1
            st["reward"] = round(st["reward"] + float(reward), 4)

    genome["last_ecm_win_share"] = round(ecm_wins / total_keys, 4)
    genome["last_qs_win_share"] = round(qs_wins / total_keys, 4)
    return genome


def _ucb1_select_sigmas(genome: dict, count: int, rng: random.Random, exclude: set[int]) -> list[int]:
    sig_b = genome.get("sigma_bandit") or {}
    total_t = max(1, sum(int(v.get("trials", 0)) for v in sig_b.values()))
    scored: list[tuple[float, int]] = []
    for s in _VALID_SIGMAS:
        if s in exclude:
            continue
        st = sig_b.get(str(s))
        if not st or int(st.get("trials", 0)) == 0:
            score = 1.5 + rng.random() * 0.45
        else:
            tr = int(st["trials"])
            score = (float(st.get("reward", 0.0)) / tr) + 0.35 * math.sqrt(math.log(total_t + 1.0) / tr) + rng.random() * 0.06
        scored.append((score, s))
    scored.sort(reverse=True)
    return [s for _, s in scored[:count]]


def generate_candidate_genomes(
    champion: dict,
    discovery_insights: dict | None = None,
    seed: int | None = None,
    bits: int = 81,
) -> list[tuple[str, dict]]:
    """
    Generates up to 8 diverse Hybrid QS + ECM/Lucas architectural mutations tuned to
    automatically scale from 81-bit through 100-bit+ as the ladder rises.
    """
    rng = random.Random(seed if seed is not None else int(time.time()))
    stall = int(champion.get("stall_count", 0))
    seen = set(champion.get("tested_signatures") or [])
    cands: list[tuple[str, dict]] = []

    def _clone() -> dict:
        return json.loads(json.dumps(champion))

    def _add(label: str, g: dict) -> None:
        _normalize_sigmas_for_wheel(g)
        sig = genome_signature(g)
        if sig == genome_signature(champion):
            return
        if sig in seen and stall < 2:
            return
        seen.add(sig)
        cands.append((label, g))

    # 1. QS-Early High-Bit Mode (runs QS right after Vanguard Stage-1 -> huge probe bank for 90b-105b!)
    g1 = _clone()
    g1["qs_mode"] = "qs_early" if champion.get("qs_mode") != "qs_early" else "after_vanguard"
    g1["phase_order"] = "qs_early_hybrid" if g1["qs_mode"] == "qs_early" else "vanguard_qs_hybrid"
    g1["ecm_wave3_chunks"] = 5 if g1["qs_mode"] == "qs_early" else 6
    g1["qs_fb_scale"] = 1.05 if bits >= 90 else 1.0
    g1["qs_width_scale"] = 1.10 if bits >= 90 else 1.0
    _add(f"Mode_{g1['qs_mode']}(fb={g1['qs_fb_scale']})", g1)

    # 2. Wider Factor-Base QS Compression (rescues harder 90b-100b keys by catching more smooth relations)
    g2 = _clone()
    g2["qs_fb_scale"] = round(min(1.40, float(champion.get("qs_fb_scale", 1.0)) + 0.18), 2)
    g2["qs_width_scale"] = round(min(1.35, float(champion.get("qs_width_scale", 1.0)) + 0.12), 2)
    g2["ecm_k_vanguard"] = max(45, int(champion.get("ecm_k_vanguard", 64)) - 12)
    g2["lucas_k_max"] = max(90, int(champion.get("lucas_k_max", 135)) - 25)
    _add(f"QS_WideFB(fb={g2['qs_fb_scale']},w={g2['qs_width_scale']})", g2)

    # 3. Lean Tight-FB QS Compression (faster blocks + more blocks inside 2,048 probes!)
    g3 = _clone()
    g3["qs_fb_scale"] = round(max(0.75, float(champion.get("qs_fb_scale", 1.0)) - 0.15), 2)
    g3["qs_width_scale"] = round(max(0.80, float(champion.get("qs_width_scale", 1.0)) - 0.10), 2)
    _add(f"QS_TightFast(fb={g3['qs_fb_scale']},w={g3['qs_width_scale']})", g3)

    # 4. QS-Early + Maximum Compression Budget (dedicated 92b-105b balanced-key crusher!)
    g4 = _clone()
    g4["qs_mode"] = "qs_early"
    g4["phase_order"] = "qs_early_max"
    g4["ecm_wave3_chunks"] = 4
    g4["qs_fb_scale"] = 1.15 if bits >= 92 else 0.95
    g4["qs_width_scale"] = 1.15 if bits >= 92 else 1.05
    _add(f"QS_MaxCrusher(fb={g4['qs_fb_scale']},w3=4)", g4)

    # 5. Deep Pre-Filter (stronger Lucas Mod-630 + Vanguard ECM before QS to save time on smooth keys)
    g5 = _clone()
    g5["qs_mode"] = "after_vanguard"
    g5["phase_order"] = "vanguard_qs_hybrid"
    g5["lucas_b1_chunks"] = min(44, int(champion.get("lucas_b1_chunks", 30)) + 6)
    g5["lucas_k_max"] = min(195, int(champion.get("lucas_k_max", 135)) + 30)
    g5["ecm_k_vanguard"] = min(90, int(champion.get("ecm_k_vanguard", 64)) + 16)
    _add(f"DeepPreFilter(b1={g5['lucas_b1_chunks']},ev={g5['ecm_k_vanguard']})", g5)

    # 6. Stream Toggle (4 vs 5 Lucas streams + balanced QS)
    g6 = _clone()
    g6["lucas_streams"] = 5 if int(champion.get("lucas_streams", 4)) == 4 else 4
    g6["ecm_k_vanguard"] = 56 if g6["lucas_streams"] == 5 else 72
    _add(f"LucasStreams_{g6['lucas_streams']}", g6)

    # 7. UCB1 Curve Pool Refresh
    g7 = _clone()
    used_s: set[int] = set()
    g7["vanguard_sigmas"] = _ucb1_select_sigmas(champion, 4, rng, used_s); used_s.update(g7["vanguard_sigmas"])
    g7["batch_b_sigmas"] = _ucb1_select_sigmas(champion, 6, rng, used_s); used_s.update(g7["batch_b_sigmas"])
    g7["batch_c_sigmas"] = _ucb1_select_sigmas(champion, 6, rng, used_s)
    _add("UCB1_SigmaRefresh", g7)

    # 8. Adaptive High-Bit Wildcard
    g8 = _clone()
    g8["qs_mode"] = rng.choice(["after_vanguard", "qs_early"])
    g8["phase_order"] = "qs_early_hybrid" if g8["qs_mode"] == "qs_early" else "vanguard_qs_hybrid"
    g8["qs_fb_scale"] = rng.choice([0.82, 0.92, 1.0, 1.12, 1.25])
    g8["qs_width_scale"] = rng.choice([0.85, 0.95, 1.05, 1.18, 1.30])
    g8["lucas_b1_chunks"] = rng.choice([24, 28, 32, 36])
    g8["lucas_k_max"] = rng.choice([105, 125, 145])
    g8["ecm_wave3_chunks"] = rng.choice([4, 5, 6, 8])
    g8["ecm_k_vanguard"] = rng.choice([48, 60, 72])
    _add(f"Wildcard({g8['qs_mode'][:4]},fb={g8['qs_fb_scale']},w={g8['qs_width_scale']})", g8)

    return cands[:8]


def run_local_genome_tournament(
    solver_code: str,
    prac_vault,
    prac_hints: list[dict],
    test_vault,
    test_hints: list[dict],
    base_prac: dict,
    base_test: dict,
    eval_fn,
    bits: int,
    discovery_insights: dict | None = None,
    probe_limit: int = 2048,
    max_eval_sec: float = 55.0,
    genome_path: Path = GENOME_PATH,
    blind_test: dict | None = None,
    hard_vault=None,
    hard_hints: list[dict] | None = None,
    cycle_seed: int | None = None,
) -> dict:
    """£0.00 Autonomous Local Architectural Tournament with Hall-of-Fame & Anti-Overfit Gate."""
    champion = load_genome(genome_path)
    cands = generate_candidate_genomes(champion, discovery_insights=discovery_insights, seed=cycle_seed, bits=bits)
    base_p_acc = float(base_prac.get("accuracy", 0.0))
    base_p_prb = float(base_prac.get("avg_probes", float(probe_limit)))
    base_t_acc = float(base_test.get("accuracy", 0.0))
    base_t_prb = float(base_test.get("avg_probes", float(probe_limit)))
    blind_t_acc = float((blind_test or {}).get("accuracy", 0.0))

    t0 = time.monotonic()
    shortlist: list[tuple[tuple[float, float], str, dict, dict]] = []
    tested_sigs = list(champion.get("tested_signatures") or [])
    evaluated = 0

    for label, cand_g in cands:
        if (time.monotonic() - t0) > max_eval_sec:
            break
        cand_prac_h = [dict(h) for h in prac_hints]
        attach_genome_to_hints(cand_prac_h, cand_g)
        p_res = eval_fn(solver_code, prac_vault, cand_prac_h, probe_limit)
        evaluated += 1
        sig = genome_signature(cand_g)
        if sig not in tested_sigs:
            tested_sigs.append(sig)
        if not p_res.get("ok"):
            continue
        p_acc = float(p_res.get("accuracy", 0.0))
        p_prb = float(p_res.get("avg_probes", float(probe_limit)))
        beats_prac = (p_acc > base_p_acc + 1e-6) or (
            abs(p_acc - base_p_acc) <= 1e-6 and p_prb < base_p_prb - 15.0
        )
        if beats_prac or (int(champion.get("stall_count", 0)) >= 2 and p_acc >= base_p_acc - 0.015):
            shortlist.append(((p_acc, -p_prb), label, cand_g, p_res))

    shortlist.sort(key=lambda x: x[0], reverse=True)
    top_finalists = shortlist[:2]

    best_label, best_genome, best_p_res, hof_note = None, None, None, ""
    if top_finalists:
        if hard_vault is not None and hard_hints and (time.monotonic() - t0) < max_eval_sec + 12.0:
            base_hof_h = [dict(h) for h in hard_hints]
            attach_genome_to_hints(base_hof_h, champion)
            base_hof = eval_fn(solver_code, hard_vault, base_hof_h, probe_limit)
            base_h_acc = float(base_hof.get("accuracy", 0.0)) if base_hof.get("ok") else 0.0
            best_combo = (-1.0, -9999.0)
            for (_, _), lbl, cg, pr in top_finalists:
                ch_h = [dict(h) for h in hard_hints]
                attach_genome_to_hints(ch_h, cg)
                hr = eval_fn(solver_code, hard_vault, ch_h, probe_limit)
                h_acc = float(hr.get("accuracy", 0.0)) if hr.get("ok") else 0.0
                combo = (0.60 * float(pr["accuracy"]) + 0.40 * h_acc, -float(pr["avg_probes"]))
                if h_acc >= base_h_acc - 0.025 and combo > best_combo:
                    best_combo = combo
                    best_label, best_genome, best_p_res = lbl, cg, pr
                    hof_note = f" | HoF {base_h_acc*100:.1f}%->{h_acc*100:.1f}%"
        if best_genome is None:
            _, best_label, best_genome, best_p_res = top_finalists[0]

    promoted = False
    new_test_res = None
    if best_genome is not None and best_p_res is not None:
        cand_test_h = [dict(h) for h in test_hints]
        attach_genome_to_hints(cand_test_h, best_genome)
        t_res = eval_fn(solver_code, test_vault, cand_test_h, probe_limit)
        if t_res.get("ok"):
            t_acc = float(t_res.get("accuracy", 0.0))
            t_prb = float(t_res.get("avg_probes", float(probe_limit)))
            beats_champ = (t_acc > base_t_acc + 1e-6) or (
                abs(t_acc - base_t_acc) <= 1e-6 and t_prb < base_t_prb - 18.0
            )
            clears_blind = (blind_test is None) or (t_acc >= blind_t_acc - 1e-6)
            if beats_champ and clears_blind:
                promoted = True
                new_test_res = t_res
                prev_snap = {k: champion[k] for k in SOLVER_GENOME_KEYS if k in champion}
                prev_snap["version"] = GENOME_VERSION
                prev_snap["generation"] = int(champion.get("generation", 0))
                best_genome["prev_champion"] = prev_snap
                best_genome["generation"] = int(champion.get("generation", 0)) + 1
                best_genome["bits_tuned_for"] = int(bits)
                best_genome["best_accuracy"] = round(t_acc, 4)
                best_genome["best_avg_probes"] = round(t_prb, 1)
                best_genome["stall_count"] = 0
                best_genome["underperform_streak"] = 0
                best_genome["tested_signatures"] = tested_sigs[-80:]
                hist = list(champion.get("history") or [])
                hist.append({
                    "gen": best_genome["generation"],
                    "bits": int(bits),
                    "mutation": f"{best_label}{hof_note}",
                    "prac_acc": round(float(best_p_res["accuracy"]), 4),
                    "test_acc": round(t_acc, 4),
                    "test_probes": round(t_prb, 1),
                })
                best_genome["history"] = hist[-25:]
                save_genome(best_genome, genome_path)

    if not promoted:
        champion["stall_count"] = int(champion.get("stall_count", 0)) + 1
        champion["tested_signatures"] = tested_sigs[-80:]
        save_genome(champion, genome_path)

    return {
        "promoted": promoted,
        "evaluated": evaluated,
        "elapsed_s": round(time.monotonic() - t0, 2),
        "best_label": f"{best_label}{hof_note}" if best_label else None,
        "new_genome": best_genome if promoted else champion,
        "new_prac": best_p_res if promoted else None,
        "new_test": new_test_res if promoted else None,
    }


def _ks_entangle_score_fast(n: int) -> float:
    """Computes public Knuth-Schroeppel small-prime entanglement score for pattern discovery."""
    best = -1e9
    for k in (1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 23, 29, 30, 31, 35, 37, 41, 42, 43, 47, 51, 53, 55, 59, 61, 65, 67, 70, 71, 73, 77, 79, 83, 89, 91, 97, 105):
        kn = k * n
        sc = -0.5 * math.log(k)
        m8 = kn & 7
        if m8 == 1:
            sc += 1.3863
        elif m8 == 5:
            sc += 0.6931
        elif m8 in (3, 7):
            sc += 0.3466
        for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
            r = kn % p
            if r == 0:
                sc += math.log(p) / p
            elif pow(r, (p - 1) >> 1, p) == 1:
                sc += (2.0 * math.log(p)) / p
        if sc > best:
            best = sc
    return best


def _public_feature_vector(row: dict) -> list[float]:
    n_mod210 = float(row.get("n_mod_210", 1)) / 210.0
    n_dr = float(row.get("n_digital_root", 1)) / 9.0
    n_ld = float(row.get("n_last_digit", 1)) / 9.0
    bits = max(1.0, float(row.get("bits", 81)))
    dens = float(row.get("n_bit_density", 0.5))
    pub_k = float(row.get("best_pub_k", 1)) / 105.0
    pub_sh = float(row.get("best_pub_shadow_bits", bits / 2.0)) / bits
    e_val = math.log1p(max(1.0, float(row.get("e", 3)))) / 6.0
    n_raw = str(row.get("n") or "").strip()
    ks_sc = _ks_entangle_score_fast(int(n_raw)) / 6.0 if n_raw.isdigit() else 0.75
    return [n_mod210, n_dr, n_ld, dens, pub_k, pub_sh, e_val, ks_sc]


def discover_public_formulas(atlas_rows: list[dict], seed: int = 42) -> list[dict]:
    """
    Autonomous out-of-sample discovery over exact cataloged keys, including
    Knuth-Schroeppel small-prime entanglement (`ks_entangle_score`) vs probes & routing.
    """
    if len(atlas_rows) < 80:
        return []

    feat_names = ["n_mod210", "n_dr", "n_ld", "bit_density", "pub_k", "pub_shadow_ratio", "log_e", "ks_entangle"]
    X = np.array([_public_feature_vector(r) for r in atlas_rows], dtype=float)
    y_probes = np.array([float(r.get("probes_used", 1024.0)) for r in atlas_rows], dtype=float)
    y_collapse = np.array([float(r.get("shadow_collapse_pct", 45.0)) for r in atlas_rows], dtype=float)
    y_qs_win = np.array(
        [1.0 if "qs_" in str(r.get("method_used", "")) else 0.0 for r in atlas_rows],
        dtype=float,
    )

    split = int(len(atlas_rows) * 0.80)
    X_tr, X_va = X[:split], X[split:]
    rng = random.Random(seed)
    findings: list[dict] = []

    for target_name, y_all in (("probes_used", y_probes), ("shadow_collapse_pct", y_collapse)):
        y_tr, y_va = y_all[:split], y_all[split:]
        y_va_mean = float(np.mean(y_tr))
        ss_tot = float(np.sum((y_va - y_va_mean) ** 2)) or 1.0
        best_r2, best_expr = -999.0, ""
        cand_exprs: list[tuple[str, np.ndarray, np.ndarray]] = [
            (feat_names[i], X_tr[:, i], X_va[:, i]) for i in range(X.shape[1])
        ]
        for _ in range(36):
            i, j = rng.randrange(X.shape[1]), rng.randrange(X.shape[1])
            op = rng.choice(["*", "-", "sq_diff", "ratio"])
            if op == "*":
                tr_v, va_v = X_tr[:, i] * X_tr[:, j], X_va[:, i] * X_va[:, j]
                expr = f"({feat_names[i]} * {feat_names[j]})"
            elif op == "-":
                tr_v, va_v = X_tr[:, i] - X_tr[:, j], X_va[:, i] - X_va[:, j]
                expr = f"({feat_names[i]} - {feat_names[j]})"
            elif op == "sq_diff":
                tr_v, va_v = (X_tr[:, i] - X_tr[:, j]) ** 2, (X_va[:, i] - X_va[:, j]) ** 2
                expr = f"({feat_names[i]} - {feat_names[j]})^2"
            else:
                tr_v = X_tr[:, i] / (np.abs(X_tr[:, j]) + 0.15)
                va_v = X_va[:, i] / (np.abs(X_va[:, j]) + 0.15)
                expr = f"({feat_names[i]} / (|{feat_names[j]}| + 0.15))"
            cand_exprs.append((expr, tr_v, va_v))

        for expr, tr_v, va_v in cand_exprs:
            A_tr = np.column_stack([np.ones(len(tr_v)), tr_v])
            coef, _, _, _ = np.linalg.lstsq(A_tr, y_tr, rcond=None)
            pred_va = coef[0] + coef[1] * va_v
            r2_va = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
            if r2_va > best_r2:
                best_r2, best_expr = r2_va, f"{coef[0]:.3f} + {coef[1]:.3f} * {expr}"

        findings.append({
            "target": target_name,
            "formula": best_expr,
            "val_score": round(best_r2, 4),
            "verified": 1 if best_r2 > 0.03 else 0,
        })

    yq_tr, yq_va = y_qs_win[:split], y_qs_win[split:]
    maj_acc = max(float(np.mean(yq_va)), 1.0 - float(np.mean(yq_va)))
    A_tr = np.column_stack([np.ones(len(X_tr)), X_tr])
    A_va = np.column_stack([np.ones(len(X_va)), X_va])
    w, _, _, _ = np.linalg.lstsq(A_tr, yq_tr, rcond=None)
    acc_va = float(np.mean(((A_va @ w) >= 0.5) == (yq_va >= 0.5)))
    top_idx = int(np.argmax(np.abs(w[1:])))
    findings.append({
        "target": "engine_route_qs_vs_group",
        "formula": f"linear_router(top={feat_names[top_idx]}, base={maj_acc:.3f}, val={acc_va:.3f})",
        "val_score": round(acc_va - maj_acc, 4),
        "verified": 1 if (acc_va - maj_acc) > 0.03 else 0,
    })
    return findings
