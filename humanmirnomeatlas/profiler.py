#!/usr/bin/env python3
"""
Standalone Dynamic Experimental Data Profiler for HumanMiRNomeAtlas (v3.0.0):
  1. RT-qPCR / Immunoblot / IFA Kinetic Concordance Profiler (`--qpcr`):
     Compares user-measured 24 h mRNA (ddCt / log2FC) and 36-72 h protein fold-changes against
     coupled RK4 Virtual Cell predictions, flags kinetic protein-lag false negatives, and annotates
     DepMap CRISPR Chronos lethality (MDA-MB-231 / MCF-7 / Pan-Cancer) + ChEMBL sub-100 nM inhibitors.
  2. Small-RNA-seq 5p:3p Cleavage & ZSWIM8 TDMD Substrate Scorer (`--smallrna`):
     Computes paired canonical 5p:3p duplex ratios, AGO2-dependent miR-451a vs miR-144-5p control,
     and ZSWIM8 TDMD guide-strand instability signatures.
  3. Exact Fisher / Log-Gamma Hypergeometric Targetome & Pathway ORA (`--ora`):
     Computes one-tailed hypergeometric p-values and Benjamini-Hochberg BH-FDR across the curated
     HumanMiRNomeAtlas .GMT gene-set library (zero external packages).
"""
import argparse
import csv
import json
import math
import pathlib
import re
import sys
from typing import Any, Dict, List

from . import AtlasClient
from .virtual_cell import simulate_coupled_rk4

MIR_ARM_RE = re.compile(r"^(hsa-(?:mir|let-7)[a-z0-9-]+)-(5p|3p)$", re.I)


def _log_choose(n: int, k: int) -> float:
    if k < 0 or k > n:
        return -math.inf
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def hypergeom_sf(k_overlap: int, n_universe: int, K_set: int, n_query: int) -> float:
    """Exact one-tailed hypergeometric survival function P(X >= k_overlap) via math.lgamma."""
    if k_overlap <= 0:
        return 1.0
    max_k = min(K_set, n_query)
    if k_overlap > max_k:
        return 0.0
    denom = _log_choose(n_universe, n_query)
    terms = []
    for x in range(k_overlap, max_k + 1):
        lp = _log_choose(K_set, x) + _log_choose(n_universe - K_set, n_query - x) - denom
        terms.append(lp)
    m_max = max(terms)
    p = math.exp(m_max) * sum(math.exp(t - m_max) for t in terms)
    return min(1.0, max(0.0, p))


def run_hypergeometric_ora(query_genes: List[str], gmt_sets: List[Dict[str, Any]], universe_n: int = 19888) -> List[Dict[str, Any]]:
    qset = {g.strip().upper() for g in query_genes if g.strip()}
    if not qset:
        return []
    raw_hits = []
    for gs in gmt_sets:
        sgenes = {x.strip().upper() for x in gs["genes"] if x.strip()}
        ov = sorted(qset & sgenes)
        if not ov:
            continue
        K = len(sgenes)
        n = len(qset)
        k = len(ov)
        expected = (n * K) / max(1.0, float(universe_n))
        fold_enr = k / max(expected, 1e-9)
        pval = hypergeom_sf(k, universe_n, K, n)
        raw_hits.append({
            "gene_set_id": gs["id"],
            "description": gs["description"],
            "overlap_k": k,
            "set_size_K": K,
            "fold_enrichment": round(fold_enr, 3),
            "p_value": pval,
            "overlap_genes": ov,
        })
    raw_hits.sort(key=lambda r: (r["p_value"], -r["fold_enrichment"]))
    m_tests = max(1, len(gmt_sets))
    prev_q = 1.0
    for rank_rev in range(len(raw_hits) - 1, -1, -1):
        r = raw_hits[rank_rev]
        bh = min(prev_q, (r["p_value"] * m_tests) / (rank_rev + 1))
        r["fdr_q"] = bh
        prev_q = bh
    return raw_hits


def profile_qpcr_rows(rows: List[Dict[str, str]], mirna_id: str, client: AtlasClient, context: str = "breast", mode: str = "mimic2p5") -> Dict[str, Any]:
    m = client.get_mirna(mirna_id)
    if not m:
        raise ValueError(f"Unknown miRNA: {mirna_id}")
    genes = client.get_genes_biochem()
    tgts_list = client.get_targets(m["id"], uncapped=True) or client.get_targets(m["id"], uncapped=False)
    tgt_map = {t["sym"].upper(): t for t in tgts_list}

    results = []
    sq_errs = []
    for r in rows:
        sym = (r.get("gene") or r.get("symbol") or r.get("Gene") or r.get("target") or "").strip().upper()
        if not sym:
            continue
        obs_mrna_l2fc = None
        if r.get("log2FC_mRNA_24h") not in (None, ""):
            obs_mrna_l2fc = float(r["log2FC_mRNA_24h"])
        elif r.get("ddCt_24h") not in (None, ""):
            obs_mrna_l2fc = -float(r["ddCt_24h"])
        elif r.get("fold_change_24h") not in (None, ""):
            obs_mrna_l2fc = math.log2(max(1e-6, float(r["fold_change_24h"])))

        obs_prot_pct = None
        if r.get("protein_pct_38h") not in (None, ""):
            obs_prot_pct = float(r["protein_pct_38h"])
        elif r.get("log2FC_protein_38h") not in (None, ""):
            obs_prot_pct = 100.0 * (2.0 ** float(r["log2FC_protein_38h"]))

        g = genes.get(sym, {})
        t = tgt_map.get(sym)
        is_validated = t is not None
        if t is None:
            t = {"sym": sym, "kd": 220.0, "tm0": g.get("tm0", 4.5), "tp0": g.get("tp0", 20.0), "alpha": 0.12, "beta": 0.03}

        sim = simulate_coupled_rk4(m, t, g, context=context, mode=mode)
        pred_m24 = sim["snapshots"]["24h"]["mRNA_pct"]
        pred_p24 = sim["snapshots"]["24h"]["Protein_pct"]
        pred_p38 = sim["snapshots"]["38h"]["Protein_pct"]
        pred_p72 = sim["snapshots"]["72h"]["Protein_pct"]

        obs_m24_pct = round(100.0 * (2.0 ** obs_mrna_l2fc), 2) if obs_mrna_l2fc is not None else None
        res_m24 = round(pred_m24 - obs_m24_pct, 2) if obs_m24_pct is not None else None
        if res_m24 is not None:
            sq_errs.append(res_m24 ** 2)

        lag_note = "Direct AGO2-RISC repression concordant"
        if is_validated and (sim["parameters"]["protein_t12_hr"] or 0) >= 24.0:
            lag_note = f"Slow-turnover protein (t1/2={sim['parameters']['protein_t12_hr']}h): assay WB/IFA at >=48-72h"
        elif not is_validated and obs_m24_pct is not None and obs_m24_pct < 75.0:
            lag_note = "Indirect downstream transcriptional cascade (non-MRE target, e.g. EMT effector)"

        results.append({
            "gene": sym,
            "is_validated_direct_target": is_validated,
            "ago2_Kd_pM": sim["parameters"]["effective_ago2_Kd_pM"] if is_validated else None,
            "observed_24h_mRNA_pct": obs_m24_pct,
            "predicted_24h_mRNA_pct": pred_m24,
            "residual_24h_mRNA_pct": res_m24,
            "observed_38h_protein_pct": round(obs_prot_pct, 2) if obs_prot_pct is not None else None,
            "predicted_24h_protein_pct": pred_p24,
            "predicted_38h_protein_pct": pred_p38,
            "predicted_72h_protein_pct": pred_p72,
            "depmap_mdamb231_chronos": g.get("chr_mda"),
            "depmap_pancan_chronos": g.get("chr_pan"),
            "best_chembl_potency_nM": g.get("ic50"),
            "best_chembl_ligand": g.get("lig"),
            "kinetic_interpretation": lag_note,
        })

    rmse = round(math.sqrt(sum(sq_errs) / len(sq_errs)), 2) if sq_errs else None
    return {"mirna_id": m["id"], "context": context, "mode": mode, "rmse_24h_mrna_pct": rmse, "genes_profiled": len(results), "rows": results}


def profile_smallrna_rows(rows: List[Dict[str, str]]) -> Dict[str, Any]:
    rpm_map: Dict[str, float] = {}
    for r in rows:
        mid = (r.get("mirna_id") or r.get("mature_mirna_id") or r.get("miRNA") or "").strip().lower()
        val_s = r.get("rpm") or r.get("RPM") or r.get("tpm") or r.get("TPM") or "0"
        if mid:
            rpm_map[mid] = float(val_s)

    by_stem: Dict[str, Dict[str, float]] = {}
    for mid, v in rpm_map.items():
        mt = MIR_ARM_RE.match(mid)
        if mt:
            by_stem.setdefault(mt.group(1), {})[mt.group(2).lower()] = v

    duplex_ratios = []
    sum_5p, sum_tot = 0.0, 0.0
    for stem, arms in sorted(by_stem.items()):
        if "5p" in arms and "3p" in arms and (arms["5p"] + arms["3p"]) >= 10.0:
            r5, r3 = arms["5p"], arms["3p"]
            sum_5p += r5
            sum_tot += (r5 + r3)
            duplex_ratios.append({"hairpin": stem, "rpm_5p": r5, "rpm_3p": r3, "log2_5p_3p": round(math.log2((r5 + 1.0) / (r3 + 1.0)), 3)})

    tdmd_markers = []
    for label, guide, stars in [
        ("hsa-miR-7-5p (CYRANO/LINC00632 TDMD)", "hsa-mir-7-5p", ["hsa-mir-7-1-3p", "hsa-mir-7-3p"]),
        ("hsa-miR-29b-3p (NREP TDMD)", "hsa-mir-29b-3p", ["hsa-mir-29b-1-5p", "hsa-mir-29b-5p"]),
        ("hsa-miR-30c-5p (SERPINE1 TDMD)", "hsa-mir-30c-5p", ["hsa-mir-30c-1-3p", "hsa-mir-30c-3p"]),
        ("hsa-miR-221-3p (BCL2L11 TDMD)", "hsa-mir-221-3p", ["hsa-mir-221-5p"]),
    ]:
        if guide in rpm_map:
            star_v = max([rpm_map.get(s, 0.0) for s in stars] + [0.0])
            tdmd_markers.append({"substrate": label, "guide_rpm": rpm_map[guide], "passenger_rpm": star_v, "log2_guide_vs_passenger": round(math.log2((rpm_map[guide] + 1.0) / (star_v + 1.0)), 3)})

    m451 = rpm_map.get("hsa-mir-451a")
    m144 = rpm_map.get("hsa-mir-144-5p")
    return {
        "detected_mirnas_n": len(rpm_map),
        "expressed_canonical_duplexes_n": len(duplex_ratios),
        "global_5p_arm_fraction": round(sum_5p / sum_tot, 4) if sum_tot > 0 else None,
        "mean_duplex_log2_5p_3p": round(sum(d["log2_5p_3p"] for d in duplex_ratios) / len(duplex_ratios), 3) if duplex_ratios else None,
        "ago2_slicer_mir451a_minus_mir144_log2": round(math.log2((m451 + 1.0) / (m144 + 1.0)), 3) if (m451 is not None and m144 is not None) else None,
        "zswim8_tdmd_substrates": tdmd_markers,
        "top_duplexes": duplex_ratios[:20],
    }


def _read_table(path: pathlib.Path) -> List[Dict[str, str]]:
    txt = path.read_text(encoding="utf-8").strip()
    if not txt:
        return []
    delim = "\t" if "\t" in txt.splitlines()[0] else ","
    return list(csv.DictReader(txt.splitlines(), delimiter=delim))


def main() -> None:
    ap = argparse.ArgumentParser(description="HumanMiRNomeAtlas Dynamic Experimental RT-qPCR, Small-RNA & ORA Profiler")
    ap.add_argument("--qpcr", default=None, help="Path to RT-qPCR / WB / IFA table (.tsv or .csv)")
    ap.add_argument("--mirna", default="hsa-miR-130a-3p", help="Perturbed mature miRNA ID for --qpcr simulation")
    ap.add_argument("--context", default="breast", help="Lineage context for --qpcr simulation (default: breast)")
    ap.add_argument("--mode", default="mimic2p5", help="Dose mode for --qpcr simulation (default: mimic2p5)")
    ap.add_argument("--smallrna", default=None, help="Path to small-RNA-seq RPM/TPM table (.tsv or .csv)")
    ap.add_argument("--ora", default=None, help="Path to newline/comma-separated human gene list (.txt)")
    ap.add_argument("--json", action="store_true", help="Output structured JSON")
    args = ap.parse_args()

    client = AtlasClient()
    if args.qpcr:
        rows = _read_table(pathlib.Path(args.qpcr))
        res = profile_qpcr_rows(rows, args.mirna, client, context=args.context, mode=args.mode)
        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(f"=== RT-qPCR & Protein Lag Kinetic Concordance ({res['mirna_id']}, context={res['context']}, RMSE={res['rmse_24h_mrna_pct']}%) ===")
            for r in res["rows"]:
                tag = "DIRECT" if r["is_validated_direct_target"] else "INDIR "
                print(f"  {r['gene']:8s} [{tag}] Obs24h={str(r['observed_24h_mRNA_pct']):>6s}% vs Pred24h={r['predicted_24h_mRNA_pct']:5.1f}% | PredProt38h={str(r['predicted_38h_protein_pct']):>5s}% | MDA-Chronos={str(r['depmap_mdamb231_chronos']):>6s} | {r['kinetic_interpretation']}")
        return

    if args.smallrna:
        rows = _read_table(pathlib.Path(args.smallrna))
        res = profile_smallrna_rows(rows)
        print(json.dumps(res, indent=2))
        return

    if args.ora:
        raw_txt = pathlib.Path(args.ora).read_text(encoding="utf-8")
        glist = [x.strip() for x in re.split(r"[\s,;]+", raw_txt) if x.strip()]
        hits = run_hypergeometric_ora(glist, client.get_gmt_sets())
        if args.json:
            print(json.dumps(hits[:25], indent=2))
        else:
            print(f"=== Hypergeometric Targetome & Pathway ORA ({len(glist)} query genes) ===")
            for h in hits[:15]:
                print(f"  {h['gene_set_id']:44s} | k={h['overlap_k']:2d}/{h['set_size_K']:3d} | FE={h['fold_enrichment']:5.2f}x | p={h['p_value']:.2e} | FDR={h['fdr_q']:.2e} | {','.join(h['overlap_genes'][:8])}")
        return

    ap.print_help()


if __name__ == "__main__":
    main()
