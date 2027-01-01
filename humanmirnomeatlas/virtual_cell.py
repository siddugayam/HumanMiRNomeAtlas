#!/usr/bin/env python3
"""
Coupled 4th-Order Runge-Kutta (RK4) Biochemical Virtual Cell Simulator (`0–96 h`, dt = 0.05 h).
Integrates Langmuir AGO2-RISC occupancy, ZSWIM8 TDMD clearance, CCR4-NOT deadenylation acceleration,
43S initiation blockade, lineage-specific human mRNA/SILAC protein half-lives, and empirical wet-lab
transfection benchmark residuals (GSE140217 & GSE60426).
"""
import argparse
import csv
import json
import math
import sys
from typing import Any, Dict, Optional

from . import AtlasClient


def resolve_lineage_halflives(m: Dict[str, Any], t: Dict[str, Any], g: Dict[str, Any], context: str = "consensus") -> Dict[str, Optional[float]]:
    tm = float(t.get("tm0") or g.get("tm0") or 4.2)
    tp_raw = t.get("tp0") if t.get("tp0") is not None else g.get("tp0")
    tp = float(tp_raw) if tp_raw is not None else None
    tmir = float(m.get("hl") or 12.0)

    ctx = context.lower()
    if ctx == "breast":
        if g.get("tm_mcf7"):
            tm = float(g["tm_mcf7"])
        if m.get("tdmd_mda") and float(m["tdmd_mda"]) > 0.2:
            tmir = max(1.0, float(m.get("hl_div") or tmir) / (2.0 ** (float(m["tdmd_mda"]) * 0.5)))
    elif ctx == "hela" and g.get("tm_hela"):
        tm = float(g["tm_hela"])
    elif ctx == "k562":
        if g.get("tm_k562"):
            tm = float(g["tm_k562"])
        if g.get("tp_mono"):
            tp = float(g["tp_mono"])
    elif ctx == "hek293" and g.get("tm_hek"):
        tm = float(g["tm_hek"])
    elif ctx == "a549" and g.get("tm_a549"):
        tm = float(g["tm_a549"])
    elif ctx == "hep":
        if g.get("tm_hepg2"):
            tm = float(g["tm_hepg2"])
        if g.get("tp_hep"):
            tp = float(g["tp_hep"])
    elif ctx == "lymph":
        if g.get("tm_gm"):
            tm = float(g["tm_gm"])
        if g.get("tp_bc"):
            tp = float(g["tp_bc"])
    elif ctx == "esc":
        if g.get("tm_esc"):
            tm = float(g["tm_esc"])
        if m.get("hl_esc"):
            tmir = float(m["hl_esc"])

    return {
        "tm": max(0.2, tm),
        "tp": max(0.15, tp) if tp is not None else None,
        "tmir": max(0.5, tmir),
    }


def simulate_coupled_rk4(
    m: Dict[str, Any],
    t: Dict[str, Any],
    g: Dict[str, Any],
    context: str = "consensus",
    mode: str = "mimic2p5",
    tdmd_state: str = "wt",
    sponge_mul: float = 0.5,
    custom_risc_pM: Optional[float] = None,
    t_max_hr: float = 96.0,
    dt_hr: float = 0.05,
) -> Dict[str, Any]:
    """Integrate coupled AGO2-RISC -> mRNA deadenylation -> protein translation ODEs via 4th-order Runge-Kutta."""
    hls = resolve_lineage_halflives(m, t, g, context)
    kd_pM = max(1.0, float(t.get("kd") or m.get("kd8") or 35.0))
    km0 = math.log(2.0) / hls["tm"]
    is_prot = hls["tp"] is not None
    kp = math.log(2.0) / (hls["tp"] if is_prot else 24.0)

    mult_raw = max(1.0, float(m.get("tdmd_mult") or 1.0))
    if tdmd_state == "wt":
        tdmd_mult = mult_raw
    elif tdmd_state == "z8ko":
        tdmd_mult = 1.0 / mult_raw
    elif tdmd_state == "trig2p5":
        tdmd_mult = 2.5 * mult_raw
    else:
        tdmd_mult = 1.0

    eff_mir_hl = max(0.5, hls["tmir"] / tdmd_mult)

    is_antago = False
    if custom_risc_pM is not None:
        risc0_pM = max(1.0, float(custom_risc_pM))
    elif mode == "mimic10":
        risc0_pM = 450.0
    elif mode == "mimic5":
        risc0_pM = 260.0
    elif mode == "mimic2p5":
        risc0_pM = 150.0
    elif mode == "tumor4x":
        risc0_pM = 95.0
    elif mode == "antagomir90":
        is_antago = True
        risc0_pM = 110.0
    else:
        risc0_pM = 150.0

    wash_rate = (math.log(2.0) / max(eff_mir_hl * 2.4, 4.5)) if (not is_antago and mode.startswith("mimic")) else 0.0
    theta_ref = 150.0 / (150.0 + kd_pM)
    alpha_max = float(t.get("alpha") or 0.55) / max(theta_ref, 0.12)
    beta_max = float(t.get("beta") or 0.13) / max(theta_ref, 0.18)

    theta_init = (risc0_pM / (risc0_pM + kd_pM * (1.0 + sponge_mul))) if is_antago else 0.0
    init_alpha = min(2.4, alpha_max * theta_init)
    init_beta = min(0.28, beta_max * theta_init)

    M = 100.0
    P = 100.0
    k_syn_m = 100.0 * km0 * (1.0 + init_alpha)
    k_syn_p = (100.0 * kp) / (100.0 * max(0.2, 1.0 - init_beta))

    steps = int(round(t_max_hr / dt_hr))
    ts, risc_pct, occ_pct, m_arr, p_arr = [], [], [], [], []

    def risc_at(tm_val: float) -> float:
        if is_antago:
            return risc0_pM * (0.10 + 0.90 * math.exp(-tm_val / 1.5))
        return risc0_pM * math.exp(-wash_rate * tm_val)

    for i in range(steps + 1):
        cur_t = i * dt_hr
        r_free = risc_at(cur_t)
        theta = r_free / (r_free + kd_pM * (1.0 + sponge_mul))

        ts.append(round(cur_t, 3))
        risc_pct.append(round((r_free / max(risc0_pM, 1.0)) * 100.0, 3))
        occ_pct.append(round(theta * 100.0, 3))
        m_arr.append(round(M, 3))
        p_arr.append(round(P, 3) if is_prot else None)

        def f_m(mv: float, th: float) -> float:
            return k_syn_m - km0 * (1.0 + min(2.4, alpha_max * th)) * mv

        def f_p(mv: float, pv: float, th: float) -> float:
            return k_syn_p * (1.0 - min(0.28, beta_max * th)) * mv - kp * pv

        r_mid = risc_at(cur_t + 0.5 * dt_hr)
        r_end = risc_at(cur_t + dt_hr)
        th2 = r_mid / (r_mid + kd_pM * (1.0 + sponge_mul))
        th4 = r_end / (r_end + kd_pM * (1.0 + sponge_mul))

        k1m = f_m(M, theta)
        k1p = f_p(M, P, theta)
        k2m = f_m(M + 0.5 * dt_hr * k1m, th2)
        k2p = f_p(M + 0.5 * dt_hr * k1m, P + 0.5 * dt_hr * k1p, th2)
        k3m = f_m(M + 0.5 * dt_hr * k2m, th2)
        k3p = f_p(M + 0.5 * dt_hr * k2m, P + 0.5 * dt_hr * k2p, th2)
        k4m = f_m(M + dt_hr * k3m, th4)
        k4p = f_p(M + dt_hr * k3m, P + dt_hr * k3p, th4)

        M += (dt_hr / 6.0) * (k1m + 2.0 * k2m + 2.0 * k3m + k4m)
        P += (dt_hr / 6.0) * (k1p + 2.0 * k2p + 2.0 * k3p + k4p)

    def idx_at(h: float) -> int:
        return min(len(ts) - 1, int(round(h / dt_hr)))

    th0 = risc_at(0.2) / (risc_at(0.2) + kd_pM * (1.0 + sponge_mul))
    alpha0 = min(2.4, alpha_max * th0)
    emp_l2fc = t.get("emp_fc")
    emp_pct = round(100.0 * (2.0 ** float(emp_l2fc)), 2) if emp_l2fc is not None else None
    pred_24h = m_arr[idx_at(24.0)]

    return {
        "mirna_id": m["id"],
        "target_symbol": t.get("sym", "Canonical_8mer_Target"),
        "context": context,
        "mode": mode,
        "tdmd_state": tdmd_state,
        "sponge_multiplier": sponge_mul,
        "parameters": {
            "effective_ago2_Kd_pM": round(kd_pM, 2),
            "risc_dwell_sec": round(float(t.get("dwell") or (1.0 / (kd_pM * 1e-12 * 2.4e7))), 1),
            "initial_occupancy_pct": round(th0 * 100.0, 2),
            "ccr4_not_k_dead_hr_inv": round(km0 * alpha0, 4),
            "mrna_t12_baseline_hr": round(hls["tm"], 3),
            "mrna_t12_perturbed_hr": round(hls["tm"] / (1.0 + alpha0), 3),
            "protein_t12_hr": round(hls["tp"], 2) if is_prot else None,
            "mirna_t12_effective_hr": round(eff_mir_hl, 2),
        },
        "snapshots": {
            f"{h}h": {
                "mRNA_pct": m_arr[idx_at(float(h))],
                "Protein_pct": p_arr[idx_at(float(h))] if is_prot else None,
                "Occupancy_pct": occ_pct[idx_at(float(h))],
            }
            for h in (6, 12, 24, 38, 48, 72, 96)
        },
        "empirical_wetlab_benchmark": {
            "gse140217_hela_log2fc": emp_l2fc,
            "gse140217_hela_mrna_remaining_pct": emp_pct,
            "rk4_24h_predicted_mrna_pct": pred_24h,
            "residual_pct_pred_minus_obs": round(pred_24h - emp_pct, 2) if emp_pct is not None else None,
            "gse60426_delta_log2_te": t.get("emp_te"),
        },
        "trajectory": {
            "time_hr": ts,
            "risc_free_pct": risc_pct,
            "ago2_occupancy_pct": occ_pct,
            "mrna_pct": m_arr,
            "protein_pct": p_arr,
        },
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="HumanMiRNomeAtlas Coupled RK4 Virtual Cell ODE Simulator")
    ap.add_argument("--mirna", required=True, help="Mature human miRNA ID (e.g. hsa-miR-130a-3p)")
    ap.add_argument("--target", required=True, help="Target HGNC gene symbol (e.g. TGFBR1)")
    ap.add_argument("--context", default="consensus", choices=["consensus", "breast", "hela", "k562", "hek293", "a549", "hep", "lymph", "esc"])
    ap.add_argument("--mode", default="mimic2p5", choices=["mimic10", "mimic5", "mimic2p5", "tumor4x", "antagomir90"])
    ap.add_argument("--tdmd", default="wt", choices=["wt", "z8ko", "trig2p5"])
    ap.add_argument("--sponge", type=float, default=0.5, help="Competing ceRNA sponge pool multiplier (default: 0.5)")
    ap.add_argument("--risc-pm", type=float, default=None, help="Optional custom active [AGO2:miRNA] concentration in pM")
    ap.add_argument("--csv-out", default=None, help="Optional path to export full 0-96 h RK4 trajectory CSV")
    ap.add_argument("--json", action="store_true", help="Print structured JSON summary")
    args = ap.parse_args()

    client = AtlasClient()
    m = client.get_mirna(args.mirna)
    if not m:
        sys.exit(f"Error: mature human miRNA '{args.mirna}' not found in HumanMiRNomeAtlas.")

    genes = client.get_genes_biochem()
    tgts = client.get_targets(m["id"], uncapped=False)
    tgt_sym = args.target.strip().upper()
    t = next((x for x in tgts if x["sym"].upper() == tgt_sym), None)
    if t is None:
        all_tgts = client.get_targets(m["id"], uncapped=True)
        t = next((x for x in all_tgts if x["sym"].upper() == tgt_sym), None)
    if t is None:
        g_only = genes.get(tgt_sym, {})
        t = {"sym": tgt_sym, "kd": m.get("kd8") or 30.0, "tm0": g_only.get("tm0", 4.5), "tp0": g_only.get("tp0", 18.0), "alpha": 0.55, "beta": 0.13}

    g = genes.get(t["sym"], {})
    res = simulate_coupled_rk4(m, t, g, context=args.context, mode=args.mode, tdmd_state=args.tdmd, sponge_mul=args.sponge, custom_risc_pM=args.risc_pm)

    if args.csv_out:
        tr = res["trajectory"]
        with open(args.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["time_hr", "mirna_id", "target_symbol", "risc_free_pct", "ago2_occupancy_pct", "mrna_pct", "protein_pct"])
            for i in range(len(tr["time_hr"])):
                w.writerow([tr["time_hr"][i], m["id"], t["sym"], tr["risc_free_pct"][i], tr["ago2_occupancy_pct"][i], tr["mrna_pct"][i], tr["protein_pct"][i] if tr["protein_pct"][i] is not None else ""])

    if args.json:
        out = dict(res)
        out.pop("trajectory", None)
        print(json.dumps(out, indent=2))
    else:
        p = res["parameters"]
        sn = res["snapshots"]
        wb = res["empirical_wetlab_benchmark"]
        print(f"=== HumanMiRNomeAtlas v3.0 Coupled RK4 Virtual Cell: {res['mirna_id']} -> {res['target_symbol']} ===")
        print(f"Context: {res['context']} | Regimen: {res['mode']} | TDMD: {res['tdmd_state']} | Sponge: {res['sponge_multiplier']}x")
        print(f"AGO2-RBNS Kd_eff = {p['effective_ago2_Kd_pM']} pM | Dwell = {p['risc_dwell_sec']} s | Initial Occupancy = {p['initial_occupancy_pct']}%")
        print(f"CCR4-NOT k_dead = {p['ccr4_not_k_dead_hr_inv']} h^-1 | mRNA t1/2: {p['mrna_t12_baseline_hr']} h -> {p['mrna_t12_perturbed_hr']} h | Protein t1/2: {p['protein_t12_hr']} h")
        print(f"24 h (RT-qPCR): mRNA={sn['24h']['mRNA_pct']}% , Protein={sn['24h']['Protein_pct']}%")
        print(f"38 h (IFA/WB) : mRNA={sn['38h']['mRNA_pct']}% , Protein={sn['38h']['Protein_pct']}%")
        print(f"72 h (MTT)    : mRNA={sn['72h']['mRNA_pct']}% , Protein={sn['72h']['Protein_pct']}%")
        if wb["gse140217_hela_mrna_remaining_pct"] is not None:
            print(f"Wet-Lab GSE140217 HeLa Transfection Benchmark: Observed mRNA = {wb['gse140217_hela_mrna_remaining_pct']}% (log2FC={wb['gse140217_hela_log2fc']}) | Residual = {wb['residual_pct_pred_minus_obs']:+.2f}%")


if __name__ == "__main__":
    main()
