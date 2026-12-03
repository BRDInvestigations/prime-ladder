import json
import math
import random
import time
from pathlib import Path
import numpy as np

GENOME_PATH = Path("data/solver_genome.json")

_VALID_SIGMAS = (
    6, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
)

# Solver-facing parameter keys copied into ml_hints["genome"]
SOLVER_GENOME_KEYS = (
    "phase_order",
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
    """v8.2 starting champion: extends Lucas Stage 1 to B1=1153 (30 chunks) to clear 79b->80b."""
    return {
        "version": "8.2-auto",
        "generation": 0,
        "bits_tuned_for": 79,
        "phase_order": "vanguard_first",
        "lucas_b1_chunks": 30,
        "lucas_k_max": 215,
        "ecm_wave3_chunks": 8,
        "ecm_k_vanguard": 124,
        "ecm_k_batch": 130,
        "ecm_max_extra_batches": 2,
        "vanguard_sigmas": [6, 23, 11],
        "batch_b_sigmas": [17, 29, 37, 7, 13],
        "batch_c_sigmas": [19, 31, 41, 43, 47],
        "batch_d_sigmas": [53, 59, 61, 67, 71],
        "best_accuracy": 0.0,
        "best_avg_probes": 2048.0,
        "engine_bandit": {},
        "sigma_bandit": {},
        "formula_findings": [],
        "history": [],
    }


def load_genome(path: Path = GENOME_PATH) -> dict:
    base = default_genome()
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                base.update(loaded)
        except Exception:
            pass
    return base


def save_genome(genome: dict, path: Path = GENOME_PATH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(genome, indent=2), encoding="utf-8")


def extract_solver_genes(genome: dict) -> dict:
    """Returns compact solver-only genes for fast IPC inside ml_hints['genome']."""
    return {k: genome[k] for k in SOLVER_GENOME_KEYS if k in genome}


def attach_genome_to_hints(hints: list[dict], genome: dict | None = None) -> list[dict]:
    """Attaches evolved solver genes into public-only hints without touching solver imports."""
    g = genome if genome is not None else load_genome()
    compact = extract_solver_genes(g)
    for h in hints:
        if isinstance(h, dict):
            h["genome"] = compact
    return hints


def update_bandit_telemetry(genome: dict, outputs: list[dict] | None, methods: dict | None = None) -> dict:
    """Updates UCB1 reward statistics for engines and active Suyama sigma batches."""
    eng_b = genome.setdefault("engine_bandit", {})
    sig_b = genome.setdefault("sigma_bandit", {})
    rows = outputs or []
    total_keys = max(1, len(rows))

    for out in rows:
        m = str(out.get("method") or "unknown")
        ok = 1 if out.get("m") is not None else 0
        p_used = float(out.get("probes") or 2048.0)
        slot = eng_b.setdefault(m, {"trials": 0, "wins": 0, "probe_sum": 0.0})
        slot["trials"] += 1
        slot["wins"] += ok
        slot["probe_sum"] = round(slot["probe_sum"] + p_used, 1)

    # Credit active sigma batches based on ECM win rate & probe tier
    ecm_wins = sum(1 for o in rows if o.get("m") is not None and "ecm" in str(o.get("method") or ""))
    v_wins = sum(1 for o in rows if o.get("m") is not None and "ecm" in str(o.get("method") or "") and float(o.get("probes") or 2048) < 1260)
    b_wins = sum(1 for o in rows if o.get("m") is not None and "ecm5" in str(o.get("method") or "") and 1260 <= float(o.get("probes") or 2048) < 1660)
    c_wins = sum(1 for o in rows if o.get("m") is not None and "ecm5" in str(o.get("method") or "") and float(o.get("probes") or 2048) >= 1660)

    batch_credits = [
        (genome.get("vanguard_sigmas", []), v_wins / max(1, total_keys)),
        (genome.get("batch_b_sigmas", []), b_wins / max(1, total_keys)),
        (genome.get("batch_c_sigmas", []), c_wins / max(1, total_keys)),
    ]
    for sigs, reward in batch_credits:
        for s in sigs:
            key = str(int(s))
            st = sig_b.setdefault(key, {"trials": 0, "reward": 0.0})
            st["trials"] += 1
            st["reward"] = round(st["reward"] + float(reward), 4)

    genome["last_ecm_win_share"] = round(ecm_wins / max(1, total_keys), 4)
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
            score = 1.5 + rng.random() * 0.4
        else:
            tr = int(st["trials"])
            mean_r = float(st.get("reward", 0.0)) / tr
            score = mean_r + 0.35 * math.sqrt(math.log(total_t + 1.0) / tr) + rng.random() * 0.05
        scored.append((score, s))
    scored.sort(reverse=True)
    return [s for _, s in scored[:count]]


def generate_candidate_genomes(
    champion: dict,
    discovery_insights: dict | None = None,
    seed: int | None = None,
) -> list[tuple[str, dict]]:
    """Builds targeted + exploratory candidate genomes guided by real failure forensics."""
    rng = random.Random(seed if seed is not None else int(time.time()))
    insights = discovery_insights or {}
    arch = insights.get("failure_archetypes") or {}
    rigid_n = int(arch.get("RIGID_SIEVE_OR_ECM_TARGET", 0))
    deep_s2_n = int(arch.get("DEEP_STAGE2_11K_TO_65K", 0))
    b1_gap_n = int(arch.get("B1_GAP_317_TO_997", 0))

    cands: list[tuple[str, dict]] = []

    def _clone() -> dict:
        g = json.loads(json.dumps(champion))
        return g

    # 1. Targeted Lucas B1 Push (rescues 1000..1500 medium factors like 79b obs 1500 & 1492)
    g1 = _clone()
    cur_b1 = int(g1.get("lucas_b1_chunks", 30))
    g1["lucas_b1_chunks"] = min(38, cur_b1 + (4 if (deep_s2_n + b1_gap_n) > 0 else 2))
    g1["ecm_k_vanguard"] = max(96, int(g1.get("ecm_k_vanguard", 124)) - 10)
    g1["ecm_k_batch"] = max(96, int(g1.get("ecm_k_batch", 130)) - 10)
    cands.append((f"Lucas_B1_Push(ch={g1['lucas_b1_chunks']})", g1))

    # 2. Deep Lucas Stage-2 Sweep (rescues DEEP_STAGE2_11K_TO_65K up to B2 ~ 63k)
    g2 = _clone()
    g2["lucas_k_max"] = min(300, int(g2.get("lucas_k_max", 215)) + 55)
    g2["ecm_k_batch"] = max(92, int(g2.get("ecm_k_batch", 130)) - 14)
    cands.append((f"Deep_Lucas_S2(k={g2['lucas_k_max']})", g2))

    # 3. ECM 20-Curve / Lean Wave-3 Compression (rescues RIGID_SIEVE_OR_ECM_TARGET!)
    g3 = _clone()
    g3["ecm_wave3_chunks"] = 5  # B1=229 in Stage 1; Stage 2 Mod-210 catches primes >229!
    g3["lucas_b1_chunks"] = max(24, int(g3.get("lucas_b1_chunks", 30)) - 4)
    g3["lucas_k_max"] = max(145, int(g3.get("lucas_k_max", 215)) - 45)
    g3["ecm_max_extra_batches"] = 3
    g3["ecm_k_vanguard"] = 110
    g3["ecm_k_batch"] = 112
    cands.append(("ECM_20Curve_LeanW3", g3))

    # 4. Phase-Order Flip (lucas_first vs vanguard_first)
    g4 = _clone()
    g4["phase_order"] = "lucas_first" if g4.get("phase_order") == "vanguard_first" else "vanguard_first"
    cands.append((f"Order_{g4['phase_order']}", g4))

    # 5. UCB1 Bandit Sigma Refresh (explores highest-UCB1 untested Suyama curves)
    g5 = _clone()
    used: set[int] = set()
    v_sigs = _ucb1_select_sigmas(champion, 3, rng, used)
    used.update(v_sigs)
    b_sigs = _ucb1_select_sigmas(champion, 5, rng, used)
    used.update(b_sigs)
    c_sigs = _ucb1_select_sigmas(champion, 5, rng, used)
    used.update(c_sigs)
    d_sigs = _ucb1_select_sigmas(champion, 5, rng, used)
    g5["vanguard_sigmas"] = v_sigs
    g5["batch_b_sigmas"] = b_sigs
    g5["batch_c_sigmas"] = c_sigs
    g5["batch_d_sigmas"] = d_sigs
    cands.append(("UCB1_Sigma_Refresh", g5))

    # 6. Outside-the-Box Wildcard (ECM-Heavy Deep Stage-2 when rigid misses dominate)
    g6 = _clone()
    if rigid_n >= deep_s2_n:
        g6["lucas_b1_chunks"] = rng.choice([26, 28, 30, 32])
        g6["lucas_k_max"] = rng.choice([175, 195, 215])
        g6["ecm_wave3_chunks"] = rng.choice([6, 7, 8])
        g6["ecm_k_vanguard"] = rng.choice([125, 140, 155])
        g6["ecm_k_batch"] = rng.choice([130, 145, 160])
        g6["ecm_max_extra_batches"] = rng.choice([2, 3])
    else:
        g6["lucas_b1_chunks"] = rng.choice([30, 33, 36])
        g6["lucas_k_max"] = rng.choice([230, 260, 290])
        g6["ecm_wave3_chunks"] = rng.choice([5, 6, 8])
        g6["ecm_k_vanguard"] = rng.choice([105, 120])
        g6["ecm_k_batch"] = rng.choice([110, 125])
    cands.append((f"Wildcard(b1={g6['lucas_b1_chunks']},w3={g6['ecm_wave3_chunks']})", g6))

    return cands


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
    max_eval_sec: float = 35.0,
    genome_path: Path = GENOME_PATH,
) -> dict:
    """
    Zero-cost (£0.00) autonomous local evolutionary tournament.
    Mutates the champion genome, benchmarks on prac_vault, validates the best
    challenger on unseen test_vault, and persists only verified improvements.
    """
    champion = load_genome(genome_path)
    cands = generate_candidate_genomes(champion, discovery_insights=discovery_insights)
    base_p_acc = float(base_prac.get("accuracy", 0.0))
    base_p_prb = float(base_prac.get("avg_probes", float(probe_limit)))
    base_t_acc = float(base_test.get("accuracy", 0.0))
    base_t_prb = float(base_test.get("avg_probes", float(probe_limit)))

    t0 = time.monotonic()
    best_label = None
    best_genome = None
    best_p_res = None
    evaluated = 0

    for label, cand_g in cands:
        if (time.monotonic() - t0) > max_eval_sec:
            break
        cand_prac_h = [dict(h) for h in prac_hints]
        attach_genome_to_hints(cand_prac_h, cand_g)
        p_res = eval_fn(solver_code, prac_vault, cand_prac_h, probe_limit)
        evaluated += 1
        if not p_res.get("ok"):
            continue
        p_acc = float(p_res.get("accuracy", 0.0))
        p_prb = float(p_res.get("avg_probes", float(probe_limit)))

        beats_base = (p_acc > base_p_acc + 1e-6) or (
            abs(p_acc - base_p_acc) <= 1e-6 and p_prb < base_p_prb - 15.0
        )
        if not beats_base:
            continue
        if best_p_res is None or (p_acc, -p_prb) > (float(best_p_res["accuracy"]), -float(best_p_res["avg_probes"])):
            best_label = label
            best_genome = cand_g
            best_p_res = p_res

    promoted = False
    new_test_res = None
    if best_genome is not None and best_p_res is not None:
        cand_test_h = [dict(h) for h in test_hints]
        attach_genome_to_hints(cand_test_h, best_genome)
        t_res = eval_fn(solver_code, test_vault, cand_test_h, probe_limit)
        if t_res.get("ok"):
            t_acc = float(t_res.get("accuracy", 0.0))
            t_prb = float(t_res.get("avg_probes", float(probe_limit)))
            if (t_acc > base_t_acc + 1e-6) or (
                abs(t_acc - base_t_acc) <= 1e-6 and t_prb < base_t_prb - 12.0
            ):
                promoted = True
                new_test_res = t_res
                best_genome["generation"] = int(champion.get("generation", 0)) + 1
                best_genome["bits_tuned_for"] = int(bits)
                best_genome["best_accuracy"] = round(t_acc, 4)
                best_genome["best_avg_probes"] = round(t_prb, 1)
                hist = list(champion.get("history") or [])
                hist.append({
                    "gen": best_genome["generation"],
                    "bits": int(bits),
                    "mutation": best_label,
                    "prac_acc": round(float(best_p_res["accuracy"]), 4),
                    "test_acc": round(t_acc, 4),
                    "test_probes": round(t_prb, 1),
                })
                best_genome["history"] = hist[-20:]
                save_genome(best_genome, genome_path)

    return {
        "promoted": promoted,
        "evaluated": evaluated,
        "elapsed_s": round(time.monotonic() - t0, 2),
        "best_label": best_label,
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

    # Strict 80/20 chronological split (train on older keys, validate on newest 20%)
    split = int(len(atlas_rows) * 0.80)
    X_tr, X_va = X[:split], X[split:]

    rng = random.Random(seed)
    findings: list[dict] = []

    # 1. Regression targets: shadow_collapse_pct & log(q/p)
    for target_name, y_all in (("shadow_collapse_pct", y_collapse), ("log_q_over_p", y_log_qp)):
        y_tr, y_va = y_all[:split], y_all[split:]
        y_va_mean = float(np.mean(y_tr))
        ss_tot = float(np.sum((y_va - y_va_mean) ** 2)) or 1.0

        best_r2 = -999.0
        best_expr = ""
        # Evaluate single + pairwise nonlinear basis formulas via closed-form OLS on train only
        cand_exprs: list[tuple[str, np.ndarray, np.ndarray]] = []
        for i in range(X.shape[1]):
            cand_exprs.append((feat_names[i], X_tr[:, i], X_va[:, i]))
        for _ in range(32):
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

    # 2. Routing classifier: can public features predict Lucas-win vs ECM-win better than base rate?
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