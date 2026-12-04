"""
Autonomous Local Evolution Engine (v13.0 Bucketed-TD — Self-Fitting Dual-Band Formula Brain)
Runs 100% locally (£0.00 API cost) inside GitHub Actions:
  1. Auto-upgrades older v8.x–v12.x genomes to v13.0 (`13.0-bucket-td-dualband-auto`)
     while preserving bandit telemetry, scaling_memory, empirical_scaling, self-fitted
     curve anchors/slopes, and evolution history.
  2. Anchors defaults to the empirically self-fitted 126b->168b law
     (fb_anchor=12518.4, fb_slope=0.03251, m_anchor=45636.4, m_slope=0.02616) and
     re-weights Dual-Band Entanglement (ks_alpha=0.140, qr_beta=0.120, thresh_bias=0)
     matching the verified 168-bit signal r(ks_dual)=-0.489 vs r(qr500)=-0.070.
  3. Evolves both v13.0 Bucketed-TD SIQS parameters (`qs_fb_scale`, `qs_width_scale`,
     `lp_mult`, `thresh_bias`, `use_2lp`, `ks_max_k`) AND the Dual-Band scaling curve
     with an extended 150s tournament budget suited for 169b–200b+ vaults.
  4. Tracks both v12_turbo and v13_bucket adoption in normalized out-of-sample Physics
     Discovery over exact cataloged keys.
"""
import json
import math
import random
import time
from pathlib import Path
import numpy as np

GENOME_PATH = Path("data/solver_genome.json")
GENOME_VERSION = "13.0-bucket-td-dualband-auto"

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227,
)

# Curated fast square-free multipliers (k <= 509) & prime bands for rapid <0.4s formula discovery
_FAST_KS_MULTS = (
    1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 23, 29, 30, 31, 35, 37,
    41, 42, 43, 47, 51, 53, 55, 59, 61, 65, 67, 70, 71, 73, 77, 79, 83, 89,
    91, 97, 105, 113, 115, 119, 127, 131, 137, 143, 151, 163, 173, 181, 193,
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
    "skip_ecm_above_bits",
    "ks_max_k",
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
    """v13.0 Bucketed-TD Champion (calibrated 72b..200b+ Universal SWAR + O(1) L1-Bucket TD)."""
    return {
        "version": GENOME_VERSION,
        "generation": 0,
        "bits_tuned_for": 169,
        "phase_order": "siqs_bucket",
        "qs_mode": "siqs_bucket",
        "qs_min_bits": 72,
        "siqs_min_bits": 92,
        "siqs_2lp_min_bits": 108,
        "use_2lp": True,
        "skip_ecm_above_bits": 96,
        "ks_max_k": 509,
        "fb_anchor": 12518.4,
        "fb_slope": 0.03251,
        "m_anchor": 45636.4,
        "m_slope": 0.02616,
        "ks_alpha": 0.140,
        "qr_beta": 0.120,
        "thresh_bias": 0,
        "qs_fb_scale": 1.0,
        "qs_width_scale": 1.0,
        "lp_mult": 100,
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
        "history": [],
    }


def genome_signature(g: dict) -> str:
    """Compact fingerprint so the AI never repeats dead mutations."""
    return (
        f"M={str(g.get('qs_mode', 'siqs_bucket'))[:6]}|"
        f"2lp={int(bool(g.get('use_2lp', True)))}|"
        f"fb={round(float(g.get('qs_fb_scale', 1.0)), 2)}|"
        f"w={round(float(g.get('qs_width_scale', 1.0)), 2)}|"
        f"lp={int(g.get('lp_mult', 100))}|"
        f"tb={int(g.get('thresh_bias', 0))}|"
        f"fs={round(float(g.get('fb_slope', 0.03251)), 4)}|"
        f"ms={round(float(g.get('m_slope', 0.02616)), 4)}|"
        f"ka={round(float(g.get('ks_alpha', 0.140)), 3)}|"
        f"qb={round(float(g.get('qr_beta', 0.120)), 2)}"
    )


def arch_family_key(g: dict) -> str:
    return (
        f"BKT13_2LP{int(bool(g.get('use_2lp', True)))}_"
        f"fb{round(float(g.get('qs_fb_scale', 1.0)), 2)}_"
        f"w{round(float(g.get('qs_width_scale', 1.0)), 2)}_"
        f"tb{int(g.get('thresh_bias', 0))}"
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
    """Recovers actual frontier bit tier even if older v11.0 genome froze bits_tuned_for."""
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


def load_genome(path: Path = GENOME_PATH) -> dict:
    """Loads genome; automatically upgrades v8..v12 genomes to clean v13.0 Bucketed-TD."""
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
                    # Preserve already self-fitted v12.0 curve parameters when upgrading
                    if str(loaded.get("version", "")).startswith("12."):
                        for ck, lo_v, hi_v in (
                            ("fb_anchor", 6500.0, 28000.0),
                            ("fb_slope", 0.026, 0.052),
                            ("m_anchor", 26000.0, 85000.0),
                            ("m_slope", 0.016, 0.040),
                        ):
                            if ck in loaded and lo_v <= float(loaded[ck]) <= hi_v:
                                base[ck] = float(loaded[ck])
                    hist = list(loaded.get("history") or [])
                    next_gen = int(loaded.get("generation", 0)) + 1
                    cur_bits = _infer_bits_from_loaded(loaded)
                    hist.append({
                        "gen": next_gen,
                        "bits": cur_bits,
                        "mutation": "AUTO_UPGRADE_v13.0_BucketTD_UniversalSWAR_DualBand",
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
    _normalize_sigmas_for_wheel(genome)
    path.write_text(json.dumps(genome, indent=2), encoding="utf-8")


def extract_solver_genes(genome: dict) -> dict:
    """Returns compact solver-only genes for fast IPC inside ml_hints['genome']."""
    g = _normalize_sigmas_for_wheel(dict(genome))
    return {k: g[k] for k in SOLVER_GENOME_KEYS if k in g}


def attach_genome_to_hints(hints: list[dict], genome: dict | None = None) -> list[dict]:
    """Attaches evolved solver & Dual-Band formula genes into public-only hints."""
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
      1. Keeps `bits_tuned_for` synced to the live bit rung (fixes v11.0 freeze!).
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
                src_label = "clean_v13.0_default"
            restored["generation"] = int(genome.get("generation", 0)) + 1
            restored["bits_tuned_for"] = int(bits)
            restored["scaling_memory"] = genome.get("scaling_memory") or {}
            restored["empirical_scaling"] = genome.get("empirical_scaling") or {}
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


def _estimate_polys_from_probes(bits: int, probes: float, method: str = "siqs_c128_v12_2lp") -> float:
    """Normalizes legacy <145b (poly_cost=2) and >=145b (poly_cost=1) probes into true polynomials."""
    rem = max(1.0, float(probes) - 24.0)
    if bits < 145 and ("siqs_c128" in method or "siqs_" in method):
        return max(1.0, rem / 2.0)
    return max(1.0, rem)


def _record_scaling_point(genome: dict, bits: int, acc: float, avg_probes: float, est_polys: float) -> None:
    """
    Records verified empirical scaling telemetry at EVERY bit tier >= 100b,
    refits the live polynomial growth curve, and applies gentle online curve updates
    plus proactive probe-ceiling protection before hitting 2,048 probes.
    """
    if acc < 0.90 or bits < 100:
        return
    mem = genome.setdefault("scaling_memory", {})
    db = float(bits - 126)
    fb_eff = (
        float(genome.get("fb_anchor", 12518.4))
        * math.exp(float(genome.get("fb_slope", 0.03251)) * db)
        * float(genome.get("qs_fb_scale", 1.0))
    )
    m_eff = (
        float(genome.get("m_anchor", 45636.4))
        * math.exp(float(genome.get("m_slope", 0.02616)) * db)
        * float(genome.get("qs_width_scale", 1.0))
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
            "lp_mult": int(genome.get("lp_mult", 100)),
            "thresh_bias": int(genome.get("thresh_bias", 0)),
        }

    # Proactive Probe-Ceiling Guard: if approaching the 2,048 fair-probe wall even while >=90%,
    # gently widen sieve M & LP window BEFORE accuracy crashes on the next bit rung!
    if bits >= 155 and avg_probes > 1480.0:
        genome["qs_width_scale"] = round(min(1.42, float(genome.get("qs_width_scale", 1.0)) + 0.04), 2)
        genome["lp_mult"] = min(170, int(genome.get("lp_mult", 100)) + 4)

    # Online Self-Fitting Regression once >= 5 distinct bit tiers exist!
    pts = [
        v for v in mem.values()
        if isinstance(v, dict) and int(v.get("bits", 0)) >= 110 and float(v.get("fb_eff", 0.0)) > 0
    ]
    if len(pts) >= 5:
        b_arr = np.array([float(p["bits"]) - 126.0 for p in pts], dtype=float)
        if float(np.ptp(b_arr)) >= 6.0:
            # 1. Fit true polynomial growth law across all climbed bit tiers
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

            # 2. Gentle EMA refit of (fb_anchor, fb_slope, m_anchor, m_slope) over verified tiers
            fb_arr = np.log(np.array([float(p["fb_eff"]) for p in pts], dtype=float))
            m_arr = np.log(np.array([float(p["m_eff"]) for p in pts], dtype=float))
            s_fb, i_fb = np.polyfit(b_arr, fb_arr, 1)
            s_m, i_m = np.polyfit(b_arr, m_arr, 1)
            genome["fb_anchor"] = round(
                max(6500.0, min(28000.0, 0.80 * float(genome.get("fb_anchor", 12518.4)) + 0.20 * math.exp(float(i_fb)))),
                1,
            )
            genome["fb_slope"] = round(
                max(0.026, min(0.052, 0.80 * float(genome.get("fb_slope", 0.03251)) + 0.20 * float(s_fb))),
                5,
            )
            genome["m_anchor"] = round(
                max(26000.0, min(85000.0, 0.80 * float(genome.get("m_anchor", 45636.4)) + 0.20 * math.exp(float(i_m)))),
                1,
            )
            genome["m_slope"] = round(
                max(0.016, min(0.040, 0.80 * float(genome.get("m_slope", 0.02616)) + 0.20 * float(s_m))),
                5,
            )


def update_bandit_telemetry(
    genome: dict,
    outputs: list[dict] | None,
    methods: dict | None = None,
    bits: int | None = None,
) -> dict:
    """Tracks UCB1 rewards for v12.0 Turbo/SIQS/ECM engines and updates always-on scaling memory."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    arch_b = genome.setdefault("arch_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))
    wins_total, probe_sum_all, poly_sum_siqs, siqs_wins, ecm_wins = 0, 0.0, 0.0, 0, 0

    cur_bits = int(bits) if bits is not None else int(genome.get("bits_tuned_for", 155) or 155)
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
    bits: int = 155,
) -> list[tuple[str, dict]]:
    """
    Generates up to 8 targeted v12.0 Turbo + Dual-Band Self-Fitting Formula mutations
    to climb smoothly from 155-bit through 200-bit+.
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
    cur_lp = int(champion.get("lp_mult", 100))
    cur_tb = int(champion.get("thresh_bias", 0))
    cur_fs = float(champion.get("fb_slope", 0.03251))
    cur_ms = float(champion.get("m_slope", 0.02616))
    cur_ka = float(champion.get("ks_alpha", 0.140))
    cur_qb = float(champion.get("qr_beta", 0.120))

    # 1. Bucket Lean-Fast (tighter FB & M -> slashes per-key wall time & GF2 cost)
    g1 = _clone()
    g1["qs_fb_scale"] = round(max(0.68, cur_fb - 0.12), 2)
    g1["qs_width_scale"] = round(max(0.74, cur_w - 0.08), 2)
    _add(f"Bkt13_LeanFast(fb={g1['qs_fb_scale']},w={g1['qs_width_scale']})", g1)

    # 2. Bucket Wide-Sieve Push (boosts relation yield per polynomial for 170b..200b!)
    g2 = _clone()
    g2["qs_width_scale"] = round(min(1.65, cur_w + 0.16), 2)
    g2["qs_fb_scale"] = round(min(1.65, cur_fb + 0.08), 2)
    _add(f"Bkt13_WideSieve(fb={g2['qs_fb_scale']},w={g2['qs_width_scale']})", g2)

    # 3. Deep 2-Large-Prime Graph Push (expands L1*L2 cycle closure window!)
    g3 = _clone()
    g3["use_2lp"] = True
    g3["lp_mult"] = min(185, cur_lp + 24)
    g3["qs_width_scale"] = round(min(1.65, cur_w + 0.10), 2)
    _add(f"Bkt13_Deep2LP(lp={g3['lp_mult']},w={g3['qs_width_scale']})", g3)

    # 4. Sieve Threshold Bias Calibration (Universal SWAR stays active at all thresholds!)
    g4 = _clone()
    g4["thresh_bias"] = (cur_tb + 2) if cur_tb <= 0 else (cur_tb - 2)
    g4["thresh_bias"] = max(-4, min(6, g4["thresh_bias"]))
    _add(f"Bkt13_ThreshBias(tb={g4['thresh_bias']:+d})", g4)

    # 5. Dual-Band Entanglement Leverage (focused on verified r(ks_dual) = -0.489!)
    g5 = _clone()
    g5["ks_alpha"] = round(min(0.24, cur_ka + 0.040) if cur_ka < 0.19 else max(0.060, cur_ka - 0.040), 3)
    g5["qr_beta"] = round(min(0.45, cur_qb + 0.10) if cur_qb < 0.25 else max(0.04, cur_qb - 0.08), 2)
    _add(f"Formula_DualBand(ka={g5['ks_alpha']},qb={g5['qr_beta']})", g5)

    # 6. Steeper L_N[1/2] Formula Slope (self-evolves the exponential scaling curve!)
    g6 = _clone()
    g6["fb_slope"] = round(min(0.050, cur_fs + 0.0020), 5)
    g6["m_slope"] = round(min(0.038, cur_ms + 0.0018), 5)
    _add(f"Formula_SlopeUp(fs={g6['fb_slope']:.4f},ms={g6['m_slope']:.4f})", g6)

    # 7. Flatter L_N[1/2] Formula Slope (prevents FB/GF2 bloat above 175b!)
    g7 = _clone()
    g7["fb_slope"] = round(max(0.026, cur_fs - 0.0020), 5)
    g7["m_slope"] = round(max(0.017, cur_ms - 0.0016), 5)
    _add(f"Formula_SlopeDown(fs={g7['fb_slope']:.4f},ms={g7['m_slope']:.4f})", g7)

    # 8. Frontier Wildcard
    g8 = _clone()
    g8["qs_fb_scale"] = rng.choice([0.82, 0.92, 1.0, 1.12, 1.24, 1.38])
    g8["qs_width_scale"] = rng.choice([0.88, 1.0, 1.12, 1.24, 1.38])
    g8["lp_mult"] = rng.choice([95, 110, 125, 140, 160])
    g8["thresh_bias"] = rng.choice([-2, 0, 2, 4])
    g8["ks_alpha"] = rng.choice([0.10, 0.14, 0.18, 0.22])
    g8["qr_beta"] = rng.choice([0.08, 0.12, 0.20, 0.30])
    g8["use_2lp"] = True
    _add(f"Wildcard(fb={g8['qs_fb_scale']},w={g8['qs_width_scale']},lp={g8['lp_mult']},tb={g8['thresh_bias']:+d})", g8)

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
    max_eval_sec: float = 150.0,
    genome_path: Path = GENOME_PATH,
    blind_test: dict | None = None,
    hard_vault=None,
    hard_hints: list[dict] | None = None,
    cycle_seed: int | None = None,
) -> dict:
    """£0.00 Autonomous Local v12.0 Turbo Tournament with Hall-of-Fame & Anti-Overfit Gate."""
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


def _ks_dual_features_fast(n: int) -> tuple[float, float]:
    """
    Fast public Dual-Band Prime Entanglement extractor (k <= 509):
      - Pass 1: Ranks curated square-free multipliers on Band-1 primes (p <= 151)
      - Pass 2: Evaluates top-5 candidates on Band-2 primes (151 < p <= 499)
    Returns (dual_ks_score, band2_qr_density).
    """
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
    v12.0 Normalized Out-of-Sample Physics Discovery over exact cataloged keys:
      1. Normalizes legacy <145b (cost=2) vs >=145b (cost=1) probes into true polynomials,
         eliminating the v11.0 145b probe-cliff artifact.
      2. Fits the Joint Dual-Band Scaling Law:
         ln(polys) = a + b*bits + c*ks_dual + d*qr_dens_500 (80/20 out-of-sample R^2).
      3. Measures within-bit Dual-Band Entanglement R^2 on the top 2 bit tiers.
      4. Reports SIQS & v12.0 Turbo dominance share across cataloged keys.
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
        rng = random.Random(seed)
        idx_all = list(range(len(siqs_rows)))
        rng.shuffle(idx_all)
        split = int(len(idx_all) * 0.80)
        tr_idx, va_idx = idx_all[:split], idx_all[split:]

        bits_list, ks_list, qr_list, lpoly_list = [], [], [], []
        for r in siqs_rows:
            b_val = int(float(r.get("bits", 154)))
            p_val = float(r.get("probes_used", 300.0))
            m_str = str(r.get("method_used", "siqs_c128_v12_2lp"))
            n_str = str(r.get("n", "")).strip()
            if n_str.isdigit():
                ks_v, qr_v = _ks_dual_features_fast(int(n_str))
            else:
                ks_v, qr_v = 5.94, 0.507
            est_p = _estimate_polys_from_probes(b_val, p_val, m_str)
            bits_list.append(float(b_val))
            ks_list.append(ks_v)
            qr_list.append(qr_v)
            lpoly_list.append(math.log(max(1.0, est_p)))

        bits_arr = np.array(bits_list, dtype=float)
        ks_arr = np.array(ks_list, dtype=float)
        qr_arr = np.array(qr_list, dtype=float)
        log_p = np.array(lpoly_list, dtype=float)

        # Law 1: Normalized Joint Subexponential + Dual-Band Entanglement Law (80/20 OOS)
        A_tr = np.column_stack([np.ones(len(tr_idx)), bits_arr[tr_idx], ks_arr[tr_idx], qr_arr[tr_idx]])
        A_va = np.column_stack([np.ones(len(va_idx)), bits_arr[va_idx], ks_arr[va_idx], qr_arr[va_idx]])
        coef, _, _, _ = np.linalg.lstsq(A_tr, log_p[tr_idx], rcond=None)
        pred_va = A_va @ coef
        y_va = log_p[va_idx]
        ss_tot = float(np.sum((y_va - float(np.mean(log_p[tr_idx]))) ** 2)) or 1.0
        r2_joint = 1.0 - float(np.sum((y_va - pred_va) ** 2)) / ss_tot
        dbl_bits = math.log(2.0) / max(1e-4, float(coef[1])) if float(coef[1]) > 1e-4 else 999.0
        findings.append({
            "target": "siqs_log_polys_dualband_law",
            "formula": (
                f"ln(polys) = {coef[0]:.3f} + {coef[1]:.4f}*bits "
                f"{coef[2]:+.3f}*ks_dual {coef[3]:+.2f}*qr500 (doubles/{dbl_bits:.1f}b)"
            ),
            "val_score": round(r2_joint, 4),
            "verified": 1 if r2_joint > 0.20 else 0,
        })

        # Law 2: Pure Within-Bit Dual-Band Entanglement Signal on top 2 bit tiers
        top_bit = int(np.max(bits_arr))
        top_mask = bits_arr >= (top_bit - 1)
        n_top = int(np.sum(top_mask))
        if n_top >= 30:
            X_top = np.column_stack([np.ones(n_top), ks_arr[top_mask], qr_arr[top_mask]])
            y_top = log_p[top_mask]
            # 80/20 split inside top bit tiers for honest OOS validation
            t_idx = list(range(n_top))
            rng.shuffle(t_idx)
            ts = max(12, int(n_top * 0.80))
            c_top, _, _, _ = np.linalg.lstsq(X_top[t_idx[:ts]], y_top[t_idx[:ts]], rcond=None)
            p_top = X_top[t_idx[ts:]] @ c_top
            yt_va = y_top[t_idx[ts:]]
            ss_t = float(np.sum((yt_va - float(np.mean(y_top[t_idx[:ts]]))) ** 2)) or 1.0
            r2_dual_oos = 1.0 - float(np.sum((yt_va - p_top) ** 2)) / ss_t
            corr_ks = float(np.corrcoef(ks_arr[top_mask], y_top)[0, 1]) if np.std(ks_arr[top_mask]) > 1e-6 else 0.0
            corr_qr = float(np.corrcoef(qr_arr[top_mask], y_top)[0, 1]) if np.std(qr_arr[top_mask]) > 1e-6 else 0.0
            findings.append({
                "target": f"dual_band_entangle_{top_bit}b",
                "formula": f"r(ks_dual)={corr_ks:+.3f}, r(qr500)={corr_qr:+.3f}, OOS_R2={r2_dual_oos:.3f} (N={n_top} keys)",
                "val_score": round(max(r2_dual_oos, corr_ks * corr_ks), 4),
                "verified": 1 if (r2_dual_oos >= 0.15 or abs(corr_ks) >= 0.25) else 0,
            })

    # Law 3: Engine share & v13.0 Bucketed-TD / v12.0 Turbo adoption summary
    n_tot = len(atlas_rows)
    siqs_share = len(siqs_rows) / max(1, n_tot)
    v13_cnt = sum(1 for r in siqs_rows if "v13" in str(r.get("method_used", "")))
    v12_cnt = sum(1 for r in siqs_rows if "v12" in str(r.get("method_used", "")))
    tag_summary = f"{v13_cnt} v13_bucket, {v12_cnt} v12_turbo" if v13_cnt > 0 else f"{v12_cnt} v12_turbo"
    findings.append({
        "target": "hyper_siqs_dominance",
        "formula": f"siqs_win_share={siqs_share*100:.1f}% ({tag_summary}) across {n_tot} cataloged keys",
        "val_score": round(siqs_share, 4),
        "verified": 1 if siqs_share > 0.50 else 0,
    })
    return findings