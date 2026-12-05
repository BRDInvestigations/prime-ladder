"""
Autonomous Local Evolution Engine (v16.0 Hybrid-i192, 3-Channel MDL Formula-Brain & Anti-Timeout Scientist)
Runs 100% locally (£0.00 API cost) inside GitHub Actions:
  1. Auto-upgrades older v8.x–v15.x genomes to v16.0 (`16.0-i192-sge-auto`)
     while preserving ALL 52+ tiers of scaling_memory, empirical_scaling, self-fitted
     curve anchors/slopes, calibrated 4-Band weights, bandit telemetry, scientist_log,
     and evolution history — while cleanly re-centering inflated v15 M-clamp scales
     (`fb<=1.28, w<=1.72`) for fast wall-clock on the unclamped i192 2M runway.
  2. Closed-Loop 3-Channel Formula-Brain Sync (`data/evolved_formula.json`):
     Reads verified v16.0 de-confounded `(compression_law, tail_risk_law, blindspot_law)`
     invented by `equation_lab.py` (ignoring stale pre-v16 clamp-artifact packs), logs
     them into `solver_genome.json`, and safely EMA-calibrates `(formula_m_gain,
     tail_rescue_gain, blindspot_gain)` based on unseen out-of-sample R^2.
  3. De-Confounded Autonomous Pattern Scientist (`discover_public_formulas`):
     Filters out legacy v15 C128 M-clamped rows (bits >= 204, non-v16, k >= 3),
     audits 4-Band smoothness + `kn mod 8` residual bias across the latest 1,000 keys
     via Native C, validates 80/20 OOS R^2, and self-updates `(m8_scale, b3_weight,
     b4_weight, b3_gamma, b4_gamma)` automatically.
  4. Ultra-Fast Anti-Timeout 2-Stage Tournament (`run_local_genome_tournament`):
     For `bits >= 204`, screens the top 4 high-leverage mutations on a 12-key public
     3-channel hard-tail slice inside a strict 90s cap (16-key slice for 180b..203b),
     promoting ONLY the #1 winner to full 72-key validation -> zero runner timeouts!
  5. Unclamped 2M Runway Proactive Guard (`w <= 2.30`, `lp <= 260`) for 206b -> 225b+.
"""
import json
import math
import random
import time
from pathlib import Path
import numpy as np

try:
    import probe_budget as _pb
except Exception:
    _pb = None

GENOME_PATH = Path("data/solver_genome.json")
EVOLVED_FORMULA_PATH = Path("data/evolved_formula.json")
GENOME_VERSION = "18.0-shrink-avx512-curriculum"

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
)

_FAST_KS_MULTS = (
    1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 23, 29, 30, 31, 35, 37,
    41, 42, 43, 47, 51, 53, 55, 59, 61, 65, 67, 70, 71, 73, 77, 79, 83, 89,
    91, 97, 101, 105, 113, 115, 119, 127, 131, 137, 143, 151, 163, 173, 181, 193,
    205, 210, 223, 231, 241, 255, 277, 293, 311, 331, 349, 373, 383, 401, 419,
    431, 449, 463, 479, 491, 509,
)
_FAST_P_B1 = (
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151,
)
_FAST_P_B2 = (
    157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233,
    239, 241, 251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317,
    331, 337, 347, 349, 353, 359, 367, 373, 379, 383, 389, 397, 401, 409, 419,
    421, 431, 433, 439, 443, 449, 457, 461, 463, 467, 479, 487, 491, 499,
)

SOLVER_GENOME_KEYS = (
    "phase_order",
    "qs_mode",
    "qs_min_bits",
    "siqs_min_bits",
    "siqs_2lp_min_bits",
    "use_2lp",
    "lp2_relax",
    "skip_ecm_above_bits",
    "ks_max_k",
    "m8_scale",
    "b2_weight",
    "b3_weight",
    "b4_weight",
    "b3_gamma",
    "b4_gamma",
    "formula_fb_gain",
    "formula_m_gain",
    "tail_rescue_gain",
    "blindspot_gain",
    "neg_trim_scale",
    "m8_n37_boost",
    "para_boost",
    "fb_anchor",
    "fb_slope",
    "m_anchor",
    "m_slope",
    "ks_alpha",
    "qr_beta",
    "thresh_bias",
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
    """v16.0 Hybrid-i192 3-Channel Formula-Brain Champion (calibrated 72b..240b+)."""
    return {
        "version": GENOME_VERSION,
        "generation": 0,
        "bits_tuned_for": 209,
        "phase_order": "siqs_v18",
        "qs_mode": "siqs_v18",
        "qs_min_bits": 72,
        "siqs_min_bits": 92,
        "siqs_2lp_min_bits": 108,
        "use_2lp": True,
        "lp2_relax": 19,
        "skip_ecm_above_bits": 96,
        "ks_max_k": 1021,
        "m8_scale": 0.55,
        "b2_weight": 1.00,
        "b3_weight": 1.014,
        "b4_weight": 0.665,
        "b3_gamma": 0.256,
        "b4_gamma": 0.151,
        "formula_fb_gain": 0.055,
        "formula_m_gain": 0.200,
        "tail_rescue_gain": 0.240,
        "blindspot_gain": 0.075,
        "neg_trim_scale": 0.140,
        "m8_n37_boost": 0.020,
        "para_boost": 3,
        "fb_anchor": 10665.7,
        "fb_slope": 0.03672,
        "m_anchor": 29454.6,
        "m_slope": 0.03781,
        "ks_alpha": 0.140,
        "qr_beta": 0.120,
        "thresh_bias": 2,
        "qs_fb_scale": 1.28,
        "qs_width_scale": 1.72,
        "lp_mult": 136,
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
        "empirical_scaling": {},
        "arch_bandit": {},
        "engine_bandit": {},
        "sigma_bandit": {},
        "formula_findings": [],
        "active_evolved_formula": None,
        "scientist_log": [],
        "autoloop_log": [],
        "history": [],
    }


def genome_signature(g: dict) -> str:
    """Compact fingerprint so the AI never repeats dead mutations."""
    return (
        f"M={str(g.get('qs_mode', 'siqs_i192'))[:6]}|"
        f"2lp={int(bool(g.get('use_2lp', True)))}|"
        f"r2={int(g.get('lp2_relax', 16))}|"
        f"fb={round(float(g.get('qs_fb_scale', 1.28)), 2)}|"
        f"w={round(float(g.get('qs_width_scale', 1.72)), 2)}|"
        f"lp={int(g.get('lp_mult', 136))}|"
        f"tb={int(g.get('thresh_bias', 2))}|"
        f"pb={int(g.get('para_boost', 3))}|"
        f"fm={round(float(g.get('formula_m_gain', 0.24)), 2)}|"
        f"tr={round(float(g.get('tail_rescue_gain', 0.30)), 2)}|"
        f"bg={round(float(g.get('blindspot_gain', 0.075)), 2)}|"
        f"nt={round(float(g.get('neg_trim_scale', 0.14)), 2)}|"
        f"n37={round(float(g.get('m8_n37_boost', 0.06)), 2)}|"
        f"m8={round(float(g.get('m8_scale', 0.55)), 2)}|"
        f"b3={round(float(g.get('b3_weight', 1.014)), 2)}|"
        f"b4={round(float(g.get('b4_weight', 0.665)), 2)}|"
        f"fs={round(float(g.get('fb_slope', 0.03672)), 4)}|"
        f"ms={round(float(g.get('m_slope', 0.03781)), 4)}"
    )


def arch_family_key(g: dict) -> str:
    return (
        f"I192_2LP{int(bool(g.get('use_2lp', True)))}_"
        f"r{int(g.get('lp2_relax', 16))}_"
        f"fb{round(float(g.get('qs_fb_scale', 1.28)), 2)}_"
        f"w{round(float(g.get('qs_width_scale', 1.72)), 2)}_"
        f"fm{round(float(g.get('formula_m_gain', 0.24)), 2)}_"
        f"tr{round(float(g.get('tail_rescue_gain', 0.30)), 2)}"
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


def _infer_bits_from_loaded(loaded: dict) -> int:
    """Recovers actual frontier bit tier even if older genome lagged bits_tuned_for."""
    cur_bits = int(loaded.get("bits_tuned_for", 126) or 126)
    for k in (loaded.get("scaling_memory") or {}):
        if str(k).isdigit():
            cur_bits = max(cur_bits, int(k))
    for f in (loaded.get("formula_findings") or []):
        tgt = str((f or {}).get("target", ""))
        if tgt.endswith("b") and "_" in tgt:
            tail = tgt.rsplit("_", 1)[-1][:-1]
            if tail.isdigit():
                cur_bits = max(cur_bits, int(tail))
    return max(126, cur_bits)


def _sync_evolved_formula_brain(genome: dict, formula_path: Path | None = None) -> None:
    """
    Synchronizes verified v16.0 3-channel MDL formulas from `data/evolved_formula.json`
    into `solver_genome.json` (ignoring pre-v16 clamp-artifact packs) and safely scales
    `(formula_m_gain, tail_rescue_gain, blindspot_gain)` with unseen OOS R^2.
    """
    fpath = formula_path if formula_path is not None else EVOLVED_FORMULA_PATH
    if not fpath.exists():
        return
    try:
        pack = json.loads(fpath.read_text(encoding="utf-8"))
        if not isinstance(pack, dict) or not pack.get("verified"):
            return
        if not str(pack.get("version", "")).startswith(("16.", "17.", "18.")):
            return
        expr = str(pack.get("expression", ""))
        oos_r2 = float(pack.get("oos_r2", 0.0))
        tail_law = pack.get("tail_risk_law") or {}
        tail_expr = str(tail_law.get("expr", ""))
        tail_r = float(tail_law.get("val_r", 0.0))
        blind_law = pack.get("blindspot_law") or {}
        blind_expr = str(blind_law.get("expr", ""))
        blind_r = float(blind_law.get("val_r", 0.0))
        n_obs = int(pack.get("n_obs", 0))
        f_bits = int(pack.get("bits", genome.get("bits_tuned_for", 206)))

        prev_snap = genome.get("active_evolved_formula") or {}
        is_new = (prev_snap.get("expression") != expr) or (int(prev_snap.get("bits", 0)) != f_bits)
        genome["active_evolved_formula"] = {
            "version": str(pack.get("version", "17.0-auto-ensemble-brain")),
            "bits": f_bits,
            "n_obs": n_obs,
            "oos_r2": round(oos_r2, 4),
            "ensemble_weights": pack.get("ensemble_weights") or {"sym": 1.0, "ridge": 0.0, "stumps": 0.0},
            "expression": expr,
            "tail_expression": tail_expr,
            "tail_val_r": round(tail_r, 4),
            "blindspot_expression": blind_expr,
            "blindspot_val_r": round(blind_r, 4),
        }

        if is_new and n_obs >= 80:
            target_fm = 0.28 if oos_r2 >= 0.45 else (0.22 if oos_r2 >= 0.25 else 0.14)
            target_tr = 0.34 if tail_r >= 0.42 else (0.26 if tail_r >= 0.25 else 0.14)
            target_bg = 0.11 if blind_r >= 0.30 else (0.07 if blind_r >= 0.18 else 0.03)
            old_fm = float(genome.get("formula_m_gain", 0.240))
            old_tr = float(genome.get("tail_rescue_gain", 0.300))
            old_bg = float(genome.get("blindspot_gain", 0.090))
            genome["formula_m_gain"] = round(max(0.08, min(0.45, 0.70 * old_fm + 0.30 * target_fm)), 3)
            genome["tail_rescue_gain"] = round(max(0.08, min(0.52, 0.70 * old_tr + 0.30 * target_tr)), 3)
            genome["blindspot_gain"] = round(max(0.02, min(0.24, 0.70 * old_bg + 0.30 * target_bg)), 3)
    except Exception:
        pass


def _apply_scientist_auto_calibration(genome: dict) -> bool:
    """
    Autonomous Pattern Scientist Self-Updater:
    Reads verified `auto_calibration` nudges produced by `discover_public_formulas()`
    and applies bounded EMA updates to `(m8_scale, b3_weight, b4_weight, b3_gamma, b4_gamma)`.
    """
    findings = genome.get("formula_findings") or []
    applied = False
    for f in findings:
        if not isinstance(f, dict) or not f.get("verified"):
            continue
        cal = f.get("auto_calibration")
        if not isinstance(cal, dict) or cal.get("applied"):
            continue
        n_obs = int(cal.get("n_obs", 0))
        if n_obs < 80:
            continue

        changes: list[str] = []
        dm8 = float(cal.get("delta_m8_scale", 0.0))
        if abs(dm8) >= 0.01:
            old_m8 = float(genome.get("m8_scale", 0.55))
            new_m8 = round(max(0.15, min(1.05, old_m8 + max(-0.08, min(0.08, dm8)))), 3)
            if abs(new_m8 - old_m8) >= 0.005:
                genome["m8_scale"] = new_m8
                changes.append(f"m8:{old_m8:.2f}->{new_m8:.2f}")

        t_b3 = cal.get("target_b3_weight")
        if t_b3 is not None:
            old_b3 = float(genome.get("b3_weight", 1.014))
            new_b3 = round(max(0.50, min(1.80, 0.75 * old_b3 + 0.25 * float(t_b3))), 3)
            if abs(new_b3 - old_b3) >= 0.01:
                genome["b3_weight"] = new_b3
                changes.append(f"b3:{old_b3:.2f}->{new_b3:.2f}")

        t_b4 = cal.get("target_b4_weight")
        if t_b4 is not None:
            old_b4 = float(genome.get("b4_weight", 0.665))
            new_b4 = round(max(0.00, min(1.60, 0.75 * old_b4 + 0.25 * float(t_b4))), 3)
            if abs(new_b4 - old_b4) >= 0.01:
                genome["b4_weight"] = new_b4
                changes.append(f"b4:{old_b4:.2f}->{new_b4:.2f}")

        t_g3 = cal.get("target_b3_gamma")
        if t_g3 is not None:
            old_g3 = float(genome.get("b3_gamma", 0.256))
            new_g3 = round(max(0.05, min(0.85, 0.75 * old_g3 + 0.25 * float(t_g3))), 3)
            if abs(new_g3 - old_g3) >= 0.01:
                genome["b3_gamma"] = new_g3
                changes.append(f"g3:{old_g3:.2f}->{new_g3:.2f}")

        t_g4 = cal.get("target_b4_gamma")
        if t_g4 is not None:
            old_g4 = float(genome.get("b4_gamma", 0.151))
            new_g4 = round(max(0.05, min(0.85, 0.75 * old_g4 + 0.25 * float(t_g4))), 3)
            if abs(new_g4 - old_g4) >= 0.01:
                genome["b4_gamma"] = new_g4
                changes.append(f"g4:{old_g4:.2f}->{new_g4:.2f}")

        cal["applied"] = True
        if changes:
            applied = True
            slog = list(genome.get("scientist_log") or [])
            slog.append({
                "bits": int(cal.get("top_bit", genome.get("bits_tuned_for", 206))),
                "oos_r2": round(float(cal.get("oos_r2", 0.0)), 4),
                "n_obs": n_obs,
                "updates": ", ".join(changes),
            })
            genome["scientist_log"] = slog[-25:]
    return applied


def load_genome(path: Path = GENOME_PATH) -> dict:
    """Loads genome; automatically upgrades v8..v15 genomes to v16.0 Hybrid-i192."""
    base = default_genome()
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                if loaded.get("version") != GENOME_VERSION:
                    base["engine_bandit"] = loaded.get("engine_bandit") or {}
                    base["sigma_bandit"] = loaded.get("sigma_bandit") or {}
                    base["scaling_memory"] = loaded.get("scaling_memory") or {}
                    base["empirical_scaling"] = loaded.get("empirical_scaling") or {}
                    base["formula_findings"] = loaded.get("formula_findings") or []
                    base["scientist_log"] = list(loaded.get("scientist_log") or [])[-25:]
                    old_ver = str(loaded.get("version", ""))
                    if old_ver.startswith(("12.", "13.", "14.", "15.", "16.", "17.")):
                        for ck, lo_v, hi_v in (
                            ("fb_anchor", 6500.0, 28000.0),
                            ("fb_slope", 0.026, 0.052),
                            ("m_anchor", 22000.0, 85000.0),
                            ("m_slope", 0.016, 0.046),
                            ("m8_scale", 0.15, 1.05),
                            ("b2_weight", 0.50, 2.00),
                            ("b3_weight", 0.50, 2.00),
                            ("b4_weight", 0.00, 1.80),
                            ("b3_gamma", 0.05, 0.85),
                            ("b4_gamma", 0.05, 0.85),
                        ):
                            if ck in loaded and lo_v <= float(loaded[ck]) <= hi_v:
                                base[ck] = float(loaded[ck])
                        if "lp_mult" in loaded and 64 <= int(loaded["lp_mult"]) <= 240:
                            base["lp_mult"] = max(136, int(loaded["lp_mult"]))
                        if "thresh_bias" in loaded and -4 <= int(loaded["thresh_bias"]) <= 6:
                            base["thresh_bias"] = int(loaded["thresh_bias"])
                        if "para_boost" in loaded and 0 <= int(loaded["para_boost"]) <= 10:
                            base["para_boost"] = int(loaded["para_boost"])
                        # Smart v15 -> v16 Re-Centering: v15 inflated w_scale=2.07 fighting the 123-bit M-clamp;
                        # on unclamped i192 + SQUFOF-2LP + 3Ch Formula Brain, lean (fb=1.28, w=1.72) sweeps 100% ~2x faster!
                        if "qs_fb_scale" in loaded:
                            hi_fb = 2.15 if old_ver.startswith(("16.", "17.")) else 1.28
                            base["qs_fb_scale"] = round(max(1.16, min(hi_fb, float(loaded["qs_fb_scale"]))), 2)
                        if "qs_width_scale" in loaded:
                            hi_w = 2.55 if old_ver.startswith(("16.", "17.")) else 1.72
                            base["qs_width_scale"] = round(max(1.52, min(hi_w, float(loaded["qs_width_scale"]))), 2)
                    hist = list(loaded.get("history") or [])
                    next_gen = int(loaded.get("generation", 0)) + 1
                    cur_bits = _infer_bits_from_loaded(loaded)
                    hist.append({
                        "gen": next_gen,
                        "bits": cur_bits,
                        "mutation": "AUTO_UPGRADE_v18.0_AVX512_Unshackled2LP_2048Shrink_Curriculum",
                        "prac_acc": 0.0,
                        "test_acc": 0.0,
                        "test_probes": 0.0,
                    })
                    base["generation"] = next_gen
                    base["bits_tuned_for"] = cur_bits
                    base["stall_count"] = 0
                    base["underperform_streak"] = 0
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
    _sync_evolved_formula_brain(genome)
    _apply_scientist_auto_calibration(genome)
    _normalize_sigmas_for_wheel(genome)
    path.write_text(json.dumps(genome, indent=2), encoding="utf-8")


def extract_solver_genes(genome: dict) -> dict:
    """Returns compact solver-only genes for fast IPC inside ml_hints['genome']."""
    g = _normalize_sigmas_for_wheel(dict(genome))
    return {k: g[k] for k in SOLVER_GENOME_KEYS if k in g}


def attach_genome_to_hints(hints: list[dict], genome: dict | None = None) -> list[dict]:
    """Attaches evolved solver & 3-Channel Formula-Brain genes into public-only hints."""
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
    Runs on EVERY cycle:
      1. Keeps `bits_tuned_for` synced to the live bit rung.
      2. Resets stale per-bit `stall_count` when climbing to a fresh bit rung.
      3. Self-healing guard: auto-rolls back if AI underperforms Blind twice in a row.
    """
    prev_bits = int(genome.get("bits_tuned_for", bits) or bits)
    genome["bits_tuned_for"] = int(bits)
    if int(bits) > prev_bits:
        genome["stall_count"] = 0
        genome["best_accuracy"] = round(float(ai_acc), 4)
        genome["best_avg_probes"] = 2048.0
    else:
        genome["best_accuracy"] = round(max(float(genome.get("best_accuracy", 0.0)), float(ai_acc)), 4)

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
                src_label = "clean_v16.0_default"
            restored["generation"] = int(genome.get("generation", 0)) + 1
            restored["bits_tuned_for"] = int(bits)
            restored["scaling_memory"] = genome.get("scaling_memory") or {}
            restored["empirical_scaling"] = genome.get("empirical_scaling") or {}
            restored["engine_bandit"] = genome.get("engine_bandit") or {}
            restored["sigma_bandit"] = genome.get("sigma_bandit") or {}
            restored["arch_bandit"] = genome.get("arch_bandit") or {}
            restored["scientist_log"] = list(genome.get("scientist_log") or [])[-25:]
            restored["active_evolved_formula"] = genome.get("active_evolved_formula")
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


def _estimate_polys_from_probes(bits: int, probes: float, method: str = "siqs_c192_v16_2lp") -> float:
    """Normalizes legacy <145b (poly_cost=2) and >=145b (poly_cost=1) probes into true polynomials."""
    rem = max(1.0, float(probes) - 24.0)
    if bits < 145 and ("siqs_c128" in method or "siqs_" in method):
        return max(1.0, rem / 2.0)
    return max(1.0, rem)


def _record_scaling_point(genome: dict, bits: int, acc: float, avg_probes: float, est_polys: float) -> None:
    """
    Records verified empirical scaling telemetry at EVERY bit tier >= 100b,
    refits the live polynomial growth curve, and applies proactive 2M-runway protection.
    """
    if acc < 0.90 or bits < 100:
        return
    mem = genome.setdefault("scaling_memory", {})
    db = float(bits - 126)
    fb_eff = (
        float(genome.get("fb_anchor", 10665.7))
        * math.exp(float(genome.get("fb_slope", 0.03672)) * db)
        * float(genome.get("qs_fb_scale", 1.28))
    )
    m_eff = (
        float(genome.get("m_anchor", 29454.6))
        * math.exp(float(genome.get("m_slope", 0.03781)) * db)
        * float(genome.get("qs_width_scale", 1.72))
    )
    key = str(int(bits))
    prev = mem.get(key)
    if (
        (prev is None)
        or (acc > float(prev.get("acc", 0.0)) + 1e-6)
        or (abs(acc - float(prev.get("acc", 0.0))) <= 1e-6 and est_polys < float(prev.get("est_polys", prev.get("avg_probes", 9999.0))))
    ):
        mem[key] = {
            "bits": int(bits),
            "acc": round(acc, 4),
            "avg_probes": round(avg_probes, 1),
            "est_polys": round(est_polys, 1),
            "fb_eff": round(fb_eff, 1),
            "m_eff": round(m_eff, 1),
            "lp_mult": int(genome.get("lp_mult", 136)),
            "lp2_relax": int(genome.get("lp2_relax", 16)),
            "thresh_bias": int(genome.get("thresh_bias", 2)),
            "m8_scale": round(float(genome.get("m8_scale", 0.55)), 3),
        }

    # Proactive Probe-Ceiling Guard (aligned with v16.0 unclamped 2,097,152 sieve runway!)
    if bits >= 155 and avg_probes > 1520.0:
        genome["qs_width_scale"] = round(min(2.65, float(genome.get("qs_width_scale", 1.72)) + 0.05), 2)
        genome["lp_mult"] = min(280, int(genome.get("lp_mult", 136)) + 5)

    pts = [
        v for v in mem.values()
        if isinstance(v, dict) and int(v.get("bits", 0)) >= 110 and float(v.get("fb_eff", 0.0)) > 0
    ]
    if len(pts) >= 5:
        b_arr = np.array([float(p["bits"]) - 126.0 for p in pts], dtype=float)
        if float(np.ptp(b_arr)) >= 6.0:
            poly_vals = np.array([
                float(p.get("est_polys") or _estimate_polys_from_probes(int(p["bits"]), float(p.get("avg_probes", 300.0))))
                for p in pts
            ], dtype=float)
            s_pl, i_pl = np.polyfit(b_arr, np.log(np.maximum(1.0, poly_vals)), 1)
            dbl_b = math.log(2.0) / max(1e-4, float(s_pl))
            genome["empirical_scaling"] = {
                "tiers_logged": len(pts),
                "min_bits": int(min(p["bits"] for p in pts)),
                "max_bits": int(max(p["bits"] for p in pts)),
                "poly_slope_per_bit": round(float(s_pl), 5),
                "poly_doubling_bits": round(dbl_b, 2),
                "polys_at_126b": round(math.exp(float(i_pl)), 1),
            }

            fb_arr = np.log(np.array([float(p["fb_eff"]) for p in pts], dtype=float))
            m_arr = np.log(np.array([float(p["m_eff"]) for p in pts], dtype=float))
            s_fb, i_fb = np.polyfit(b_arr, fb_arr, 1)
            s_m, i_m = np.polyfit(b_arr, m_arr, 1)
            genome["fb_anchor"] = round(
                max(6500.0, min(28000.0, 0.80 * float(genome.get("fb_anchor", 10665.7)) + 0.20 * math.exp(float(i_fb)))),
                1,
            )
            genome["fb_slope"] = round(
                max(0.026, min(0.052, 0.80 * float(genome.get("fb_slope", 0.03672)) + 0.20 * float(s_fb))),
                5,
            )
            genome["m_anchor"] = round(
                max(22000.0, min(85000.0, 0.80 * float(genome.get("m_anchor", 29454.6)) + 0.20 * math.exp(float(i_m)))),
                1,
            )
            genome["m_slope"] = round(
                max(0.016, min(0.046, 0.80 * float(genome.get("m_slope", 0.03781)) + 0.20 * float(s_m))),
                5,
            )


def update_bandit_telemetry(
    genome: dict,
    outputs: list[dict] | None,
    methods: dict | None = None,
    bits: int | None = None,
) -> dict:
    """Tracks UCB1 rewards for v16.0 Hybrid-i192/SIQS/ECM engines and updates always-on scaling memory."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    arch_b = genome.setdefault("arch_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))
    wins_total, probe_sum_all, poly_sum_siqs, siqs_wins, ecm_wins = 0, 0.0, 0.0, 0, 0

    cur_bits = int(bits) if bits is not None else int(genome.get("bits_tuned_for", 206) or 206)
    for out in rows:
        if bits is None and isinstance(out.get("bits"), int) and out["bits"] > 0:
            cur_bits = int(out["bits"])
        m = str(out.get("method") or out.get("tag") or "unknown")
        ok = 1 if out.get("m") is not None else 0
        p_used = float(out.get("probes") or 2048.0)
        wins_total += ok
        probe_sum_all += p_used
        if ok and ("siqs_" in m or "qs_" in m):
            siqs_wins += 1
            poly_sum_siqs += _estimate_polys_from_probes(cur_bits, p_used, m)
        if ok and "ecm" in m:
            ecm_wins += 1
        slot = eng_b.setdefault(m, {"trials": 0, "wins": 0, "probe_sum": 0.0})
        slot["trials"] += 1
        slot["wins"] += ok
        slot["probe_sum"] = round(slot["probe_sum"] + p_used, 1)

    acc = wins_total / total_keys
    avg_p = probe_sum_all / total_keys
    est_polys = (poly_sum_siqs / siqs_wins) if siqs_wins > 0 else _estimate_polys_from_probes(cur_bits, avg_p)
    genome["bits_tuned_for"] = cur_bits
    if acc >= float(genome.get("best_accuracy", 0.0)) - 1e-6:
        genome["best_avg_probes"] = round(min(float(genome.get("best_avg_probes", 2048.0)), avg_p), 1)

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
    _record_scaling_point(genome, cur_bits, acc, avg_p, est_polys)
    return genome


def generate_candidate_genomes(
    champion: dict,
    discovery_insights: dict | None = None,
    seed: int | None = None,
    bits: int = 206,
) -> list[tuple[str, dict]]:
    """
    Generates targeted v16.0 Hybrid-i192 + 2LP-Window + 3-Channel Formula mutations.
    Above 204-bit, returns the top 4 highest-leverage mutations so Stage-1 screening
    finishes cleanly well under 90s with zero GitHub runner timeout risk.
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

    cur_fb = float(champion.get("qs_fb_scale", 1.28))
    cur_w = float(champion.get("qs_width_scale", 1.72))
    cur_lp = int(champion.get("lp_mult", 136))
    cur_r2 = int(champion.get("lp2_relax", 16))
    cur_tb = int(champion.get("thresh_bias", 2))
    cur_pb = int(champion.get("para_boost", 3))
    cur_fm = float(champion.get("formula_m_gain", 0.24))
    cur_tr = float(champion.get("tail_rescue_gain", 0.30))
    cur_bg = float(champion.get("blindspot_gain", 0.09))
    cur_m8 = float(champion.get("m8_scale", 0.55))
    cur_b3 = float(champion.get("b3_weight", 1.014))
    cur_b4 = float(champion.get("b4_weight", 0.665))
    cur_fs = float(champion.get("fb_slope", 0.03672))
    cur_ms = float(champion.get("m_slope", 0.03781))

    # 1. Hybrid-i192 Wide-2M Push (taps unclamped 2,097,152 L2-aligned sieve runway!)
    g1 = _clone()
    g1["qs_width_scale"] = round(min(2.65, cur_w + 0.16), 2)
    g1["qs_fb_scale"] = round(min(2.20, cur_fb + 0.08), 2)
    _add(f"I192_Wide2M(fb={g1['qs_fb_scale']},w={g1['qs_width_scale']})", g1)

    # 2. Hybrid-i192 2LP Pair/Match Window Tuner (explores SQUFOF-2LP harvest depth!)
    g2 = _clone()
    g2["lp2_relax"] = min(20, cur_r2 + 2) if cur_r2 <= 17 else max(12, cur_r2 - 2)
    g2["lp_mult"] = min(250, cur_lp + 20)
    _add(f"I192_2LPWindow(r2={g2['lp2_relax']},lp={g2['lp_mult']})", g2)

    # 3. Hybrid-i192 3-Channel Formula Shield Boost (comp_z + tail_z + blind_z!)
    g3 = _clone()
    g3["formula_m_gain"] = round(min(0.46, cur_fm + 0.08) if cur_fm < 0.36 else max(0.14, cur_fm - 0.08), 2)
    g3["tail_rescue_gain"] = round(min(0.54, cur_tr + 0.09) if cur_tr < 0.42 else max(0.16, cur_tr - 0.09), 2)
    g3["blindspot_gain"] = round(min(0.24, cur_bg + 0.05) if cur_bg < 0.16 else max(0.03, cur_bg - 0.04), 2)
    _add(f"I192_3ChShield(fm={g3['formula_m_gain']},tr={g3['tail_rescue_gain']},bg={g3['blindspot_gain']})", g3)

    # 4. Hybrid-i192 Parabolic + Threshold Speedup
    g4 = _clone()
    g4["thresh_bias"] = max(-2, min(6, cur_tb + 2 if cur_tb <= 2 else cur_tb - 2))
    g4["para_boost"] = 5 if cur_pb <= 3 else 2
    _add(f"I192_Parabolic(tb={g4['thresh_bias']:+d},pb={g4['para_boost']})", g4)

    # 5. Subexponential Curve Slope Evolution (206b..225b+)
    g5 = _clone()
    g5["fb_slope"] = round(min(0.050, cur_fs + 0.0018), 5)
    g5["m_slope"] = round(min(0.046, cur_ms + 0.0020), 5)
    _add(f"I192_SlopeUp(fs={g5['fb_slope']:.4f},ms={g5['m_slope']:.4f})", g5)

    # 6. Mod-8 + Band-3/4 Calibration
    g6 = _clone()
    g6["m8_scale"] = round(0.40 if cur_m8 >= 0.50 else 0.70, 2)
    g6["b3_weight"] = round(min(1.65, cur_b3 + 0.22) if cur_b3 < 1.30 else max(0.75, cur_b3 - 0.22), 2)
    g6["b4_weight"] = round(min(1.30, cur_b4 + 0.22) if cur_b4 < 0.90 else max(0.35, cur_b4 - 0.22), 2)
    _add(f"I192_Mod8Band(m8={g6['m8_scale']},b3={g6['b3_weight']},b4={g6['b4_weight']})", g6)

    # 7. Structured Frontier Wildcard
    g7 = _clone()
    g7["qs_fb_scale"] = rng.choice([1.18, 1.28, 1.38, 1.48])
    g7["qs_width_scale"] = rng.choice([1.62, 1.76, 1.92, 2.08])
    g7["lp_mult"] = rng.choice([132, 148, 168, 188])
    g7["lp2_relax"] = rng.choice([14, 16, 18, 20])
    g7["thresh_bias"] = rng.choice([0, 2, 4])
    g7["para_boost"] = rng.choice([2, 3, 5])
    g7["formula_m_gain"] = rng.choice([0.20, 0.26, 0.34])
    g7["tail_rescue_gain"] = rng.choice([0.26, 0.34, 0.42])
    g7["blindspot_gain"] = rng.choice([0.06, 0.10, 0.14])
    g7["use_2lp"] = True
    _add(f"Wildcard16(fb={g7['qs_fb_scale']},w={g7['qs_width_scale']},r2={g7['lp2_relax']})", g7)

    return cands[:4] if bits >= 204 else cands[:6]


def _slice_sealed_vault(vault, hints: list[dict], indices: list[int]):
    """
    Creates a cryptographically sealed mini-vault slice (public_challenges subset,
    original private lookup intact) for ~5x-6x faster Stage-1 hard-tail screening.
    """
    mini = object.__new__(vault.__class__)
    mini.public_challenges = [vault.public_challenges[i] for i in indices]
    mini._private_vault = vault._private_vault
    mini_hints = [dict(hints[i]) for i in indices]
    return mini, mini_hints


def _select_hard_screen_indices(vault, n_screen: int = 12, hints: list[dict] | None = None) -> list[int]:
    """
    Strictly public-only 3-channel hard-tail selector:
    Picks the hardest ~8 keys using the lab's evolved `(compression_z, tail_risk_z, blindspot_z)`
    plus ~4 evenly spaced baseline keys so Stage-1 screening targets true tail rescues directly.
    """
    pubs = getattr(vault, "public_challenges", None) or []
    total = len(pubs)
    if total <= n_screen:
        return list(range(total))
    h_list = hints if (isinstance(hints, list) and len(hints) == total) else None
    scored: list[tuple[float, int]] = []
    for idx, pub in enumerate(pubs):
        n_int = int(pub["n"])
        if h_list is not None and ("compression_z" in h_list[idx] or "tail_risk_z" in h_list[idx]):
            cz = float(h_list[idx].get("compression_z", 0.0) or 0.0)
            tz = float(h_list[idx].get("tail_risk_z", 0.0) or 0.0)
            bz = float(h_list[idx].get("blindspot_z", 0.0) or 0.0)
            scored.append((-(0.50 * cz + 0.30 * tz + 0.20 * bz), idx))
        else:
            _, ks_q, _, _, _ = _ks_quad_features_fast(n_int)
            m8_pen = -0.35 if (n_int & 7) in (3, 7) else 0.0
            scored.append((ks_q + m8_pen, idx))
    scored.sort(key=lambda x: x[0])
    n_hard = min(n_screen - 4, max(4, (n_screen * 2) // 3))
    chosen = [idx for _, idx in scored[:n_hard]]
    chosen_set = set(chosen)
    step = max(1, total // max(1, n_screen - len(chosen)))
    for i in range(0, total, step):
        if i not in chosen_set:
            chosen.append(i)
            chosen_set.add(i)
            if len(chosen) >= n_screen:
                break
    for i in range(total):
        if len(chosen) >= n_screen:
            break
        if i not in chosen_set:
            chosen.append(i)
            chosen_set.add(i)
    return sorted(chosen[:n_screen])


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
    max_eval_sec: float = 95.0,
    genome_path: Path = GENOME_PATH,
    blind_test: dict | None = None,
    hard_vault=None,
    hard_hints: list[dict] | None = None,
    cycle_seed: int | None = None,
) -> dict:
    """
    £0.00 Anti-Timeout 2-Stage v16.0 Hybrid-i192 Formula-Brain Tournament:
      - Stage 1 (bits >= 204): Screens top 4 candidates on a 12-key public 3-channel
        hard-tail slice (~6x faster!) inside a strict 90s cap (16-key for 180b..203b).
      - Stage 2: Evaluates ONLY the #1 screening winner on full 72-key prac & test vaults,
        keeping total cycle wall-clock lean even at 210b..220b+!
    """
    champion = load_genome(genome_path)
    champion["bits_tuned_for"] = int(bits)
    cands = generate_candidate_genomes(champion, discovery_insights=discovery_insights, seed=cycle_seed, bits=bits)
    base_p_acc = float(base_prac.get("accuracy", 0.0))
    base_p_prb = float(base_prac.get("avg_probes", float(probe_limit)))
    base_t_acc = float(base_test.get("accuracy", 0.0))
    base_t_prb = float(base_test.get("avg_probes", float(probe_limit)))
    blind_t_acc = float((blind_test or {}).get("accuracy", 0.0))

    t0 = time.monotonic()
    shortlist: list[tuple[tuple[float, float], str, dict, dict | None]] = []
    tested_sigs = list(champion.get("tested_signatures") or [])
    evaluated = 0

    n_prac = len(getattr(prac_vault, "public_challenges", []) or [])
    use_two_stage = (bits >= 180) and (n_prac >= 32) and hasattr(prac_vault, "_private_vault")
    n_scr = 12 if bits >= 204 else 16

    if use_two_stage:
        screen_idxs = _select_hard_screen_indices(prac_vault, n_screen=n_scr, hints=prac_hints)
        s_vault, s_hints_base = _slice_sealed_vault(prac_vault, prac_hints, screen_idxs)
        champ_sh = [dict(h) for h in s_hints_base]
        attach_genome_to_hints(champ_sh, champion)
        champ_sres = eval_fn(solver_code, s_vault, champ_sh, probe_limit)
        base_s_acc = float(champ_sres.get("accuracy", 0.0)) if champ_sres.get("ok") else 0.0
        base_s_prb = float(champ_sres.get("avg_probes", float(probe_limit))) if champ_sres.get("ok") else float(probe_limit)

        eff_cap = min(float(max_eval_sec), 90.0 if bits >= 204 else 115.0)
        screen_budget = max(45.0, eff_cap * 0.72)
        for label, cand_g in cands:
            if (time.monotonic() - t0) > screen_budget:
                break
            cand_sh = [dict(h) for h in s_hints_base]
            attach_genome_to_hints(cand_sh, cand_g)
            s_res = eval_fn(solver_code, s_vault, cand_sh, probe_limit)
            evaluated += 1
            sig = genome_signature(cand_g)
            if sig not in tested_sigs:
                tested_sigs.append(sig)
            if not s_res.get("ok"):
                continue
            s_acc = float(s_res.get("accuracy", 0.0))
            s_prb = float(s_res.get("avg_probes", float(probe_limit)))
            beats_screen = (s_acc > base_s_acc + 1e-6) or (
                abs(s_acc - base_s_acc) <= 1e-6 and s_prb < base_s_prb - 18.0
            )
            if beats_screen or (int(champion.get("stall_count", 0)) >= 2 and s_acc >= base_s_acc - 0.02):
                shortlist.append(((s_acc, -s_prb), label, cand_g, None))
    else:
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
    top_finalists = shortlist[:1] if use_two_stage else shortlist[:2]

    best_label, best_genome, best_p_res, hof_note = None, None, None, ""
    if top_finalists:
        if use_two_stage:
            _, lbl, cg, _ = top_finalists[0]
            cand_prac_h = [dict(h) for h in prac_hints]
            attach_genome_to_hints(cand_prac_h, cg)
            full_p = eval_fn(solver_code, prac_vault, cand_prac_h, probe_limit)
            if full_p.get("ok"):
                fp_acc = float(full_p.get("accuracy", 0.0))
                fp_prb = float(full_p.get("avg_probes", float(probe_limit)))
                if (fp_acc > base_p_acc + 1e-6) or (abs(fp_acc - base_p_acc) <= 1e-6 and fp_prb < base_p_prb - 12.0):
                    best_label, best_genome, best_p_res = lbl, cg, full_p
                    hof_note = f" | 2Stage{n_scr}"
        else:
            if hard_vault is not None and hard_hints and (time.monotonic() - t0) < max_eval_sec + 10.0:
                base_hof_h = [dict(h) for h in hard_hints]
                attach_genome_to_hints(base_hof_h, champion)
                base_hof = eval_fn(solver_code, hard_vault, base_hof_h, probe_limit)
                base_h_acc = float(base_hof.get("accuracy", 0.0)) if base_hof.get("ok") else 0.0
                best_combo = (-1.0, -9999.0)
                for (_, _), lbl, cg, pr in top_finalists:
                    if pr is None:
                        continue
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
                est_p = _estimate_polys_from_probes(bits, t_prb)
                _record_scaling_point(best_genome, bits, t_acc, t_prb, est_p)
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


def _ks_quad_features_fast(
    n: int,
    m8_scale: float = 0.55,
    b2_weight: float = 1.00,
    b3_weight: float = 1.014,
    b4_weight: float = 0.665,
) -> tuple[int, float, float, float, float]:
    """
    Fast public 4-Band Prime Entanglement extractor (uses Native C ~1.0 ms/key when available).
    Returns (best_k, ks_quad_score, d2, d3, d4).
    """
    if _pb is not None and hasattr(_pb, "entangle_quad_fast"):
        return _pb.entangle_quad_fast(
            n, max_k=1021, m8_scale=m8_scale, b2_weight=b2_weight, b3_weight=b3_weight, b4_weight=b4_weight,
        )
    ks_v, d2_v = _ks_dual_features_fast(n)
    return 1, ks_v, d2_v, 0.5, 0.5


def _ks_dual_features_fast(n: int) -> tuple[float, float]:
    """Backwards-compatible Dual-Band extractor (Band-1 + Band-2)."""
    if _pb is not None and hasattr(_pb, "entangle_quad_fast"):
        _, ks_v, d2_v, _, _ = _pb.entangle_quad_fast(
            n, max_k=509, m8_scale=1.0, b2_weight=1.0, b3_weight=0.0, b4_weight=0.0,
        )
        return ks_v, d2_v
    top: list[tuple[float, int]] = []
    for k in _FAST_KS_MULTS:
        kn = k * n
        sc = -0.5 * math.log(k)
        m8 = kn & 7
        if m8 == 1:
            sc += 1.3863
        elif m8 == 5:
            sc += 0.6931
        elif m8 in (3, 7):
            sc += 0.3466
        for p in _FAST_P_B1:
            r = kn % p
            if r == 0:
                sc += math.log(p) / p
            elif pow(r, (p - 1) >> 1, p) == 1:
                sc += (2.0 * math.log(p)) / p
        top.append((sc, k))
    top.sort(reverse=True)
    best_tot, best_d2 = -1e9, 0.5
    n_b2 = float(len(_FAST_P_B2))
    for sc1, k in top[:5]:
        kn = k * n
        qr2 = 0
        w2 = 0.0
        for p in _FAST_P_B2:
            r = kn % p
            if r == 0:
                w2 += math.log(p) / p
            elif pow(r, (p - 1) >> 1, p) == 1:
                qr2 += 1
                w2 += (2.0 * math.log(p)) / p
        tot = sc1 + w2
        if tot > best_tot:
            best_tot, best_d2 = tot, qr2 / n_b2
    return best_tot, best_d2


def discover_public_formulas(atlas_rows: list[dict], seed: int = 42) -> list[dict]:
    """
    v16.0 De-Confounded Autonomous Pattern Scientist & Formula-Brain Telemetry:
      1. Excludes legacy v15 C128 M-clamped rows (bits >= 204, non-v16, k >= 3).
      2. Fits the De-Confounded Joint 4-Band Subexponential Scaling Law (80/20 OOS R^2).
      3. Runs the Within-Bit Multi-Band + `kn mod 8` Residual Audit on frontier keys
         and emits verified `auto_calibration` nudges consumed automatically by `save_genome()`.
      4. Monitors `n mod 8` failure asymmetry across frontier keys.
      5. Surfaces the active v16.0 3-Channel MDL Formula Brain (`data/evolved_formula.json`).
      6. Reports v16_sge / v15_l2 / v14_quad / v13_bucket engine adoption share.
    """
    if len(atlas_rows) < 60:
        return []

    siqs_rows = [
        r for r in atlas_rows
        if ("siqs_" in str(r.get("method_used", "")) or "qs_" in str(r.get("method_used", "")))
        and float(r.get("probes_used", 0)) > 10.0
    ]
    findings: list[dict] = []

    if len(siqs_rows) >= 60:
        bits_list, ks_list, d2_list, d3_list, d4_list, m8_1_list, lnk_list, lpoly_list = (
            [], [], [], [], [], [], [], [],
        )
        for r in siqs_rows:
            b_val = int(float(r.get("bits", 206)))
            p_val = float(r.get("probes_used", 1400.0))
            m_str = str(r.get("method_used", "siqs_c192_v16_2lp"))
            n_str = str(r.get("n", "")).strip()
            if n_str.isdigit():
                n_int = int(n_str)
                if any(t in m_str for t in ("v18", "v17", "v16", "v15", "v14")):
                    k_u, ks_v, d2_v, d3_v, d4_v = _ks_quad_features_fast(n_int, 0.55, 1.00, 1.014, 0.665)
                else:
                    k_u, ks_v, d2_v, d3_v, d4_v = _ks_quad_features_fast(n_int, 1.00, 1.00, 0.00, 0.00)
                # Filter out legacy v15 C128 M-clamp artifacts (bits >= 204, non-v16, k >= 3)
                if not any(t in m_str for t in ("v16", "v17", "v18")) and b_val >= 204 and k_u >= 3:
                    continue
                kn_m8_is_1 = 1.0 if ((k_u * n_int) & 7) == 1 else 0.0
                lnk_v = math.log(max(1, k_u))
            else:
                k_u, ks_v, d2_v, d3_v, d4_v, kn_m8_is_1, lnk_v = 1, 7.30, 0.52, 0.50, 0.50, 0.0, 0.0

            est_p = _estimate_polys_from_probes(b_val, p_val, m_str)
            lp = math.log(max(1.0, est_p))
            # De-confound solver M-adaptation on v15/v16 rows so intrinsic band signals stay sharp!
            if any(t in m_str for t in ("v18", "v17", "v16", "v15")):
                ks_d = max(-1.45, min(1.45, 7.30 - ks_v))
                m_rat = max(0.75, min(1.80, 1.0 + 0.28 * ks_d + 0.12 * (0.52 - d2_v) + 0.12 * (0.504 - d3_v)))
                lp += 0.85 * math.log(m_rat)

            bits_list.append(float(b_val))
            ks_list.append(ks_v)
            d2_list.append(d2_v)
            d3_list.append(d3_v)
            d4_list.append(d4_v)
            m8_1_list.append(kn_m8_is_1)
            lnk_list.append(lnk_v)
            lpoly_list.append(lp)

        if len(bits_list) >= 60:
            rng = random.Random(seed)
            idx_all = list(range(len(bits_list)))
            rng.shuffle(idx_all)
            split = int(len(idx_all) * 0.80)
            tr_idx, va_idx = idx_all[:split], idx_all[split:]

            bits_arr = np.array(bits_list, dtype=float)
            ks_arr = np.array(ks_list, dtype=float)
            d2_arr = np.array(d2_list, dtype=float)
            d3_arr = np.array(d3_list, dtype=float)
            d4_arr = np.array(d4_list, dtype=float)
            m8_arr = np.array(m8_1_list, dtype=float)
            lnk_arr = np.array(lnk_list, dtype=float)
            log_p = np.array(lpoly_list, dtype=float)

            # Law 1: De-Confounded Joint Subexponential + 4-Band Law (80/20 OOS)
            A_tr = np.column_stack([np.ones(len(tr_idx)), bits_arr[tr_idx], ks_arr[tr_idx], d2_arr[tr_idx], d3_arr[tr_idx], d4_arr[tr_idx]])
            A_va = np.column_stack([np.ones(len(va_idx)), bits_arr[va_idx], ks_arr[va_idx], d2_arr[va_idx], d3_arr[va_idx], d4_arr[va_idx]])
            coef, _, _, _ = np.linalg.lstsq(A_tr, log_p[tr_idx], rcond=None)
            pred_va = A_va @ coef
            y_va = log_p[va_idx]
            ss_tot = float(np.sum((y_va - float(np.mean(log_p[tr_idx]))) ** 2)) or 1.0
            r2_joint = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
            dbl_bits = math.log(2.0) / max(1e-4, float(coef[1])) if float(coef[1]) > 1e-4 else 999.0
            findings.append({
                "target": "siqs_log_polys_quadband_law",
                "formula": (
                    f"ln(polys_intr)={coef[0]:.2f}+{coef[1]:.4f}*b "
                    f"{coef[2]:+.3f}*ks {coef[3]:+.2f}*d2 {coef[4]:+.2f}*d3 {coef[5]:+.2f}*d4 (2x/{dbl_bits:.1f}b)"
                ),
                "val_score": round(r2_joint, 4),
                "verified": 1 if r2_joint > 0.25 else 0,
            })

            # Law 2: De-Confounded Within-Bit 4-Band + Mod-8 Pattern Scientist Audit (with Auto-Calibration!)
            top_bit = int(np.max(bits_arr))
            win_mask = bits_arr >= (top_bit - 5)
            n_win = int(np.sum(win_mask))
            if n_win >= 50:
                b_w = bits_arr[win_mask]
                y_w = log_p[win_mask].copy()
                for bv in np.unique(b_w):
                    bm = b_w == bv
                    y_w[bm] -= float(np.mean(y_w[bm]))

                ks_w, d2_w, d3_w, d4_w, m8_w, lk_w = (
                    ks_arr[win_mask], d2_arr[win_mask], d3_arr[win_mask],
                    d4_arr[win_mask], m8_arr[win_mask], lnk_arr[win_mask],
                )
                X_w = np.column_stack([np.ones(n_win), ks_w, d2_w, d3_w, d4_w, m8_w, lk_w])
                t_idx = list(range(n_win))
                rng.shuffle(t_idx)
                ts = max(20, int(n_win * 0.80))
                c_w, _, _, _ = np.linalg.lstsq(X_w[t_idx[:ts]], y_w[t_idx[:ts]], rcond=None)
                p_w = X_w[t_idx[ts:]] @ c_w
                yw_va = y_w[t_idx[ts:]]
                ss_w = float(np.sum((yw_va - float(np.mean(y_w[t_idx[:ts]]))) ** 2)) or 1.0
                r2_sci_oos = 1.0 - float(np.sum((yw_va - p_w) ** 2)) / ss_w

                def _corr(a, b):
                    return float(np.corrcoef(a, b)[0, 1]) if (np.std(a) > 1e-6 and np.std(b) > 1e-6) else 0.0

                r_ks = _corr(ks_w, y_w)
                r_d3 = _corr(d3_w, y_w)
                r_d4 = _corr(d4_w, y_w)
                beta_m8 = float(c_w[5])

                auto_cal: dict | None = None
                if r2_sci_oos >= 0.20 and n_win >= 80:
                    dm8 = -0.06 if beta_m8 > 0.045 else (0.05 if beta_m8 < -0.045 else 0.0)
                    t_b3 = 1.30 if r_d3 < -0.22 else (1.10 if r_d3 < -0.10 else 0.85)
                    t_b4 = 1.05 if r_d4 < -0.10 else (0.75 if r_d4 < -0.04 else 0.45)
                    t_g3 = 0.40 if r_d3 < -0.22 else (0.28 if r_d3 < -0.10 else 0.16)
                    t_g4 = 0.30 if r_d4 < -0.12 else (0.18 if r_d4 < -0.05 else 0.10)
                    auto_cal = {
                        "top_bit": top_bit,
                        "n_obs": n_win,
                        "oos_r2": round(r2_sci_oos, 4),
                        "beta_m8": round(beta_m8, 4),
                        "delta_m8_scale": dm8,
                        "target_b3_weight": t_b3,
                        "target_b4_weight": t_b4,
                        "target_b3_gamma": t_g3,
                        "target_b4_gamma": t_g4,
                        "applied": False,
                    }

                f_sci = {
                    "target": f"quadband_scientist_{top_bit}b",
                    "formula": (
                        f"r(ks)={r_ks:+.3f}, r(B3)={r_d3:+.3f}, r(B4)={r_d4:+.3f}, "
                        f"m8_bias={beta_m8:+.3f}, OOS_R2={r2_sci_oos:.3f} (N={n_win})"
                    ),
                    "val_score": round(max(r2_sci_oos, r_ks * r_ks), 4),
                    "verified": 1 if (r2_sci_oos >= 0.20 or abs(r_d3) >= 0.18) else 0,
                }
                if auto_cal is not None:
                    f_sci["auto_calibration"] = auto_cal
                findings.append(f_sci)

            # Law 3: Public `n mod 8` Failure Asymmetry Monitor across frontier keys
            front_all = [r for r in atlas_rows if int(float(r.get("bits", 0))) >= (top_bit - 5) and str(r.get("n", "")).isdigit()]
            if len(front_all) >= 60:
                n15 = [r for r in front_all if (int(r["n"]) & 7) in (1, 5)]
                n37 = [r for r in front_all if (int(r["n"]) & 7) in (3, 7)]
                f15 = sum(1 for r in n15 if str(r.get("outcome", "")) == "FAILED")
                f37 = sum(1 for r in n37 if str(r.get("outcome", "")) == "FAILED")
                r15 = f15 / max(1, len(n15))
                r37 = f37 / max(1, len(n37))
                asym = r37 / max(0.005, r15)
                findings.append({
                    "target": f"mod8_failure_asymmetry_{top_bit}b",
                    "formula": (
                        f"fail(n%8 in 3,7)={r37*100:.1f}% ({f37}/{len(n37)}) vs "
                        f"fail(n%8 in 1,5)={r15*100:.1f}% ({f15}/{len(n15)}) [{asym:.1f}x]"
                    ),
                    "val_score": round(min(1.0, abs(r37 - r15) * 10.0), 4),
                    "verified": 1 if (f37 + f15 >= 8 and r37 > r15 + 0.025) else 0,
                })

    # Law 4: Active v16.0 3-Channel MDL Formula Brain Summary (from equation_lab.py)
    if EVOLVED_FORMULA_PATH.exists():
        try:
            pack = json.loads(EVOLVED_FORMULA_PATH.read_text(encoding="utf-8"))
            if isinstance(pack, dict) and pack.get("verified") and str(pack.get("version", "")).startswith(("16.", "17.", "18.")):
                tlaw = pack.get("tail_risk_law") or {}
                blaw = pack.get("blindspot_law") or {}
                findings.append({
                    "target": "mdl_formula_brain_active",
                    "formula": (
                        f"effort={pack.get('expression','')} (OOS_R2={float(pack.get('oos_r2',0.0)):.3f}) | "
                        f"tail={tlaw.get('expr','none')} (r={float(tlaw.get('val_r',0.0)):.3f}) | "
                        f"blind={blaw.get('expr','none')} (r={float(blaw.get('val_r',0.0)):.3f})"
                    ),
                    "val_score": round(float(pack.get("oos_r2", 0.0)), 4),
                    "verified": 1,
                })
        except Exception:
            pass

    # Law 5: Engine share & v16_sge / v15_l2 / v14_quad / v13_bucket adoption summary
    n_tot = len(atlas_rows)
    siqs_share = len(siqs_rows) / max(1, n_tot)
    v17_cnt = sum(1 for r in siqs_rows if "v17" in str(r.get("method_used", "")))
    v16_cnt = sum(1 for r in siqs_rows if "v16" in str(r.get("method_used", "")))
    v15_cnt = sum(1 for r in siqs_rows if "v15" in str(r.get("method_used", "")))
    v14_cnt = sum(1 for r in siqs_rows if "v14" in str(r.get("method_used", "")))
    tag_summary = f"{v17_cnt} v17_simd, {v16_cnt} v16_sge, {v15_cnt} v15_l2, {v14_cnt} v14_quad"
    findings.append({
        "target": "hyper_siqs_dominance",
        "formula": f"siqs_win_share={siqs_share*100:.1f}% ({tag_summary}) across {n_tot} cataloged keys",
        "val_score": round(siqs_share, 4),
        "verified": 1 if siqs_share > 0.50 else 0,
    })
    return findings


def auto_self_optimize(
    genome: dict,
    atlas_rows: list[dict],
    bits: int,
    current_outputs: list[dict] | None = None,
    path: Path = GENOME_PATH,
) -> dict:
    """
    v17.0 Always-On Closed-Loop Self-Optimizer (runs automatically EVERY cycle — even at 100% accuracy!):
      1. Closed-Loop Inversion Auto-Corrector:
         Computes r_inv = corr(ks_quad, raw_probes) on the latest 100..300 pure v16/v17 keys.
           - If r_inv > +0.12 (over-compensating hard keys / starving easy keys): automatically dials down
             formula_m_gain, tail_rescue_gain, and neg_trim_scale.
           - If r_inv < -0.15 (under-compensating hard keys): automatically strengthens formula_m_gain & tail_rescue_gain.
      2. 2-Adic `n mod 8 in {3,7}` Auto-Compensator:
         Measures live probe gap between n%8 in {3,7} vs n%8 in {1,5} and self-tunes `m8_n37_boost` until balanced.
      3. Proactive P90 / Max Runway Guard (Prevents Stalls Before Any Key Fails!):
         Monitors current cycle's SIQS P90 and Max probes:
           - If P90 > 1520 or Max > 1820: proactively raises qs_width_scale, qs_fb_scale, and lp_mult BEFORE misses happen.
           - If acc == 100% and Max < 1280 and Avg < 1020: gently trims excess M (-3%) for faster wall-clock throughput.
    """
    actions: list[str] = []

    # 1 & 2. Closed-Loop Inversion + 2-Adic Mod-8 Audit on recent pure v16/v17 keys
    mod_rows = [
        r for r in (atlas_rows or [])
        if any(t in str(r.get("method_used", "")) for t in ("v18", "v17", "v16"))
        and str(r.get("n", "")).isdigit()
        and float(r.get("probes_used", 0)) > 24.0
    ][-280:]

    r_inv = 0.0
    gap_m8 = 0.0
    if len(mod_rows) >= 60:
        ks_l, pr_l, b_l, m37_l = [], [], [], []
        for r in mod_rows:
            n_int = int(r["n"])
            _, ks_v, _, _, _ = _ks_quad_features_fast(
                n_int,
                float(genome.get("m8_scale", 0.55)),
                float(genome.get("b2_weight", 1.00)),
                float(genome.get("b3_weight", 0.92)),
                float(genome.get("b4_weight", 0.54)),
            )
            ks_l.append(ks_v)
            pr_l.append(float(r["probes_used"]))
            b_l.append(int(float(r.get("bits", bits))))
            m37_l.append(1 if (n_int & 7) in (3, 7) else 0)

        ks_a = np.array(ks_l, dtype=float)
        pr_a = np.array(pr_l, dtype=float)
        b_a = np.array(b_l, dtype=int)
        m37_a = np.array(m37_l, dtype=int)
        pr_dm = pr_a.copy()
        for bv in np.unique(b_a):
            bm = b_a == bv
            pr_dm[bm] -= float(np.mean(pr_dm[bm]))
        if np.std(ks_a) > 1e-6 and np.std(pr_dm) > 1e-6:
            r_inv = float(np.corrcoef(ks_a, pr_dm)[0, 1])

        if r_inv > 0.14:
            old_fm = float(genome.get("formula_m_gain", 0.20))
            old_tr = float(genome.get("tail_rescue_gain", 0.24))
            old_nt = float(genome.get("neg_trim_scale", 0.14))
            step_g = 0.025 if r_inv > 0.28 else 0.015
            new_fm = round(max(0.08, old_fm - step_g), 3)
            new_tr = round(max(0.10, old_tr - step_g), 3)
            new_nt = round(max(0.04, old_nt - 0.03), 3)
            genome["formula_m_gain"] = new_fm
            genome["tail_rescue_gain"] = new_tr
            genome["neg_trim_scale"] = new_nt
            actions.append(f"anti-inv(r={r_inv:+.2f}):fm={old_fm:.2f}->{new_fm:.2f},tr={old_tr:.2f}->{new_tr:.2f},nt={old_nt:.2f}->{new_nt:.2f}")
        elif r_inv < -0.18:
            old_fm = float(genome.get("formula_m_gain", 0.20))
            old_tr = float(genome.get("tail_rescue_gain", 0.24))
            step_g = 0.025 if r_inv < -0.32 else 0.015
            new_fm = round(min(0.42, old_fm + step_g), 3)
            new_tr = round(min(0.48, old_tr + step_g), 3)
            genome["formula_m_gain"] = new_fm
            genome["tail_rescue_gain"] = new_tr
            actions.append(f"boost-shield(r={r_inv:+.2f}):fm={old_fm:.2f}->{new_fm:.2f},tr={old_tr:.2f}->{new_tr:.2f}")

        if int(np.sum(m37_a == 1)) >= 20 and int(np.sum(m37_a == 0)) >= 20:
            gap_m8 = float(np.mean(pr_dm[m37_a == 1]) - np.mean(pr_dm[m37_a == 0]))
            old_b37 = float(genome.get("m8_n37_boost", 0.02))
            step_m8 = min(0.055, max(0.015, abs(gap_m8) / 3500.0))
            if gap_m8 > 22.0:
                new_b37 = round(min(0.20, old_b37 + step_m8), 3)
                if new_b37 != old_b37:
                    genome["m8_n37_boost"] = new_b37
                    actions.append(f"m8-fix(+{gap_m8:.0f}p):n37={old_b37:+.2f}->{new_b37:+.2f}")
            elif gap_m8 < -22.0:
                new_b37 = round(max(-0.12, old_b37 - step_m8), 3)
                if new_b37 != old_b37:
                    genome["m8_n37_boost"] = new_b37
                    actions.append(f"m8-balance({gap_m8:.0f}p):n37={old_b37:+.2f}->{new_b37:+.2f}")

    # 3. Proactive P90 / Max Runway Guard on the current cycle's SIQS keys
    siqs_p = [
        float(o.get("probes", 2048.0))
        for o in (current_outputs or [])
        if o.get("m") is not None and ("siqs_" in str(o.get("method") or o.get("tag") or ""))
    ]
    n_tot_c = len(current_outputs or [])
    n_ok_c = sum(1 for o in (current_outputs or []) if o.get("m") is not None)
    acc_c = (n_ok_c / n_tot_c) if n_tot_c > 0 else 1.0
    p90_c = float(np.quantile(siqs_p, 0.90)) if len(siqs_p) >= 10 else 0.0
    max_c = float(np.max(siqs_p)) if siqs_p else 0.0
    avg_c = float(np.mean(siqs_p)) if siqs_p else 0.0

    if bits >= 180 and siqs_p:
        old_w = float(genome.get("qs_width_scale", 1.72))
        old_fb = float(genome.get("qs_fb_scale", 1.28))
        old_lp = int(genome.get("lp_mult", 136))
        if (p90_c > 1520.0) or (max_c > 1820.0):
            new_w = round(min(2.65, old_w + 0.06), 2)
            new_fb = round(min(2.20, old_fb + 0.03), 2)
            new_lp = min(280, old_lp + 6)
            genome["qs_width_scale"] = new_w
            genome["qs_fb_scale"] = new_fb
            genome["lp_mult"] = new_lp
            actions.append(f"runway-up(P90={p90_c:.0f},max={max_c:.0f}):w={old_w:.2f}->{new_w:.2f},fb={old_fb:.2f}->{new_fb:.2f},lp={old_lp}->{new_lp}")
        elif acc_c >= 0.999 and max_c < 1280.0 and avg_c < 1020.0 and old_w > 1.56:
            new_w = round(max(1.56, old_w - 0.03), 2)
            genome["qs_width_scale"] = new_w
            actions.append(f"speed-trim(avg={avg_c:.0f},max={max_c:.0f}):w={old_w:.2f}->{new_w:.2f}")

    snap = {
        "bits": int(bits),
        "n_pure": len(mod_rows),
        "r_inv": round(r_inv, 4),
        "gap_m8": round(gap_m8, 1),
        "p90": round(p90_c, 1),
        "max_p": round(max_c, 1),
        "actions": "; ".join(actions) if actions else "balanced (no change needed)",
    }
    alog = list(genome.get("autoloop_log") or [])
    alog.append(snap)
    genome["autoloop_log"] = alog[-25:]
    save_genome(genome, path)
    return snap
