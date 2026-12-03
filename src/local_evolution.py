"""
Autonomous Local Evolution Engine (v8.3 — Architectural DNA, Hall-of-Fame & Self-Healing)
Runs 100% locally (£0.00 API cost) inside GitHub Actions:
  1. Persistent Architectural Genome (`data/solver_genome.json`) with automatic v8.2 -> v8.3 upgrade.
  2. Dual-Wheel Architectural Search (Mod-630 vs Mod-210 Lucas; 4 vs 5 streams; 6-Curve Mod-420 vs
     5-Curve Mod-210 ECM; 18 vs 24 curves; B1 up to 1,663; B2 up to 126k+).
  3. Anti-Loop Memory (`tested_signatures` + `stall_count`) that widens exploration when stuck.
  4. Anti-Overfit Guard + Persistent Hard-Key Hall-of-Fame validation + Auto-Rollback if AI ever
     underperforms Blind twice in a row.
  5. UCB1 Multi-Armed Bandit for individual Suyama curves & architecture families + honest
     out-of-sample public formula discovery.
"""
import json
import math
import random
import time
from pathlib import Path
import numpy as np

GENOME_PATH = Path("data/solver_genome.json")
GENOME_VERSION = "8.3-auto"

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
)

# Solver-facing keys passed cleanly into ml_hints["genome"]
SOLVER_GENOME_KEYS = (
    "phase_order",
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
    """v8.3 champion: Mod-630 Lucas (5 streams, B1=1229, B2=98k) + 6-Curve Mod-420 ECM (18 curves)."""
    return {
        "version": GENOME_VERSION,
        "generation": 0,
        "bits_tuned_for": 81,
        "phase_order": "vanguard_first",
        "lucas_wheel": 630,
        "lucas_streams": 5,
        "ecm_wheel": 420,
        "lucas_b1_chunks": 34,
        "lucas_k_max": 155,
        "ecm_wave3_chunks": 6,
        "ecm_k_vanguard": 72,
        "ecm_k_batch": 72,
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
        "formula_findings": [],
        "history": [],
    }


def genome_signature(g: dict) -> str:
    """Compact fingerprint of architectural genes so the AI never repeats dead mutations."""
    return (
        f"{g.get('phase_order','vf')[:3]}|"
        f"L{g.get('lucas_wheel',630)}x{g.get('lucas_streams',5)}|"
        f"E{g.get('ecm_wheel',420)}|"
        f"b1={g.get('lucas_b1_chunks',34)}|lk={g.get('lucas_k_max',155)}|"
        f"w3={g.get('ecm_wave3_chunks',6)}|ev={g.get('ecm_k_vanguard',72)}|"
        f"eb={g.get('ecm_k_batch',72)}|xb={g.get('ecm_max_extra_batches',2)}|"
        f"vs={tuple(g.get('vanguard_sigmas') or ())[:4]}"
    )


def arch_family_key(g: dict) -> str:
    return (
        f"L{int(g.get('lucas_wheel', 630))}_S{int(g.get('lucas_streams', 5))}_"
        f"E{int(g.get('ecm_wheel', 420))}_B{int(g.get('ecm_max_extra_batches', 2)) + 1}"
    )


def _normalize_sigmas_for_wheel(g: dict) -> dict:
    """Guarantees vanguard & extra batches have exact lengths required by ecm_wheel (6 vs 5)."""
    need_b = 6 if int(g.get("ecm_wheel", 420)) == 420 else 5
    need_v = need_b - 2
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

    g["vanguard_sigmas"] = _fill(g.get("vanguard_sigmas"), base["vanguard_sigmas"], need_v)
    g["batch_b_sigmas"] = _fill(g.get("batch_b_sigmas"), base["batch_b_sigmas"], need_b)
    g["batch_c_sigmas"] = _fill(g.get("batch_c_sigmas"), base["batch_c_sigmas"], need_b)
    g["batch_d_sigmas"] = _fill(g.get("batch_d_sigmas"), base["batch_d_sigmas"], need_b)
    return g


def load_genome(path: Path = GENOME_PATH) -> dict:
    """Loads genome; automatically migrates older v8.2 overfit genomes to clean v8.3 champion."""
    base = default_genome()
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                if loaded.get("version") != GENOME_VERSION:
                    # Clean upgrade from v8.2 -> v8.3: keep learned telemetry & history, reset overfit genes!
                    base["engine_bandit"] = loaded.get("engine_bandit") or {}
                    base["sigma_bandit"] = loaded.get("sigma_bandit") or {}
                    base["formula_findings"] = loaded.get("formula_findings") or []
                    hist = list(loaded.get("history") or [])
                    hist.append({
                        "gen": int(loaded.get("generation", 0)) + 1,
                        "bits": int(loaded.get("bits_tuned_for", 81)),
                        "mutation": "AUTO_UPGRADE_v8.3_Mod630_Mod420",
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
    """
    Self-healing guard: if the evolved genome underperforms Blind twice in a row,
    automatically rolls back to prev_champion (or clean v8.3 default) so the AI can
    never get trapped in an overfit local minimum.
    """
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
                src_label = "clean_v8.3_default"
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
    """Updates UCB1 reward statistics for engines, architecture family, and Suyama curves."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    arch_b = genome.setdefault("arch_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))
    wins_total = 0
    probe_sum_all = 0.0

    for out in rows:
        m = str(out.get("method") or out.get("tag") or "unknown")
        ok = 1 if out.get("m") is not None else 0
        p_used = float(out.get("probes") or 2048.0)
        wins_total += ok
        probe_sum_all += p_used
        slot = eng_b.setdefault(m, {"trials": 0, "wins": 0, "probe_sum": 0.0})
        slot["trials"] += 1
        slot["wins"] += ok
        slot["probe_sum"] = round(slot["probe_sum"] + p_used, 1)

    # Credit active architecture family with combined accuracy + speed reward
    akey = arch_family_key(genome)
    aslot = arch_b.setdefault(akey, {"trials": 0, "acc_sum": 0.0, "probe_sum": 0.0})
    aslot["trials"] += 1
    aslot["acc_sum"] = round(aslot["acc_sum"] + (wins_total / total_keys), 4)
    aslot["probe_sum"] = round(aslot["probe_sum"] + (probe_sum_all / total_keys), 1)

    # Credit active sigma batches by probe tier (works for both 5-curve Mod-210 and 6-curve Mod-420)
    def _is_ecm(o):
        return o.get("m") is not None and "ecm" in str(o.get("method") or o.get("tag") or "")

    ecm_wins = sum(1 for o in rows if _is_ecm(o))
    v_wins = sum(1 for o in rows if _is_ecm(o) and float(o.get("probes") or 2048) < 1260)
    b_wins = sum(1 for o in rows if _is_ecm(o) and 1260 <= float(o.get("probes") or 2048) < 1640)
    c_wins = sum(1 for o in rows if _is_ecm(o) and 1640 <= float(o.get("probes") or 2048) < 1920)
    d_wins = sum(1 for o in rows if _is_ecm(o) and float(o.get("probes") or 2048) >= 1920)

    batch_credits = [
        (genome.get("vanguard_sigmas", []), v_wins / total_keys),
        (genome.get("batch_b_sigmas", []), b_wins / total_keys),
        (genome.get("batch_c_sigmas", []), c_wins / total_keys),
        (genome.get("batch_d_sigmas", []), d_wins / total_keys),
    ]
    for sigs, reward in batch_credits:
        for s in sigs:
            key = str(int(s))
            st = sig_b.setdefault(key, {"trials": 0, "reward": 0.0})
            st["trials"] += 1
            st["reward"] = round(st["reward"] + float(reward), 4)

    genome["last_ecm_win_share"] = round(ecm_wins / total_keys, 4)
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
            mean_r = float(st.get("reward", 0.0)) / tr
            score = mean_r + 0.35 * math.sqrt(math.log(total_t + 1.0) / tr) + rng.random() * 0.06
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
    Generates up to 8 diverse architectural + parameter mutations guided by:
      - Failure forensics (rigid vs deep stage-2 vs B1 gap)
      - Current bit stage (scales B1/B2/curves automatically for 80b..100b+)
      - Anti-loop memory (`tested_signatures` + `stall_count`)
    """
    rng = random.Random(seed if seed is not None else int(time.time()))
    insights = discovery_insights or {}
    arch = insights.get("failure_archetypes") or {}
    rigid_n = int(arch.get("RIGID_SIEVE_OR_ECM_TARGET", 0))
    deep_s2_n = int(arch.get("DEEP_STAGE2_11K_TO_65K", 0))
    b1_gap_n = int(arch.get("B1_GAP_317_TO_997", 0))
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

    # 1. Architectural Switch: 4-Stream Mod-630 + Deep 18-Curve Mod-420 (our 90.3% 82-bit winner!)
    g1 = _clone()
    g1["lucas_wheel"] = 630
    g1["lucas_streams"] = 4 if int(champion.get("lucas_streams", 5)) == 5 else 5
    g1["ecm_wheel"] = 420
    g1["ecm_max_extra_batches"] = 2
    g1["lucas_b1_chunks"] = min(46, max(30, int(champion.get("lucas_b1_chunks", 34))))
    g1["lucas_k_max"] = 155 if g1["lucas_streams"] == 4 else 148
    g1["ecm_wave3_chunks"] = 6
    g1["ecm_k_vanguard"] = 84 if g1["lucas_streams"] == 4 else 72
    g1["ecm_k_batch"] = 84 if g1["lucas_streams"] == 4 else 72
    _add(f"Arch_Luc630x{g1['lucas_streams']}_18ECM420", g1)

    # 2. Lucas B1 Frontier Push (stretches B1 up toward 1,471..1,663 for 81b-90b medium factors)
    g2 = _clone()
    g2["lucas_wheel"] = 630
    cur_b1 = int(champion.get("lucas_b1_chunks", 34))
    step_b1 = 6 if (deep_s2_n + b1_gap_n >= 3 or bits >= 83) else 4
    g2["lucas_b1_chunks"] = min(49, cur_b1 + step_b1)
    g2["lucas_streams"] = 4 if g2["lucas_b1_chunks"] >= 40 else int(champion.get("lucas_streams", 5))
    g2["lucas_k_max"] = min(200, int(champion.get("lucas_k_max", 155)) + 15)
    g2["ecm_k_vanguard"] = max(58, int(champion.get("ecm_k_vanguard", 72)) - 6)
    g2["ecm_k_batch"] = max(58, int(champion.get("ecm_k_batch", 72)) - 6)
    _add(f"Lucas630_B1Push(ch={g2['lucas_b1_chunks']})", g2)

    # 3. 24-Curve Rigid Hunter (4 batches x 6 curves Mod-420 for rigid semiprimes!)
    g3 = _clone()
    g3["lucas_wheel"] = 630
    g3["lucas_streams"] = 4
    g3["ecm_wheel"] = 420
    g3["lucas_b1_chunks"] = 28 if bits <= 82 else 30
    g3["lucas_k_max"] = 130
    g3["ecm_wave3_chunks"] = 5
    g3["ecm_max_extra_batches"] = 3
    g3["ecm_k_vanguard"] = 54
    g3["ecm_k_batch"] = 54
    _add("RigidHunter_24ECM420", g3)

    # 4. Ultra-Deep Mod-630 Stage-2 Sweep (B2 up to 126k+ for DEEP_STAGE2_11K_TO_65K+)
    g4 = _clone()
    g4["lucas_wheel"] = 630
    g4["lucas_streams"] = 4
    g4["lucas_k_max"] = min(230, int(champion.get("lucas_k_max", 155)) + 45)
    g4["ecm_wheel"] = 420
    g4["ecm_k_vanguard"] = max(55, int(champion.get("ecm_k_vanguard", 72)) - 8)
    g4["ecm_k_batch"] = max(55, int(champion.get("ecm_k_batch", 72)) - 8)
    _add(f"UltraDeep_Mod630(k={g4['lucas_k_max']})", g4)

    # 5. Deep ECM Wave-3 (full B1=313 on 18 curves) + Lean Lucas Mod-630
    g5 = _clone()
    g5["lucas_wheel"] = 630
    g5["lucas_streams"] = 4
    g5["lucas_b1_chunks"] = 32
    g5["lucas_k_max"] = 140
    g5["ecm_wheel"] = 420
    g5["ecm_wave3_chunks"] = 8
    g5["ecm_k_vanguard"] = 72
    g5["ecm_k_batch"] = 72
    g5["ecm_max_extra_batches"] = 2
    _add("FullW3_18ECM420_Balanced", g5)

    # 6. UCB1 Bandit Curve Pool Refresh (rotates top-UCB1 Suyama curves into active batches)
    g6 = _clone()
    used_s: set[int] = set()
    b_sz = 6 if int(g6.get("ecm_wheel", 420)) == 420 else 5
    v_sigs = _ucb1_select_sigmas(champion, b_sz - 2, rng, used_s); used_s.update(v_sigs)
    b_sigs = _ucb1_select_sigmas(champion, b_sz, rng, used_s); used_s.update(b_sigs)
    c_sigs = _ucb1_select_sigmas(champion, b_sz, rng, used_s); used_s.update(c_sigs)
    d_sigs = _ucb1_select_sigmas(champion, b_sz, rng, used_s)
    g6["vanguard_sigmas"] = v_sigs
    g6["batch_b_sigmas"] = b_sigs
    g6["batch_c_sigmas"] = c_sigs
    g6["batch_d_sigmas"] = d_sigs
    _add("UCB1_CurvePool_Refresh", g6)

    # 7. Hybrid Cross-Wheel / Phase-Order Explorer (tests Mod-210 ECM + Mod-630 Lucas OR lucas_first)
    g7 = _clone()
    if stall >= 1 and int(champion.get("ecm_wheel", 420)) == 420:
        g7["lucas_wheel"] = 630
        g7["lucas_streams"] = 4
        g7["ecm_wheel"] = 210
        g7["ecm_wave3_chunks"] = 7
        g7["ecm_k_vanguard"] = 128
        g7["ecm_k_batch"] = 128
        g7["ecm_max_extra_batches"] = 2
        _add("CrossWheel_Luc630_15ECM210", g7)
    else:
        g7["phase_order"] = "lucas_first" if champion.get("phase_order") == "vanguard_first" else "vanguard_first"
        _add(f"PhaseFlip_{g7['phase_order']}", g7)

    # 8. Adaptive Outside-the-Box Wildcard (widens radius automatically as stall_count rises!)
    g8 = _clone()
    g8["lucas_wheel"] = 630 if rng.random() < 0.85 else 210
    g8["ecm_wheel"] = 420 if rng.random() < 0.80 else 210
    g8["lucas_streams"] = rng.choice([4, 5])
    if rigid_n > deep_s2_n * 2:
        g8["lucas_b1_chunks"] = rng.choice([28, 30, 34, 38])
        g8["lucas_k_max"] = rng.choice([125, 145, 165]) if g8["lucas_wheel"] == 630 else rng.choice([195, 225])
        g8["ecm_wave3_chunks"] = rng.choice([5, 6, 7, 8])
        g8["ecm_max_extra_batches"] = rng.choice([2, 3])
    else:
        g8["lucas_b1_chunks"] = rng.choice([34, 38, 42, 46, 49])
        g8["lucas_k_max"] = rng.choice([155, 175, 195, 215]) if g8["lucas_wheel"] == 630 else rng.choice([230, 265])
        g8["ecm_wave3_chunks"] = rng.choice([5, 6, 7])
        g8["ecm_max_extra_batches"] = 2
    if g8["ecm_wheel"] == 420:
        ek = rng.choice([58, 68, 78, 88]) if g8["ecm_max_extra_batches"] == 2 else rng.choice([48, 55, 62])
    else:
        ek = rng.choice([112, 126, 142])
    g8["ecm_k_vanguard"] = ek
    g8["ecm_k_batch"] = ek
    if stall >= 2:
        # High-temperature fresh Suyama pool when stuck 2+ cycles!
        used_w: set[int] = set()
        bsz_w = 6 if g8["ecm_wheel"] == 420 else 5
        g8["vanguard_sigmas"] = _ucb1_select_sigmas(champion, bsz_w - 2, rng, used_w); used_w.update(g8["vanguard_sigmas"])
        g8["batch_b_sigmas"] = _ucb1_select_sigmas(champion, bsz_w, rng, used_w); used_w.update(g8["batch_b_sigmas"])
        g8["batch_c_sigmas"] = _ucb1_select_sigmas(champion, bsz_w, rng, used_w); used_w.update(g8["batch_c_sigmas"])
        g8["batch_d_sigmas"] = _ucb1_select_sigmas(champion, bsz_w, rng, used_w)
    _add(f"Wildcard(L{g8['lucas_wheel']}x{g8['lucas_streams']},E{g8['ecm_wheel']},b1={g8['lucas_b1_chunks']})", g8)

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
    max_eval_sec: float = 48.0,
    genome_path: Path = GENOME_PATH,
    blind_test: dict | None = None,
    hard_vault=None,
    hard_hints: list[dict] | None = None,
    cycle_seed: int | None = None,
) -> dict:
    """
    £0.00 Autonomous Local Architectural Tournament (v8.3):
      - Evaluates up to 8 diverse architectural & parameter mutations on prac_vault.
      - Cross-checks the top 2 challengers on the persistent Hard-Failure Hall-of-Fame vault
        (when available) to prevent overfitting one random 72-key roll.
      - Promotes ONLY when the finalist beats the champion on unseen test_vault AND meets or
        exceeds Blind accuracy (making negative-lift regressions like v8.2 Gen#3 impossible).
      - Records all tried fingerprints into `tested_signatures` & increments `stall_count` on
        non-promotion so the next run automatically broadens its search.
    """
    champion = load_genome(genome_path)
    cands = generate_candidate_genomes(
        champion,
        discovery_insights=discovery_insights,
        seed=cycle_seed,
        bits=bits,
    )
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
        # Also allow near-ties if stall_count >= 2 so Hall-of-Fame can break ties!
        if beats_prac or (int(champion.get("stall_count", 0)) >= 2 and p_acc >= base_p_acc - 0.015):
            shortlist.append(((p_acc, -p_prb), label, cand_g, p_res))

    shortlist.sort(key=lambda x: x[0], reverse=True)
    top_finalists = shortlist[:2]

    # Optional Hard-Failure Hall-of-Fame tie-breaker / generalization gate!
    best_label = None
    best_genome = None
    best_p_res = None
    hof_note = ""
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
                # Require challenger not to regress on Hall-of-Fame by more than 1 key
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


def _public_feature_vector(row: dict) -> list[float]:
    n_mod210 = float(row.get("n_mod_210", 1)) / 210.0
    n_dr = float(row.get("n_digital_root", 1)) / 9.0
    n_ld = float(row.get("n_last_digit", 1)) / 9.0
    bits = max(1.0, float(row.get("bits", 76)))
    dens = float(row.get("n_bit_density", 0.5))
    pub_k = float(row.get("best_pub_k", 1)) / 105.0
    pub_sh = float(row.get("best_pub_shadow_bits", bits / 2.0)) / bits
    e_val = math.log1p(max(1.0, float(row.get("e", 3)))) / 6.0
    return [n_mod210, n_dr, n_ld, dens, pub_k, pub_sh, e_val]


def discover_public_formulas(atlas_rows: list[dict], seed: int = 42) -> list[dict]:
    """
    Autonomous out-of-sample formula & routing-rule discovery over exact cataloged keys.
    Tests linear + nonlinear pairwise public formulas on an 80/20 holdout split and
    honestly reports VERIFIED only when genuine out-of-sample lift exists.
    """
    if len(atlas_rows) < 80:
        return []

    feat_names = ["n_mod210", "n_dr", "n_ld", "bit_density", "pub_k", "pub_shadow_ratio", "log_e"]
    X = np.array([_public_feature_vector(r) for r in atlas_rows], dtype=float)
    y_collapse = np.array([float(r.get("shadow_collapse_pct", 45.0)) for r in atlas_rows], dtype=float)
    y_log_qp = np.array([math.log1p(max(1.0, float(r.get("q_over_p", 1.0)))) for r in atlas_rows], dtype=float)
    y_lucas_win = np.array(
        [1.0 if ("lucas" in str(r.get("method_used", "")) or "pollard" in str(r.get("method_used", ""))) else 0.0 for r in atlas_rows],
        dtype=float,
    )

    split = int(len(atlas_rows) * 0.80)
    X_tr, X_va = X[:split], X[split:]

    rng = random.Random(seed)
    findings: list[dict] = []

    for target_name, y_all in (("shadow_collapse_pct", y_collapse), ("log_q_over_p", y_log_qp)):
        y_tr, y_va = y_all[:split], y_all[split:]
        y_va_mean = float(np.mean(y_tr))
        ss_tot = float(np.sum((y_va - y_va_mean) ** 2)) or 1.0

        best_r2 = -999.0
        best_expr = ""
        cand_exprs: list[tuple[str, np.ndarray, np.ndarray]] = []
        for i in range(X.shape[1]):
            cand_exprs.append((feat_names[i], X_tr[:, i], X_va[:, i]))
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
                best_r2 = r2_va
                best_expr = f"{coef[0]:.3f} + {coef[1]:.3f} * {expr}"

        findings.append({
            "target": target_name,
            "formula": best_expr,
            "val_score": round(best_r2, 4),
            "verified": 1 if best_r2 > 0.03 else 0,
        })

    yl_tr, yl_va = y_lucas_win[:split], y_lucas_win[split:]
    maj_acc = max(float(np.mean(yl_va)), 1.0 - float(np.mean(yl_va)))
    A_tr = np.column_stack([np.ones(len(X_tr)), X_tr])
    A_va = np.column_stack([np.ones(len(X_va)), X_va])
    w, _, _, _ = np.linalg.lstsq(A_tr, yl_tr, rcond=None)
    probs_va = A_va @ w
    acc_va = float(np.mean((probs_va >= 0.5) == (yl_va >= 0.5)))
    lift = acc_va - maj_acc
    top_idx = int(np.argmax(np.abs(w[1:])))
    findings.append({
        "target": "engine_route_lucas_vs_ecm",
        "formula": f"linear_router(top={feat_names[top_idx]}, base={maj_acc:.3f}, val={acc_va:.3f})",
        "val_score": round(lift, 4),
        "verified": 1 if lift > 0.03 else 0,
    })

    return findings
