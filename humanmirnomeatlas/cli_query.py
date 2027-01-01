#!/usr/bin/env python3
"""
CLI & Programmatic Query Interface for HumanMiRNomeAtlas (v3.0.0).
Queries any of 2,789 mature human miRNAs, 1,861 folded precursors, 18,693+ biochemically characterized
human target genes, DepMap CRISPR Chronos scores, ChEMBL nM ligands, and all 1,398,676 uncapped pairs.
"""
import argparse
import json
import sys
from typing import Any, Dict

from . import AtlasClient


def main() -> None:
    ap = argparse.ArgumentParser(description="Query HumanMiRNomeAtlas v3.0 (miRNA, Target Gene, Seed, or Uncapped Pair)")
    ap.add_argument("query", nargs="?", default="hsa-miR-130a-3p", help="Mature miRNA ID (e.g. hsa-miR-130a-3p), HGNC symbol (MIR130A), or accession")
    ap.add_argument("--target", default=None, help="Inspect specific validated human target gene (e.g. TGFBR1) or reverse-search target")
    ap.add_argument("--seed", default=None, help="Filter mature human miRNAs sharing exact 7mer-m8 seed (e.g. AGUGCAA)")
    ap.add_argument("--uncapped", action="store_true", help="Load full uncapped targetome shard (100%% of validated targets)")
    ap.add_argument("--top", type=int, default=15, help="Number of top targets to display (default: 15)")
    ap.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    args = ap.parse_args()

    client = AtlasClient()
    idx = client.get_index()
    genes = client.get_genes_biochem()

    if args.seed:
        sd = args.seed.strip().upper().replace("T", "U")
        hits = [m for m in idx["mirnas"] if (m.get("seed") or "").upper() == sd]
        if args.json:
            print(json.dumps(hits, indent=2))
        else:
            print(f"Found {len(hits)} human mature miRNAs with seed 5'-{sd}-3':")
            for h in hits:
                print(f"  {h['id']:20s} ({h.get('hgnc','')}, {h.get('chrom','')}) | t1/2={h.get('hl')} h | Kd8={h.get('kd8')} pM | Targets={h.get('n_val')}")
        return

    m = client.get_mirna(args.query)
    if not m:
        # Check if user passed a target gene symbol directly as positional query
        q_up = args.query.strip().upper()
        if q_up in genes:
            g = genes[q_up]
            reg_mirs = idx.get("target_to_mirs", {}).get(q_up.lower(), [])
            payload = {"target_symbol": q_up, "biochemistry_and_pharmacology": g, "top_regulating_mirnas": reg_mirs}
            if args.json:
                print(json.dumps(payload, indent=2))
            else:
                print(f"=== Human Target Molecule: {q_up} (UniProt {g.get('uacc','ncRNA')}) ===")
                print(f"mRNA t1/2: Consensus={g.get('tm0')} h | MCF-7 Breast={g.get('tm_mcf7')} h | HeLa={g.get('tm_hela')} h")
                print(f"Protein t1/2: Primary Human SILAC={g.get('tp0')} h | pI={g.get('pI')} | Instability={g.get('ii')} | EC={g.get('ec','None')}")
                print(f"3D Structure: PDB={g.get('pdb','AF-only')} ({g.get('pdb_res','—')} A) | AlphaFold v6 mean pLDDT={g.get('plddt')}")
                print(f"DepMap CRISPR Chronos: MDA-MB-231={g.get('chr_mda','—')} | MCF-7={g.get('chr_mcf','—')} | Pan-Cancer={g.get('chr_pan','—')} | Essential={bool(g.get('ess'))}")
                print(f"ChEMBL Potency: Best={g.get('ic50','—')} nM ({g.get('ic50_t','')}, pChEMBL={g.get('pch','—')}, Ligand={g.get('lig','—')}) | Approved Drugs={g.get('n_drg',0)}")
                print(f"Validated Regulating Human miRNAs ({len(reg_mirs)} indexed): {', '.join(reg_mirs[:18])}")
            return
        sys.exit(f"Error: '{args.query}' did not match any human miRNA or target gene.")

    tgts = client.get_targets(m["id"], uncapped=args.uncapped or bool(args.target))
    if not tgts:
        tgts = client.get_targets(m["id"], uncapped=False)

    if args.target:
        tsym = args.target.strip().upper()
        hit = next((t for t in tgts if t["sym"].upper() == tsym), None)
        if hit is None:
            all_u = client.get_targets(m["id"], uncapped=True)
            hit = next((t for t in all_u if t["sym"].upper() == tsym), None)
        g = genes.get(tsym, {})
        out: Dict[str, Any] = {"mirna": m, "target_symbol": tsym, "interaction_kinetics": hit, "target_biochemistry": g}
        if args.json:
            print(json.dumps(out, indent=2))
        else:
            print(f"=== {m['id']} ({m.get('acc')}, {m.get('hgnc')}) -> Target {tsym} ===")
            print(f"Mature Sequence : 5'-{m.get('seq')}-3' (Seed: {m.get('seed')}, 5'-nt={m.get('nt5')}, AGO2-MID Kd={m.get('mid_kd')} mM)")
            print(f"Precursor Folding: dG_MFE={m.get('pre_mfe')} kcal/mol | dG_ens={m.get('pre_ens')} kcal/mol | miRNA t1/2={m.get('hl')} h ({m.get('hl_tier')})")
            if hit:
                print(f"Validated Edge  : {'Tier-1 Functional Reporter/WB' if hit.get('str') else 'Validated CLIP/MTI'} ({hit.get('pmids')} PMIDs, MREs={hit.get('mres')}, 8mer={hit.get('n8')})")
                print(f"AGO2 Kinetics   : Kd_eff={hit.get('kd')} pM | Dwell={hit.get('dwell')} s | mRNA t1/2: {hit.get('tm0')} h -> {hit.get('tm1')} h | Prot T50 Lag={hit.get('t50')} h")
                if hit.get("emp_fc") is not None:
                    print(f"Wet-Lab GSE140217: HeLa Transfection log2FC={hit.get('emp_fc')} ({round(100*(2**hit['emp_fc']),1)}% remaining)")
            else:
                print(f"Interaction Note: {tsym} is not in the validated multiMiR catalog for {m['id']}.")
            print(f"Target Biochem  : UniProt={g.get('uacc','—')} | PDB={g.get('pdb','AF-only')} | AF pLDDT={g.get('plddt','—')} | pI={g.get('pI','—')} | EC={g.get('ec','—')}")
            print(f"DepMap & ChEMBL : MDA-MB-231 Chronos={g.get('chr_mda','—')} | PanCan Chronos={g.get('chr_pan','—')} | Best ChEMBL={g.get('ic50','—')} nM ({g.get('lig','—')})")
        return

    if args.json:
        print(json.dumps({"mirna": m, "targets_loaded": len(tgts), "top_targets": tgts[:args.top]}, indent=2))
    else:
        print(f"=== {m['id']} ({m.get('acc')} | {m.get('hgnc')} | {m.get('chrom')}:{m.get('pos')} {m.get('strand')}) ===")
        print(f"Sequence : 5'-{m.get('seq')}-3' (Seed 2-8: {m.get('seed')}, 5'-{m.get('nt5')} MID Kd={m.get('mid_kd')} mM, 8mer Kd={m.get('kd8')} pM)")
        print(f"Hairpin  : dG_MFE={m.get('pre_mfe')} kcal/mol | Ensemble={m.get('pre_ens')} kcal/mol | Boltzmann={m.get('pre_prob')}")
        print(f"Turnover : Steady t1/2={m.get('hl')} h ({m.get('hl_tier')}) | ZSWIM8 TDMD={m.get('is_tdmd')} ({m.get('tdmd_mult')}x) | MDA-MB-231={m.get('mda_tpm')} TPM")
        print(f"Targets  : {m.get('n_val')} total validated ({m.get('n_str')} Tier-1 functional; {m.get('n_ess_mda', 0)} MDA-MB-231 CRISPR-essential)")
        print(f"\nTop {min(args.top, len(tgts))} Ranked Targets (of {len(tgts)} loaded):")
        for idx_t, t in enumerate(tgts[:args.top], 1):
            g = genes.get(t["sym"], {})
            tier = "Tier-1" if t.get("str") else "CLIP  "
            ic = f"{g['ic50']} nM" if g.get("ic50") is not None else "—"
            ch_mda = f"{g['chr_mda']:+.2f}" if g.get("chr_mda") is not None else "—"
            print(f"  {idx_t:2d}. {t['sym']:10s} [{tier}] Kd={str(t.get('kd')):>6s} pM | mRNA {t.get('tm0')}->{t.get('tm1')}h | Prot t1/2={str(g.get('tp0','—')):>5s}h | MDA-Chronos={ch_mda:>6s} | ChEMBL={ic}")


if __name__ == "__main__":
    main()
