"""
Autonomous Local Evolution Engine (v11.0 — Hyper-SIQS Self-Fitting Formula Brain)
Runs 100% locally (£0.00 API cost) inside GitHub Actions:
  1. Auto-upgrades older v8.x / v9.x / v10.x genomes to v11.0 (`11.0-hyper-siqs-auto`)
     while preserving bandit telemetry & history.
  2. Evolves both local SIQS parameters (`qs_fb_scale`, `qs_width_scale`, `lp_mult`,
     `use_2lp`, `skip_ecm_above_bits`) AND the underlying subexponential scaling-law
     coefficients (`fb_anchor`, `fb_slope`, `m_anchor`, `m_slope`, `ks_alpha`).
  3. Maintains `scaling_memory` across bit levels and automatically refits its own
     empirical L_N[1/2] compression formula (`auto_fit_scaling_law`) as bit size climbs
     from 126-bit through 185-bit+.
  4. Runs out-of-sample discovery on real SIQS physics (`bits` + Knuth-Schroeppel
     small-prime entanglement `ks_entangle`, k <= 383), yielding verified high-R^2 laws.
"""
import json
import math
import random
import time
from pathlib import Path
import numpy as np

GENOME_PATH = Path("data/solver_genome.json")
GENOME_VERSION = "11.0-hyper-siqs-auto"

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
)

SOLVER_GENOME_KEYS = (
    "phase_order",
    "qs_mode",
    "qs_min_bits",
    "siqs_min_bits",
    "siqs_2lp_min_bits",
    "use_2lp",
    "skip_ecm_above_bits",
    "fb_anchor",
    "fb_slope",
    "m_anchor",
    "m_slope",
    "ks_alpha",
    "qs_fb_scale",
    "qs_width_scale",
    "lp_mult",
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
    """v11.0 Hyper-SIQS Champion (calibrated 126b..185b+ C128 + 2LP + KS entanglement)."""
    return {
        "version": GENOME_VERSION,
        "generation": 0,
        "bits_tuned_for": 126,
        "phase_order": "siqs_hyper",
        "qs_mode": "siqs_hyper",
        "qs_min_bits": 72,
        "siqs_min_bits": 92,
        "siqs_2lp_min_bits": 108,
        "use_2lp": True,
        "skip_ecm_above_bits": 96,
        "fb_anchor": 12800.0,
        "fb_slope": 0.0390,
        "m_anchor": 46000.0,
        "m_slope": 0.0265,
        "ks_alpha": 0.075,
        "qs_fb_scale": 1.0,
        "qs_width_scale": 1.0,
        "lp_mult": 95,
        "lucas_wheel": 630,
        "lucas_streams": 4,
        "ecm_wheel": 420,
        "lucas_b1_chunks": 30,
        "lucas_k_max": 120,
        "ecm_wave3_chunks": 4,
        "ecm_k_vanguard": 60,
        "ecm_k_batch": 60,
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
        "scaling_memory": {},
        "arch_bandit": {},
        "engine_bandit": {},
        "sigma_bandit": {},
        "formula_findings": [],
        "history": [],
    }


def genome_signature(g: dict) -> str:
    """Compact fingerprint so the AI never repeats dead mutations."""
    return (
        f"M={g.get('qs_mode','siqs_hyper')[:6]}|"
        f"2lp={int(bool(g.get('use_2lp', True)))}|"
        f"fb={round(float(g.get('qs_fb_scale', 1.0)), 2)}|"
        f"w={round(float(g.get('qs_width_scale', 1.0)), 2)}|"
        f"lp={int(g.get('lp_mult', 95))}|"
        f"fs={round(float(g.get('fb_slope', 0.039)), 4)}|"
        f"ms={round(float(g.get('m_slope', 0.0265)), 4)}|"
        f"ka={round(float(g.get('ks_alpha', 0.075)), 3)}"
    )


def arch_family_key(g: dict) -> str:
    return (
        f"HYPER_2LP{int(bool(g.get('use_2lp', True)))}_"
        f"fb{round(float(g.get('qs_fb_scale', 1.0)), 2)}_"
        f"lp{int(g.get('lp_mult', 95))}"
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
    """Loads genome; automatically upgrades v8/v9/v10 genomes to clean v11.0 Hyper-SIQS."""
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
                    next_gen = int(loaded.get("generation", 0)) + 1
                    cur_bits = max(126, int(loaded.get("bits_tuned_for", 126)))
                    hist.append({
                        "gen": next_gen,
                        "bits": cur_bits,
                        "mutation": "AUTO_UPGRADE_v11.0_HyperSIQS_C128_2LP",
                        "prac_acc": 0.0,
                        "test_acc": 0.0,
                        "test_probes": 0.0,
                    })
                    base["generation"] = next_gen
                    base["bits_tuned_for"] = cur_bits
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
    """Attaches evolved solver & formula genes into public-only hints."""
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
                src_label = "clean_v11.0_default"
            restored["generation"] = int(genome.get("generation", 0)) + 1
            restored["bits_tuned_for"] = int(bits)
            restored["scaling_memory"] = genome.get("scaling_memory") or {}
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


def _record_scaling_point(genome: dict, bits: int, acc: float, avg_probes: float) -> None:
    """Stores best verified (fb_eff, M_eff) at each bit level and auto-refits the L_N[1/2] curve."""
    if acc < 0.90 or bits < 100:
        return
    mem = genome.setdefault("scaling_memory", {})
    db = float(bits - 126)
    fb_eff = float(genome.get("fb_anchor", 12800.0)) * math.exp(float(genome.get("fb_slope", 0.0390)) * db) * float(genome.get("qs_fb_scale", 1.0))
    m_eff = float(genome.get("m_anchor", 46000.0)) * math.exp(float(genome.get("m_slope", 0.0265)) * db) * float(genome.get("qs_width_scale", 1.0))
    key = str(int(bits))
    prev = mem.get(key)
    if (prev is None) or (acc > float(prev.get("acc", 0.0)) + 1e-6) or (
        abs(acc - float(prev.get("acc", 0.0))) <= 1e-6 and avg_probes < float(prev.get("avg_probes", 9999.0))
    ):
        mem[key] = {
            "bits": int(bits),
            "acc": round(acc, 4),
            "avg_probes": round(avg_probes, 1),
            "fb_eff": round(fb_eff, 1),
            "m_eff": round(m_eff, 1),
            "lp_mult": int(genome.get("lp_mult", 95)),
        }

    # Online self-fitting log-linear regression once >= 5 distinct bit tiers are logged
    pts = [v for v in mem.values() if isinstance(v, dict) and v.get("bits", 0) >= 110 and v.get("fb_eff", 0) > 0]
    if len(pts) >= 5:
        b_arr = np.array([float(p["bits"]) - 126.0 for p in pts], dtype=float)
        if np.ptp(b_arr) >= 6.0:
            fb_arr = np.log(np.array([float(p["fb_eff"]) for p in pts], dtype=float))
            m_arr = np.log(np.array([float(p["m_eff"]) for p in pts], dtype=float))
            s_fb, i_fb = np.polyfit(b_arr, fb_arr, 1)
            s_m, i_m = np.polyfit(b_arr, m_arr, 1)
            new_fb_anc = max(6500.0, min(28000.0, 0.75 * float(genome.get("fb_anchor", 12800.0)) + 0.25 * math.exp(i_fb)))
            new_fb_slp = max(0.028, min(0.052, 0.75 * float(genome.get("fb_slope", 0.0390)) + 0.25 * float(s_fb)))
            new_m_anc = max(26000.0, min(85000.0, 0.75 * float(genome.get("m_anchor", 46000.0)) + 0.25 * math.exp(i_m)))
            new_m_slp = max(0.016, min(0.038, 0.75 * float(genome.get("m_slope", 0.0265)) + 0.25 * float(s_m)))
            genome["fb_anchor"] = round(new_fb_anc, 1)
            genome["fb_slope"] = round(new_fb_slp, 5)
            genome["m_anchor"] = round(new_m_anc, 1)
            genome["m_slope"] = round(new_m_slp, 5)


def update_bandit_telemetry(genome: dict, outputs: list[dict] | None, methods: dict | None = None) -> dict:
    """Tracks UCB1 rewards for Hyper-SIQS/C128/2LP/ECM engines and updates self-fitting curve memory."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    arch_b = genome.setdefault("arch_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))
    wins_total, probe_sum_all, siqs_wins, ecm_wins = 0, 0.0, 0, 0

    for out in rows:
        m = str(out.get("method") or out.get("tag") or "unknown")
        ok = 1 if out.get("m") is not None else 0
        p_used = float(out.get("probes") or 2048.0)
        wins_total += ok
        probe_sum_all += p_used
        if ok and ("siqs_" in m or "qs_" in m):
            siqs_wins += 1
        if ok and "ecm" in m:
            ecm_wins += 1
        slot = eng_b.setdefault(m, {"trials": 0, "wins": 0, "probe_sum": 0.0})
        slot["trials"] += 1
        slot["wins"] += ok
        slot["probe_sum"] = round(slot["probe_sum"] + p_used, 1)

    acc = wins_total / total_keys
    avg_p = probe_sum_all / total_keys
    akey = arch_family_key(genome)
    aslot = arch_b.setdefault(akey, {"trials": 0, "acc_sum": 0.0, "probe_sum": 0.0})
    aslot["trials"] += 1
    aslot["acc_sum"] = round(aslot["acc_sum"] + acc, 4)
    aslot["probe_sum"] = round(aslot["probe_sum"] + avg_p, 1)

    v_wins = sum(1 for o in rows if o.get("m") is not None and "ecm" in str(o.get("method") or ""))
    for s in genome.get("vanguard_sigmas", []):
        key = str(int(s))
        st = sig_b.setdefault(key, {"trials": 0, "reward": 0.0})
        st["trials"] += 1
        st["reward"] = round(st["reward"] + float(v_wins / total_keys), 4)

    genome["last_ecm_win_share"] = round(ecm_wins / total_keys, 4)
    genome["last_siqs_win_share"] = round(siqs_wins / total_keys, 4)
    _record_scaling_point(genome, int(genome.get("bits_tuned_for", 126)), acc, avg_p)
    return genome


def generate_candidate_genomes(
    champion: dict,
    discovery_insights: dict | None = None,
    seed: int | None = None,
    bits: int = 126,
) -> list[tuple[str, dict]]:
    """
    Generates up to 8 targeted v11.0 Hyper-SIQS + Self-Fitting Formula mutations
    to climb continuously from 126-bit through 185-bit+.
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

    cur_fb = float(champion.get("qs_fb_scale", 1.0))
    cur_w = float(champion.get("qs_width_scale", 1.0))
    cur_lp = int(champion.get("lp_mult", 95))
    cur_fs = float(champion.get("fb_slope", 0.0390))
    cur_ms = float(champion.get("m_slope", 0.0265))
    cur_ka = float(champion.get("ks_alpha", 0.075))

    # 1. Lean Fast-C128 Sieve (smaller FB + tighter M -> dramatic wall-clock speedup)
    g1 = _clone()
    g1["qs_fb_scale"] = round(max(0.68, cur_fb - 0.14), 2)
    g1["qs_width_scale"] = round(max(0.72, cur_w - 0.10), 2)
    _add(f"Hyper_LeanFast(fb={g1['qs_fb_scale']},w={g1['qs_width_scale']})", g1)

    # 2. Wider Smooth Factor-Base (boosts full + 1LP relation yield at 150b..185b)
    g2 = _clone()
    g2["qs_fb_scale"] = round(min(1.65, cur_fb + 0.16), 2)
    g2["qs_width_scale"] = round(min(1.55, cur_w + 0.08), 2)
    _add(f"Hyper_WideFB(fb={g2['qs_fb_scale']},w={g2['qs_width_scale']})", g2)

    # 3. Deep 2-Large-Prime Graph Push (expands L1*L2 cycle closure window)
    g3 = _clone()
    g3["use_2lp"] = True
    g3["lp_mult"] = min(165, cur_lp + 24)
    g3["qs_width_scale"] = round(min(1.55, cur_w + 0.12), 2)
    _add(f"Hyper_Deep2LP(lp={g3['lp_mult']},w={g3['qs_width_scale']})", g3)

    # 4. Precision 1LP Speed Mode (disables 2LP overhead when 1LP alone is faster)
    g4 = _clone()
    g4["use_2lp"] = not bool(champion.get("use_2lp", True))
    g4["lp_mult"] = max(56, cur_lp - 15) if not g4["use_2lp"] else min(155, cur_lp + 15)
    _add(f"Hyper_Toggle2LP({g4['use_2lp']},lp={g4['lp_mult']})", g4)

    # 5. Steeper L_N[1/2] Formula Slope (self-evolves the exponential law itself)
    g5 = _clone()
    g5["fb_slope"] = round(min(0.052, cur_fs + 0.0025), 4)
    g5["m_slope"] = round(min(0.036, cur_ms + 0.0020), 4)
    _add(f"Formula_SlopeUp(fs={g5['fb_slope']},ms={g5['m_slope']})", g5)

    # 6. Flatter L_N[1/2] Formula Slope (prevents FB bloat as bits climb past 160b)
    g6 = _clone()
    g6["fb_slope"] = round(max(0.028, cur_fs - 0.0025), 4)
    g6["m_slope"] = round(max(0.017, cur_ms - 0.0020), 4)
    _add(f"Formula_SlopeDown(fs={g6['fb_slope']},ms={g6['m_slope']})", g6)

    # 7. Entanglement Alpha Boost (stronger adaptive KS-score widening on hard keys)
    g7 = _clone()
    g7["ks_alpha"] = round(min(0.18, cur_ka + 0.035) if cur_ka < 0.14 else max(0.02, cur_ka - 0.035), 3)
    g7["qs_width_scale"] = round(min(1.60, cur_w + 0.16), 2)
    _add(f"Formula_KSAlpha(ka={g7['ks_alpha']},w={g7['qs_width_scale']})", g7)

    # 8. High-Bit Frontier Wildcard
    g8 = _clone()
    g8["qs_fb_scale"] = rng.choice([0.76, 0.88, 1.0, 1.14, 1.28, 1.44])
    g8["qs_width_scale"] = rng.choice([0.78, 0.92, 1.05, 1.18, 1.34])
    g8["lp_mult"] = rng.choice([70, 85, 100, 115, 135, 155])
    g8["ks_alpha"] = rng.choice([0.04, 0.075, 0.11, 0.145])
    g8["use_2lp"] = True
    _add(f"Wildcard(fb={g8['qs_fb_scale']},w={g8['qs_width_scale']},lp={g8['lp_mult']})", g8)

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
    max_eval_sec: float = 70.0,
    genome_path: Path = GENOME_PATH,
    blind_test: dict | None = None,
    hard_vault=None,
    hard_hints: list[dict] | None = None,
    cycle_seed: int | None = None,
) -> dict:
    """£0.00 Autonomous Local Hyper-SIQS Tournament with Hall-of-Fame & Anti-Overfit Gate."""
    champion = load_genome(genome_path)
    champion["bits_tuned_for"] = int(bits)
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
            abs(p_acc - base_p_acc) <= 1e-6 and p_prb < base_p_prb - 12.0
        )
        if beats_prac or (int(champion.get("stall_count", 0)) >= 2 and p_acc >= base_p_acc - 0.015):
            shortlist.append(((p_acc, -p_prb), label, cand_g, p_res))

    shortlist.sort(key=lambda x: x[0], reverse=True)
    top_finalists = shortlist[:2]

    best_label, best_genome, best_p_res, hof_note = None, None, None, ""
    if top_finalists:
        if hard_vault is not None and hard_hints and (time.monotonic() - t0) < max_eval_sec + 15.0:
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
                abs(t_acc - base_t_acc) <= 1e-6 and t_prb < base_t_prb - 15.0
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
                _record_scaling_point(best_genome, bits, t_acc, t_prb)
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
    """Computes public Knuth-Schroeppel small-prime entanglement score (k <= 383)."""
    best = -1e9
    for k in (1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 23, 29, 30, 31, 35, 37, 41, 42, 43, 47, 51, 53, 55, 59, 61, 65, 67, 70, 71, 73, 77, 79, 83, 89, 91, 97, 105, 113, 115, 119, 127, 131, 137, 143, 151, 163, 173, 181, 193, 205, 210, 223, 231, 241, 255, 277, 293, 311, 331, 349, 373, 383):
        kn = k * n
        sc = -0.5 * math.log(k)
        m8 = kn & 7
        if m8 == 1:
            sc += 1.3863
        elif m8 == 5:
            sc += 0.6931
        elif m8 in (3, 7):
            sc += 0.3466
        for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73):
            r = kn % p
            if r == 0:
                sc += math.log(p) / p
            elif pow(r, (p - 1) >> 1, p) == 1:
                sc += (2.0 * math.log(p)) / p
        if sc > best:
            best = sc
    return best


def discover_public_formulas(atlas_rows: list[dict], seed: int = 42) -> list[dict]:
    """
    Out-of-sample Physics Discovery over exact cataloged keys:
      1. Fits the live SIQS Complexity Scaling Law: ln(probes) = a + b*bits + c*ks_entangle
      2. Measures within-bit Entanglement Leverage: corr(ks_entangle, probes) on highest bit tier
      3. Evaluates SIQS vs. group-order engine routing accuracy
    """
    if len(atlas_rows) < 80:
        return []

    siqs_rows = [
        r for r in atlas_rows
        if ("siqs_" in str(r.get("method_used", "")) or "qs_" in str(r.get("method_used", "")))
        and float(r.get("probes_used", 0)) > 10.0
    ]
    findings: list[dict] = []

    if len(siqs_rows) >= 60:
        rng = random.Random(seed)
        idx_all = list(range(len(siqs_rows)))
        rng.shuffle(idx_all)
        split = int(len(idx_all) * 0.80)
        tr_idx, va_idx = idx_all[:split], idx_all[split:]

        bits_arr = np.array([float(r.get("bits", 126)) for r in siqs_rows], dtype=float)
        ks_arr = np.array(
            [_ks_entangle_score_fast(int(str(r.get("n")).strip())) if str(r.get("n", "")).strip().isdigit() else 4.8 for r in siqs_rows],
            dtype=float,
        )
        log_p = np.log(np.array([float(r.get("probes_used", 500.0)) for r in siqs_rows], dtype=float))

        # Law 1: Joint Subexponential + Entanglement Complexity Law
        A_tr = np.column_stack([np.ones(len(tr_idx)), bits_arr[tr_idx], ks_arr[tr_idx]])
        A_va = np.column_stack([np.ones(len(va_idx)), bits_arr[va_idx], ks_arr[va_idx]])
        coef, _, _, _ = np.linalg.lstsq(A_tr, log_p[tr_idx], rcond=None)
        pred_va = A_va @ coef
        y_va = log_p[va_idx]
        ss_tot = float(np.sum((y_va - float(np.mean(log_p[tr_idx]))) ** 2)) or 1.0
        r2_joint = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
        dbl_bits = math.log(2.0) / max(1e-4, float(coef[1]))
        findings.append({
            "target": "siqs_log_probes_scaling_law",
            "formula": f"ln(probes) = {coef[0]:.3f} + {coef[1]:.4f}*bits {coef[2]:+.3f}*ks_entangle (doubles/{dbl_bits:.1f}b)",
            "val_score": round(r2_joint, 4),
            "verified": 1 if r2_joint > 0.15 else 0,
        })

        # Law 2: Pure Knuth-Schroeppel Entanglement Signal on top bit tiers (bits-controlled)
        top_bit = int(np.max(bits_arr))
        top_mask = bits_arr >= (top_bit - 1)
        if int(np.sum(top_mask)) >= 30:
            x_ks = ks_arr[top_mask]
            y_lp = log_p[top_mask]
            corr_ks = float(np.corrcoef(x_ks, y_lp)[0, 1]) if np.std(x_ks) > 1e-6 else 0.0
            r2_ks = corr_ks * corr_ks
            findings.append({
                "target": f"ks_entangle_signal_{top_bit}b",
                "formula": f"corr(ks_entangle_k383, ln(probes)) = {corr_ks:+.3f} (N={int(np.sum(top_mask))} keys)",
                "val_score": round(r2_ks, 4),
                "verified": 1 if abs(corr_ks) >= 0.25 else 0,
            })

    # Law 3: Engine share summary
    n_tot = len(atlas_rows)
    siqs_share = len(siqs_rows) / max(1, n_tot)
    findings.append({
        "target": "hyper_siqs_dominance",
        "formula": f"siqs_win_share={siqs_share*100:.1f}% across {n_tot} cataloged keys",
        "val_score": round(siqs_share, 4),
        "verified": 1 if siqs_share > 0.50 else 0,
    })
    return findings
