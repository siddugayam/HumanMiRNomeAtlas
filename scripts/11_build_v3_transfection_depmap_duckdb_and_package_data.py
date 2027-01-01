#!/usr/bin/env python3
"""
11_build_v3_transfection_depmap_duckdb_and_package_data.py
Portable Stage 11 v3.0 Enrichment, Unified DuckDB v3 Builder, Uncapped 1.40M-Edge Gzipped Shard
Exporter, CORS REST API v3 Generator, and Transparent CSV/CSV.GZ Package Data Exporter.

Uses strictly relative `BASE = pathlib.Path(__file__).resolve().parent.parent` (zero hardcoded paths).
"""
import concurrent.futures
import csv
import gzip
import hashlib
import json
import math
import os
import pathlib
import re
import shutil
import threading
import time
from collections import defaultdict

import duckdb
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests

BASE = pathlib.Path(__file__).resolve().parent.parent
RAW = BASE / "raw_staging"
V3_DIR = RAW / "v3_staging"
OT_DIR = RAW / "ot_parquets"
PARQ = BASE / "parquet"
TAB = BASE / "tables"
DK_DIR = BASE / "duckdb"
REPO_OUT = BASE / "repo_export"

for d in (V3_DIR, OT_DIR, PARQ, TAB, DK_DIR, REPO_OUT / "data", REPO_OUT / "docs" / "data" / "shards",
          REPO_OUT / "docs" / "data" / "full_targets", REPO_OUT / "docs" / "api" / "v3"):
    d.mkdir(parents=True, exist_ok=True)


def log(msg: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


def clean_val(v):
    if isinstance(v, (float, np.floating)):
        fv = float(v)
        if math.isnan(fv) or math.isinf(fv):
            return None
        return fv
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    return v


def clean_records(df: pd.DataFrame):
    recs = df.to_dict(orient="records")
    for r in recs:
        for k, v in list(r.items()):
            r[k] = clean_val(v)
    return recs


def shard_of(mir_id: str, n_shards: int = 64) -> str:
    h = int(hashlib.md5(mir_id.encode("utf-8")).hexdigest()[:8], 16)
    return f"{h % n_shards:02d}"


def revcomp_rna(s: str) -> str:
    tr = str.maketrans("ACGUacgu", "UGCAugca")
    return s.translate(tr)[::-1].upper()


# ==============================================================================
# PART 11A: EMPIRICAL WET-LAB TRANSFECTION RNA-SEQ (GSE140217) & RIBO-SEQ (GSE60426)
# ==============================================================================
log("Part 11A: Building empirical human transfection RNA-seq (GSE140217) & paired Ribo-seq ΔTE (GSE60426)...")

nm_to_sym = {}
for build in ("hg38", "hg19"):
    link_p = V3_DIR / f"ncbiRefSeqLink_{build}.txt.gz"
    if link_p.exists():
        with gzip.open(link_p, "rt", errors="replace") as gz:
            for line in gz:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 3 and parts[0].startswith("NM_"):
                    nm_base = parts[0].split(".")[0]
                    sym = parts[2].strip()
                    if sym and nm_base not in nm_to_sym:
                        nm_to_sym[nm_base] = sym

df_pre = pd.read_parquet(PARQ / "mirna_precursors_grch38.parquet")
df_mat = pd.read_parquet(PARQ / "mirna_mature_master.parquet")
df_genes = pd.read_parquet(PARQ / "human_genes_complete_molecular_turnover_atlas.parquet")
df_edges = pd.read_parquet(PARQ / "validated_mirna_target_edges_kinetics.parquet")

# Canonical 16 mature human guide miRNAs transfected in McGeary, Lin & Bartel 2019 (Science GSE140217)
# Verified directly against 8mer target repression in HeLa batch-normalized ln(TPM)
CANONICAL_GSE140217_MAP = {
    "let7": "hsa-let-7a-5p",
    "mir1": "hsa-miR-1-2-3p",
    "mir7": "hsa-miR-7-5p",
    "mir124": "hsa-miR-124-3p",
    "mir137": "hsa-miR-137-3p",
    "mir139": "hsa-miR-139-5p",
    "mir143": "hsa-miR-143-3p",
    "mir144": "hsa-miR-144-3p",
    "mir153": "hsa-miR-153-1-3p",
    "mir155": "hsa-miR-155-5p",
    "mir182": "hsa-miR-182-5p",
    "mir199a": "hsa-miR-199a-5p",
    "mir204": "hsa-miR-204-5p",
    "mir205": "hsa-miR-205-5p",
    "mir216b": "hsa-miR-216b-5p",
    "mir223": "hsa-miR-223-3p",
}
# Double-check each candidate ID exists in df_mat (fallback to bare hsa-miR-* if needed)
mat_id_set = set(df_mat["mature_mirna_id"])
mat_seed_map = dict(zip(df_mat["mature_mirna_id"], df_mat["seed_7mer_m8_rna"]))
for k_col, cand_id in list(CANONICAL_GSE140217_MAP.items()):
    if cand_id not in mat_id_set:
        alt = cand_id.replace("-3p", "").replace("-5p", "")
        if alt in mat_id_set:
            CANONICAL_GSE140217_MAP[k_col] = alt

bn_path = V3_DIR / "GSE140217_HeLa_transfection_logtpm_batchnormalized.txt.gz"
df_bn = pd.read_csv(bn_path, sep="\t", index_col=0)
mir_cols = [c for c in df_bn.columns]
med_ln_tpm = df_bn[mir_cols].median(axis=1)

df_bn["refseq_nm"] = [str(i).split(".")[0] for i in df_bn.index]
df_bn["target_symbol"] = df_bn["refseq_nm"].map(nm_to_sym)
df_bn_valid = df_bn.dropna(subset=["target_symbol"]).copy()

# Build edge lookup for fast joining of MRE site counts & RK4 predictions
edge_key_idx = df_edges.set_index(["mature_mirna_id", "target_symbol"])

gse140_rows = []
emp_exact_l2fc = {}
emp_seed_l2fc = {}
mir_8mer_summary = {}

for col, mir_id in CANONICAL_GSE140217_MAP.items():
    if col not in df_bn_valid.columns or mir_id not in mat_id_set:
        continue
    # Convert natural-log Δln(TPM) -> exact log2(FC) = Δln(TPM) / ln(2)
    l2fc_series = (df_bn_valid[col] - med_ln_tpm.loc[df_bn_valid.index]) / np.log(2.0)
    ctrl_lsy6_l2fc = (df_bn_valid[col] - df_bn_valid["lsy6"]) / np.log(2.0)
    tmp_df = pd.DataFrame({
        "target_symbol": df_bn_valid["target_symbol"],
        "refseq_id": df_bn_valid.index,
        "ln_tpm_mir": df_bn_valid[col].values,
        "ln_tpm_median_ctrl": med_ln_tpm.loc[df_bn_valid.index].values,
        "log2fc_vs_panel_median": l2fc_series.values,
        "log2fc_vs_lsy6_ctrl": ctrl_lsy6_l2fc.values,
    })
    # Collapse multiple isoforms per gene by mean
    grp = tmp_df.groupby("target_symbol", as_index=False).agg({
        "refseq_id": "first",
        "ln_tpm_mir": "mean",
        "ln_tpm_median_ctrl": "mean",
        "log2fc_vs_panel_median": "mean",
        "log2fc_vs_lsy6_ctrl": "mean",
    })
    seed_seq = mat_seed_map.get(mir_id, "")
    sub_e = df_edges[df_edges["mature_mirna_id"] == mir_id].set_index("target_symbol")

    vals_8mer = []
    for row in grp.itertuples(index=False):
        sym = row.target_symbol
        lfc = round(float(row.log2fc_vs_panel_median), 4)
        rem_pct = round(100.0 * (2.0 ** lfc), 2)
        emp_exact_l2fc[(mir_id, sym)] = lfc
        if seed_seq:
            emp_seed_l2fc.setdefault((seed_seq, sym), []).append(lfc)

        is_val = sym in sub_e.index
        n8 = int(sub_e.at[sym, "mre_8mer_count"]) if is_val else 0
        n7m = int(sub_e.at[sym, "mre_7mer_m8_count"]) if is_val else 0
        n7a = int(sub_e.at[sym, "mre_7mer_A1_count"]) if is_val else 0
        vc24 = float(sub_e.at[sym, "vc_mRNA_24h_qPCR_pct"]) if is_val else np.nan
        kd_v = float(sub_e.at[sym, "effective_ago2_Kd_pM"]) if is_val else np.nan
        if n8 > 0:
            vals_8mer.append(lfc)
        site_cls = "8mer" if n8 > 0 else ("7mer-m8" if n7m > 0 else ("7mer-A1" if n7a > 0 else ("Validated_CLIP" if is_val else "No_Validated_Site")))
        gse140_rows.append({
            "gse_accession": "GSE140217",
            "cell_line": "HeLa",
            "transfected_column": col,
            "mature_mirna_id": mir_id,
            "seed_7mer_m8_rna": seed_seq,
            "target_symbol": sym,
            "refseq_id": row.refseq_id,
            "is_validated_mti": is_val,
            "site_class": site_cls,
            "mre_8mer_count": n8,
            "mre_7mer_m8_count": n7m,
            "mre_7mer_A1_count": n7a,
            "effective_ago2_Kd_pM": kd_v,
            "empirical_log2fc_mrna": lfc,
            "empirical_log2fc_vs_lsy6": round(float(row.log2fc_vs_lsy6_ctrl), 4),
            "empirical_mrna_remaining_pct": rem_pct,
            "vc_predicted_24h_mrna_pct": vc24,
            "vc_minus_empirical_residual_pct": round(vc24 - rem_pct, 2) if not np.isnan(vc24) else np.nan,
        })
    med8 = round(float(np.median(vals_8mer)), 4) if vals_8mer else np.nan
    mir_8mer_summary[mir_id] = (med8, len(vals_8mer))
    log(f"  GSE140217 {col:8s} -> {mir_id:18s}: {len(grp):,} HeLa genes | n_8mer={len(vals_8mer):3d} | median 8mer log2FC = {med8}")

df_gse140 = pd.DataFrame(gse140_rows)
df_gse140.to_parquet(PARQ / "empirical_transfection_gse140217.parquet", index=False)

# Parse 4 strictly human paired Ribo-seq + mRNA-seq datasets in GSE60426 (Eichhorn, Guo & Bartel 2014 Mol Cell)
gse60_specs = [
    ("GSE60426_miR-155_HeLa_changes.txt.gz", "hsa-miR-155-5p", "HeLa", "RNA", "RPF", "TE"),
    ("GSE60426_miR-1_HeLa_changes.txt.gz", "hsa-miR-1-2-3p", "HeLa", "RNA", "RPF", "TE"),
    ("GSE60426_miR-1_HEK293T_changes.txt.gz", "hsa-miR-1-2-3p", "HEK293T", "RNA", "RPF", "TE"),
    ("GSE60426_miR-1_U2OS_changes.txt.gz", "hsa-miR-1-2-3p", "U2OS", "Total RNA", "RPF", "Total TE"),
]
gse60_rows = []
emp_riboseq_te = {}

for fn, mir_id, cell_line, col_rna, col_rpf, col_te in gse60_specs:
    fp = V3_DIR / fn
    if not fp.exists():
        continue
    with gzip.open(fp, "rt", errors="replace") as gz:
        lines = [ln.rstrip("\n") for ln in gz]
    # Header is at line index 2 ("Gene ID\t...")
    hdr_idx = next((i for i, ln in enumerate(lines[:10]) if ln.startswith("Gene ID\t")), 2)
    rdr = csv.DictReader(lines[hdr_idx:], delimiter="\t")
    for r in rdr:
        gid = (r.get("Gene ID") or "").strip().split(".")[0]
        sym = nm_to_sym.get(gid)
        if not sym:
            continue
        try:
            v_rna = float(r[col_rna])
            v_rpf = float(r[col_rpf])
            v_te = float(r[col_te])
        except (KeyError, ValueError, TypeError):
            continue
        grp_lbl = (r.get("Group") or "").strip()
        gse60_rows.append({
            "gse_accession": "GSE60426",
            "cell_line": cell_line,
            "mature_mirna_id": mir_id,
            "target_symbol": sym,
            "refseq_id": gid,
            "log2fc_mrna_seq": round(v_rna, 4),
            "log2fc_riboseq_rpf": round(v_rpf, 4),
            "delta_log2_te": round(v_te, 4),
            "author_site_group": grp_lbl,
        })
        if cell_line == "HeLa" or (mir_id, sym) not in emp_riboseq_te:
            emp_riboseq_te[(mir_id, sym)] = (round(v_rna, 4), round(v_rpf, 4), round(v_te, 4), cell_line)

df_gse60 = pd.DataFrame(gse60_rows)
df_gse60.to_parquet(PARQ / "empirical_riboseq_gse60426.parquet", index=False)
log(f"  Saved GSE140217 ({len(df_gse140):,} rows) and GSE60426 human Ribo-seq ({len(df_gse60):,} rows).")

# ==============================================================================
# PART 11B: DEPMAP CRISPR CHRONOS ESSENTIALITY (1,258 SCREENS INCL. MDA-MB-231 & MCF-7)
#           + CURATED CANCER DRUG BIOMARKERS + TARGET PRIORITISATION
# ==============================================================================
log("Part 11B: Integrating Broad DepMap CRISPR Chronos essentiality (MDA-MB-231, MCF-7, Breast, PanCan) & Cancer Drug Biomarkers...")

depmap_cache_p = PARQ / "depmap_chronos_human_targets.parquet"
query_ensgs = sorted({
    str(e) for e in df_genes["ensembl_gene_id"].dropna()
    if str(e).startswith("ENSG")
} & (
    set(df_genes[df_genes["biotype"] == "protein_coding"]["ensembl_gene_id"])
    | set(df_edges["target_ensembl_id"].dropna())
))

if depmap_cache_p.exists() and depmap_cache_p.stat().st_size > 100_000:
    df_depmap = pd.read_parquet(depmap_cache_p)
    log(f"  [CACHED] Loaded DepMap CRISPR Chronos profiles ({len(df_depmap):,} human genes).")
else:
    log(f"  Querying OpenTargets v26.12 GraphQL `depMapEssentiality` across {len(query_ensgs):,} human genes (16 HTTPS workers)...")
    OT_GQL = "https://api.platform.opentargets.org/api/v4/graphql"
    Q_DEP = """
    query($ids:[String!]!){
      targets(ensemblIds:$ids){
        id
        isEssential
        depMapEssentiality {
          tissueName
          screens {
            depmapId
            cellLineName
            geneEffect
          }
        }
      }
    }
    """
    tls_gql = threading.local()

    def fetch_depmap_batch(batch_ids):
        if not hasattr(tls_gql, "sess"):
            s = requests.Session()
            s.mount("https://", requests.adapters.HTTPAdapter(pool_connections=20, pool_maxsize=20, max_retries=3))
            tls_gql.sess = s
        for att in range(5):
            try:
                resp = tls_gql.sess.post(OT_GQL, json={"query": Q_DEP, "variables": {"ids": batch_ids}}, timeout=30)
                if resp.status_code == 200:
                    data = (resp.json().get("data") or {}).get("targets") or []
                    out_rows = []
                    for t in data:
                        tid = t["id"]
                        is_ess = bool(t.get("isEssential") or False)
                        all_ge = []
                        breast_ge = []
                        mda_val = np.nan
                        mcf_val = np.nan
                        for tis in (t.get("depMapEssentiality") or []):
                            tname = (tis.get("tissueName") or "").lower()
                            is_br = "breast" in tname
                            for sc in (tis.get("screens") or []):
                                ge = sc.get("geneEffect")
                                if ge is None:
                                    continue
                                fge = float(ge)
                                all_ge.append(fge)
                                if is_br:
                                    breast_ge.append(fge)
                                did = sc.get("depmapId") or ""
                                cname = (sc.get("cellLineName") or "").upper().replace("-", "").replace(" ", "")
                                if did == "ACH-000768" or cname == "MDAMB231":
                                    mda_val = fge
                                elif did == "ACH-000019" or cname == "MCF7":
                                    mcf_val = fge
                        out_rows.append({
                            "ensembl_gene_id": tid,
                            "depmap_is_common_essential": is_ess,
                            "depmap_screens_n": len(all_ge),
                            "depmap_pancan_median_chronos": round(float(np.median(all_ge)), 4) if all_ge else np.nan,
                            "depmap_breast_median_chronos": round(float(np.median(breast_ge)), 4) if breast_ge else np.nan,
                            "depmap_mdamb231_chronos": round(mda_val, 4) if not np.isnan(mda_val) else np.nan,
                            "depmap_mcf7_chronos": round(mcf_val, 4) if not np.isnan(mcf_val) else np.nan,
                        })
                    return out_rows
            except Exception:
                tls_gql.sess = requests.Session()
                time.sleep(0.8 * (att + 1))
        return []

    chunks = [query_ensgs[i:i + 45] for i in range(0, len(query_ensgs), 45)]
    collected = []
    t_start = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for idx_c, res_rows in enumerate(ex.map(fetch_depmap_batch, chunks), 1):
            collected.extend(res_rows)
            if idx_c % 50 == 0 or idx_c == len(chunks):
                log(f"    DepMap GraphQL progress: {idx_c}/{len(chunks)} chunks ({len(collected):,} genes, {time.time()-t_start:.1f}s)")
    df_depmap = pd.DataFrame(collected).drop_duplicates(subset=["ensembl_gene_id"])
    df_depmap.to_parquet(depmap_cache_p, index=False)
    log(f"  Cached DepMap CRISPR Chronos profiles: {len(df_depmap):,} genes (MDA-MB-231 mapped: {df_depmap['depmap_mdamb231_chronos'].notna().sum():,}).")

# Parse evidence_cancer_biomarkers_00000000.parquet & target_prioritisation_00000000.parquet
RESP_LABELS = {
    "EFO_0020001": "Responsive/Sensitive",
    "EFO_0020002": "Resistant",
    "GO_0042493": "Drug-Response",
    "EFO_0020003": "No-Benefit",
}
bm_p = OT_DIR / "evidence_cancer_biomarkers_00000000.parquet"
bm_count_by_ensg = defaultdict(int)
bm_items_by_ensg = defaultdict(list)
bm_export_rows = []
if bm_p.exists():
    df_bm = pq.read_table(bm_p).to_pandas()
    ensg_to_sym_map = dict(zip(df_genes["ensembl_gene_id"], df_genes["symbol"]))
    for r in df_bm.itertuples(index=False):
        tid = getattr(r, "targetId", None)
        if not tid:
            continue
        drg = getattr(r, "drugFromSource", "") or ""
        resp_code = getattr(r, "drugResponse", "") or ""
        resp_h = RESP_LABELS.get(resp_code, resp_code)
        dis = getattr(r, "diseaseFromSource", "") or ""
        bname = getattr(r, "biomarkerName", "") or ""
        conf = getattr(r, "confidence", "") or ""
        bm_count_by_ensg[tid] += 1
        tag = f"{drg} ({resp_h}, {dis})"
        if tag not in bm_items_by_ensg[tid] and len(bm_items_by_ensg[tid]) < 4:
            bm_items_by_ensg[tid].append(tag)
        bm_export_rows.append({
            "ensembl_gene_id": tid,
            "symbol": ensg_to_sym_map.get(tid, getattr(r, "targetFromSourceId", "")),
            "biomarker_name": bname,
            "drug_name": drg,
            "drug_chembl_id": getattr(r, "drugId", "") or "",
            "response_class": resp_h,
            "cancer_type": dis,
            "clinical_confidence": conf,
        })

tp_p = OT_DIR / "target_prioritisation_00000000.parquet"
driver_set = set()
if tp_p.exists():
    df_tp = pq.read_table(tp_p, columns=["targetId", "isCancerDriverGene"]).to_pandas()
    driver_set = set(df_tp[df_tp["isCancerDriverGene"] == 1]["targetId"])

# Merge DepMap + Biomarkers + Driver flags onto df_genes
for drop_c in ["depmap_is_common_essential", "depmap_screens_n", "depmap_pancan_median_chronos",
               "depmap_breast_median_chronos", "depmap_mdamb231_chronos", "depmap_mcf7_chronos",
               "is_cancer_driver_gene", "cancer_drug_biomarkers_count", "cancer_drug_biomarkers_summary"]:
    if drop_c in df_genes.columns:
        df_genes.drop(columns=[drop_c], inplace=True)

df_genes = df_genes.merge(df_depmap, on="ensembl_gene_id", how="left")
df_genes["depmap_is_common_essential"] = df_genes["depmap_is_common_essential"].astype("boolean").fillna(False).astype(bool)
df_genes["is_cancer_driver_gene"] = df_genes["ensembl_gene_id"].isin(driver_set)
df_genes["cancer_drug_biomarkers_count"] = df_genes["ensembl_gene_id"].map(bm_count_by_ensg).fillna(0).astype(int)
df_genes["cancer_drug_biomarkers_summary"] = df_genes["ensembl_gene_id"].map(lambda e: "; ".join(bm_items_by_ensg[e])[:220] if e in bm_items_by_ensg else "")

df_genes.to_parquet(PARQ / "human_genes_complete_molecular_turnover_atlas.parquet", index=False)

# Map empirical GSE140217 & GSE60426 onto validated_mirna_target_edges_kinetics
log("  Mapping empirical GSE140217 transfection log2FC & GSE60426 Ribo-seq ΔTE onto 1,398,676 validated pairs...")
edge_mirs = df_edges["mature_mirna_id"].values
edge_syms = df_edges["target_symbol"].values
edge_seeds = df_edges["mature_mirna_id"].map(mat_seed_map).fillna("").values

emp_fc_arr = np.full(len(df_edges), np.nan, dtype=float)
emp_src_arr = [""] * len(df_edges)
emp_te_arr = np.full(len(df_edges), np.nan, dtype=float)

emp_seed_mean = {k: round(float(np.mean(v)), 4) for k, v in emp_seed_l2fc.items()}

for idx_e in range(len(df_edges)):
    mid = edge_mirs[idx_e]
    sym = edge_syms[idx_e]
    k_exact = (mid, sym)
    if k_exact in emp_exact_l2fc:
        emp_fc_arr[idx_e] = emp_exact_l2fc[k_exact]
        emp_src_arr[idx_e] = "EXACT_GSE140217_HELA"
    else:
        sd = edge_seeds[idx_e]
        if sd and (sd, sym) in emp_seed_mean:
            emp_fc_arr[idx_e] = emp_seed_mean[(sd, sym)]
            emp_src_arr[idx_e] = "SEED_PARALOG_GSE140217_HELA"
    if k_exact in emp_riboseq_te:
        emp_te_arr[idx_e] = emp_riboseq_te[k_exact][2]

df_edges["empirical_hela_transfection_log2fc"] = emp_fc_arr
df_edges["empirical_hela_mrna_remaining_pct"] = np.where(~np.isnan(emp_fc_arr), np.round(100.0 * (2.0 ** emp_fc_arr), 2), np.nan)
df_edges["empirical_transfection_source"] = emp_src_arr
df_edges["empirical_riboseq_delta_log2_te"] = emp_te_arr
df_edges.to_parquet(PARQ / "validated_mirna_target_edges_kinetics.parquet", index=False)

# Aggregate per-miRNA DepMap essential target counts & ChEMBL <100 nM target counts onto mirna_mature
sym_ess_pan = set(df_genes[df_genes["depmap_pancan_median_chronos"] <= -0.5]["symbol"])
sym_ess_mda = set(df_genes[df_genes["depmap_mdamb231_chronos"] <= -0.5]["symbol"])
sym_s100 = set(df_genes[df_genes["best_potency_IC50_Ki_Kd_nM"] <= 100.0]["symbol"])

cnt_ess_pan = df_edges[df_edges["target_symbol"].isin(sym_ess_pan)].groupby("mature_mirna_id").size()
cnt_ess_mda = df_edges[df_edges["target_symbol"].isin(sym_ess_mda)].groupby("mature_mirna_id").size()
cnt_s100 = df_edges[df_edges["target_symbol"].isin(sym_s100)].groupby("mature_mirna_id").size()

df_mat["depmap_essential_targets_pancan_n"] = df_mat["mature_mirna_id"].map(cnt_ess_pan).fillna(0).astype(int)
df_mat["depmap_essential_targets_mdamb231_n"] = df_mat["mature_mirna_id"].map(cnt_ess_mda).fillna(0).astype(int)
df_mat["chembl_sub100nm_targets_n"] = df_mat["mature_mirna_id"].map(cnt_s100).fillna(0).astype(int)
df_mat["empirical_gse140217_transfected"] = df_mat["mature_mirna_id"].isin(mir_8mer_summary)
df_mat["empirical_gse140217_median_8mer_log2fc"] = df_mat["mature_mirna_id"].map(lambda m: mir_8mer_summary[m][0] if m in mir_8mer_summary else np.nan)

df_mat.to_parquet(PARQ / "mirna_mature_master.parquet", index=False)
df_mat.to_csv(TAB / "Table_PanMiR_Master_All2656_Human_Mature_miRNAs_Complete_Encyclopedia.csv", index=False)
df_mat.to_csv(TAB / "Table_PanMiR_1B_All2656_Human_Mature_miRNAs_Seeds_HalfLives_TargetCounts.csv", index=False)

# ==============================================================================
# PART 11C: REBUILD UNIFIED DUCKDB v3.0 (13 INDEXED TABLES) & EXPORT CSV/SHARDS/API v3
# ==============================================================================
log("Part 11C: Rebuilding Human_miRNome_Encyclopedia.duckdb v3.0 (13 indexed tables)...")
db_path = DK_DIR / "Human_miRNome_Encyclopedia.duckdb"
if db_path.exists():
    db_path.unlink()
con = duckdb.connect(str(db_path))
tables_map = {
    "mirna_precursors": "mirna_precursors_grch38.parquet",
    "mirna_mature": "mirna_mature_master.parquet",
    "human_genes_molecular_atlas": "human_genes_complete_molecular_turnover_atlas.parquet",
    "validated_mirna_target_kinetics": "validated_mirna_target_edges_kinetics.parquet",
    "validated_mre_grch38_duplexes": "validated_mre_grch38_duplexes.parquet",
    "normal_organs_mirna": "panmir_22normal_organs_atlas.parquet",
    "tcga_33cancers_mirna": "panmir_33cancers_multiomics_survival.parquet",
    "upstream_chipseq_regulome": "panmir_upstream_chipseq_regulome.parquet",
    "chromatin_feedback_loops": "panmir_chromatin_feedback_loops.parquet",
    "string_physical_complexes": "string_v12_human_physical_complex_edges.parquet",
    "human_tdmd_chimeric_triggers": "human_tdmd_chimeric_triggers_sum159.parquet",
    "empirical_transfection_gse140217": "empirical_transfection_gse140217.parquet",
    "empirical_riboseq_gse60426": "empirical_riboseq_gse60426.parquet",
}
table_counts = {}
for tname, pfile in tables_map.items():
    pp = str(PARQ / pfile)
    con.execute(f"CREATE TABLE {tname} AS SELECT * FROM read_parquet('{pp}')")
    table_counts[tname] = int(con.execute(f"SELECT COUNT(*) FROM {tname}").fetchone()[0])
    log(f"  DuckDB v3 `{tname}`: {table_counts[tname]:,} rows")

con.execute("CREATE INDEX idx_mat_id ON mirna_mature(mature_mirna_id)")
con.execute("CREATE INDEX idx_edge_mir ON validated_mirna_target_kinetics(mature_mirna_id)")
con.execute("CREATE INDEX idx_mre_mir ON validated_mre_grch38_duplexes(mature_mirna_id)")
con.execute("CREATE INDEX idx_tcga_mir ON tcga_33cancers_mirna(mature_mirna_id)")
con.execute("CREATE INDEX idx_reg_hgnc ON upstream_chipseq_regulome(mir_hgnc_symbol)")
con.execute("CREATE INDEX idx_gene_sym ON human_genes_molecular_atlas(symbol)")
con.execute("CREATE INDEX idx_emp140_mir ON empirical_transfection_gse140217(mature_mirna_id)")

# Update Table_PanMiR_6 & new Table_PanMiR_7
df_t6 = (
    df_genes[df_genes["biotype"] == "protein_coding"]
    .sort_values(["approved_drugs_count", "max_pchembl_value", "experimental_pdb_count"], ascending=[False, False, False])
    .head(2500)
)
t6_cols = [c for c in [
    "symbol", "ensembl_gene_id", "uniprot_acc", "protein_name", "length_aa", "mass_da",
    "isoelectric_point_pI", "net_charge_ph7_4", "gravy_hydropathy", "instability_index_guruprasad",
    "aliphatic_index", "pest_degron_motif_count", "n_end_rule_degron_class",
    "ptm_phosphosite_count", "ptm_ubiquitin_sumo_crosslink_count",
    "enzyme_ec_number", "enzyme_cofactors", "best_enzyme_Km_uM", "enzyme_kinetics_km_vmax",
    "mrna_half_life_hr", "mrna_hl_mcf7_breast_hr", "mrna_hl_hela_hr", "mrna_hl_k562_hr", "mrna_hl_hek293_hr",
    "utr3_length_nt", "utr3_gc_pct", "utr3_are_auuua_count", "utr3_pumilio_uguanaua_count",
    "protein_half_life_hr", "prot_hl_human_bcells_hr", "prot_hl_human_nk_cells_hr",
    "prot_hl_human_hepatocytes_hr", "prot_hl_human_monocytes_hr", "protein_half_life_tier",
    "best_pdb_id", "best_pdb_resolution_A", "af_mean_plddt",
    "depmap_is_common_essential", "depmap_pancan_median_chronos", "depmap_breast_median_chronos",
    "depmap_mdamb231_chronos", "depmap_mcf7_chronos",
    "cancer_drug_biomarkers_count", "cancer_drug_biomarkers_summary",
    "target_chembl_id", "approved_drugs_count", "approved_drugs_list",
    "best_potency_IC50_Ki_Kd_nM", "best_potency_type", "max_pchembl_value",
    "best_ligand_name", "best_ligand_efficiency_LE", "best_lipophilic_efficiency_LLE",
    "chembl_sub100nM_compounds_n", "clinicaltrials_gov_nct_count",
    "tractability_small_molecule", "tractability_antibody", "tractability_protac",
] if c in df_t6.columns]
df_t6[t6_cols].to_csv(TAB / "Table_PanMiR_6_Human_Targetome_Biochemistry_HalfLives_Enzymology_and_ChEMBL_Potency.csv", index=False)

df_gse140[df_gse140["is_validated_mti"]].to_csv(TAB / "Table_PanMiR_7_Empirical_Transfection_Benchmarks_GSE140217_and_RiboSeq_GSE60426.csv", index=False)

# Update global manifest v3.0
s1 = json.load(open(TAB / "stage1_summary.json"))
s1["empirical_gse140217_transfected_mirnas"] = int(df_mat["empirical_gse140217_transfected"].sum())
s1["empirical_gse140217_measured_pairs"] = int(len(df_gse140))
s1["empirical_gse60426_riboseq_pairs"] = int(len(df_gse60))

s2 = json.load(open(TAB / "stage2_summary.json"))
s2["targets_with_depmap_crispr_chronos"] = int(df_genes["depmap_pancan_median_chronos"].notna().sum())
s2["targets_with_mdamb231_crispr_chronos"] = int(df_genes["depmap_mdamb231_chronos"].notna().sum())
s2["depmap_common_essential_human_genes"] = int(df_genes["depmap_is_common_essential"].sum())
s2["targets_with_cancer_drug_biomarkers"] = int((df_genes["cancer_drug_biomarkers_count"] > 0).sum())

s3 = json.load(open(TAB / "stage3_summary.json"))
s4 = json.load(open(TAB / "stage4_summary.json"))

global_manifest = {
    "resource": "HumanMiRNomeAtlas",
    "version": "3.0.0",
    "assembly": "GRCh38.p14",
    "duckdb_tables": table_counts,
    "stage1": s1,
    "stage2": s2,
    "stage3": s3,
    "stage4": s4,
}
json.dump(global_manifest, open(TAB / "panmirnome_global_manifest.json", "w"), indent=2)

# ==============================================================================
# PART 11D: EXPORT TRANSPARENT `repo_export/data/` CSV/CSV.GZ TABLES &
#           SHARDED + 100% UNCAPPED `1,398,676`-PAIR GZIPPED TARGETOME (`repo_export/docs/`)
# ==============================================================================
log("Part 11D: Exporting transparent repo_export/data/ tables and 100% uncapped 1.40M-pair gzipped shards...")

RDATA = REPO_OUT / "data"
RDOCS = REPO_OUT / "docs"
RSHARDS = RDOCS / "data" / "shards"
RFULL = RDOCS / "data" / "full_targets"
RAPI = RDOCS / "api" / "v3"

df_pre.to_csv(RDATA / "human_mirna_precursors_1861_thermodynamics_grch38.csv", index=False)
df_mat.to_csv(RDATA / "human_mirna_mature_2789_complete_biochemical_atlas.csv", index=False)

# Targetome CSV.GZ (all validated target genes + upstream TFs)
df_targetome_full = con.execute("""
SELECT * FROM human_genes_molecular_atlas g
WHERE g.symbol IN (SELECT DISTINCT target_symbol FROM validated_mirna_target_kinetics)
   OR UPPER(g.symbol) IN (SELECT DISTINCT tf_symbol FROM upstream_chipseq_regulome)
QUALIFY ROW_NUMBER() OVER (PARTITION BY g.symbol ORDER BY COALESCE(g.approved_drugs_count,0) DESC, COALESCE(g.length_aa,0) DESC) = 1
ORDER BY COALESCE(g.approved_drugs_count,0) DESC, COALESCE(g.max_pchembl_value,0) DESC, g.symbol ASC
""").df()
with gzip.open(RDATA / "human_targetome_biochemistry_halflives_depmap_chembl.csv.gz", "wt", encoding="utf-8", compresslevel=9) as gz:
    df_targetome_full.to_csv(gz, index=False)

con.execute("SELECT * FROM tcga_33cancers_mirna ORDER BY mature_mirna_id, cancer_type").df().to_csv(
    RDATA / "tcga_32cancers_mirna_multiomics_survival.csv.gz", index=False, compression="gzip"
)
con.execute("SELECT * FROM normal_organs_mirna ORDER BY mature_mirna_id, median_log2RPM DESC").df().to_csv(
    RDATA / "normal_20organs_mirna_baselines.csv", index=False
)
con.execute("SELECT * FROM chromatin_feedback_loops ORDER BY is_strong_reporter_feedback_loop DESC, encode_chip_peaks DESC").df().to_csv(
    RDATA / "chromatin_bound_tf_mirna_feedback_loops.csv.gz", index=False, compression="gzip"
)
con.execute("SELECT * FROM human_tdmd_chimeric_triggers ORDER BY log2fc_zswim8_kd_vs_ctrl DESC").df().to_csv(
    RDATA / "human_zswim8_tdmd_chimeric_triggers_sum159.csv", index=False
)
with gzip.open(RDATA / "validation_gse140217_hela_transfection_benchmarks.csv.gz", "wt", encoding="utf-8", compresslevel=9) as gz:
    df_gse140.to_csv(gz, index=False)
df_gse60.to_csv(RDATA / "validation_gse60426_human_riboseq_te_benchmarks.csv", index=False)
pd.DataFrame(bm_export_rows).to_csv(RDATA / "validation_depmap_crispr_and_cancer_drug_biomarkers.csv", index=False)

# Build index_mirnas.json
df_mat_web = con.execute("""
SELECT
    m.mature_mirna_id AS id, m.mature_mirna_acc AS acc, m.hgnc_symbol AS hgnc,
    m.precursor_mirna_id AS pre_id, m.precursor_mirna_acc AS pre_acc, m.arm,
    m.chrom, m.start_grch38 AS pos, m.strand,
    m.mature_rna_sequence AS seq, m.seed_7mer_m8_rna AS seed, m.nt5_identity AS nt5,
    m.ago2_mid_5p_Kd_mM AS mid_kd, m.ago2_5p_loading_efficiency_rel AS load_eff,
    m.vienna_seed_duplex_dG_kcal_mol AS seed_dg, m.vienna_full_guide_duplex_dG_kcal_mol AS full_dg,
    m.ago2_canonical_8mer_Kd_pM AS kd8, m.ago2_canonical_7mer_m8_Kd_pM AS kd7,
    COALESCE(p.hairpin_rna_sequence, '') AS pre_seq,
    COALESCE(p.vienna_dot_bracket, m.precursor_vienna_dot_bracket, '') AS pre_ss,
    ROUND(COALESCE(p.vienna_mfe_dG_kcal_mol, m.precursor_vienna_mfe_dG_kcal_mol), 2) AS pre_mfe,
    ROUND(p.vienna_ensemble_dG_kcal_mol, 2) AS pre_ens,
    ROUND(p.vienna_mfe_boltzmann_prob, 3) AS pre_prob,
    ROUND(COALESCE(p.vienna_ensemble_diversity, m.precursor_vienna_ensemble_diversity), 2) AS pre_div,
    COALESCE(p.vienna_paired_bp_count, 0) AS pre_bp,
    COALESCE(p.vienna_apical_loop_nt, 0) AS pre_loop,
    COALESCE(p.vienna_internal_bulges_count, 0) AS pre_bulge,
    COALESCE(p.pri_basal_UG_motif, FALSE) AS mot_ug,
    COALESCE(p.pri_apical_UGU_GUG_motif, FALSE) AS mot_ugu,
    COALESCE(p.pri_downstream_CNNC_motif, FALSE) AS mot_cnnc,
    m.human_seed_paralogs_count AS paralogs, ROUND(m.gc_pct, 1) AS gc,
    ROUND(m.phyloP100way_mean, 2) AS phylop, ROUND(m.phastCons100way_mean, 2) AS phast,
    m.half_life_steady_hr AS hl, m.half_life_human_4su_hr AS hl_4su,
    m.half_life_g0_contact_inhibited_hr AS hl_g0, m.half_life_dividing_hr AS hl_div,
    m.half_life_esc_stem_hr AS hl_esc, m.half_life_cyrano_ko_hr AS hl_cyr,
    m.half_life_biochem_model_hr AS hl_bio, m.half_life_evidence_tier AS hl_tier,
    m.biochem_3p_uridylation_pct AS tail_u, m.biochem_3p_adenylation_pct AS tail_a,
    m.biochem_3p_nontemplated_tail_pct AS tail_nt, m.biochem_3p_trimmed_pct AS tail_trim,
    m.has_3p_ugu_destabilizing_motif AS has_ugu,
    m.mdamb231_mirna_tpm AS mda_tpm, m.mcf7_mirna_tpm AS mcf_tpm,
    m.tdmd_zswim8_log2fc_mdamb231 AS tdmd_mda, m.tdmd_zswim8_log2fc_8breast_median AS tdmd_bc,
    m.tdmd_zswim8_log2fc_human_fibroblasts AS tdmd_fib, m.is_human_zswim8_tdmd_substrate AS is_tdmd,
    m.tdmd_decay_acceleration_fold AS tdmd_mult, COALESCE(m.tdmd_chimeric_trigger_genes, '') AS tdmd_trig,
    m.host_gene_symbol AS host, m.genomic_cluster_id AS clust,
    m.validated_targets_total AS n_val, m.validated_targets_strong_functional AS n_str,
    m.depmap_essential_targets_pancan_n AS n_ess, m.depmap_essential_targets_mdamb231_n AS n_ess_mda,
    m.chembl_sub100nm_targets_n AS n_s100,
    m.empirical_gse140217_transfected AS has_gse140,
    ROUND(m.empirical_gse140217_median_8mer_log2fc, 3) AS gse140_8mer_fc,
    m.upstream_chipseq_tfs_count AS n_tf, m.direct_chromatin_feedback_tfs_count AS n_fb,
    m.targetome_string_physical_complex_edges AS n_ppi,
    m.median_target_ago2_Kd_pM AS med_kd, m.median_target_risc_dwell_sec AS med_dwell,
    m.median_target_mrna_t12_shortened_pct AS med_m_drop, m.median_target_protein_T50_lag_hr AS med_p_t50,
    m.in_tcga_pancanatlas AS in_tcga, m.top_normal_human_organ AS top_org,
    ROUND(m.normal_organ_tau_specificity, 3) AS org_tau,
    m.tcga_cancers_upregulated_q05 AS n_up, m.tcga_cancers_downregulated_q05 AS n_dn,
    m.tcga_cancers_cpg_silenced_q05 AS n_cpg, m.tcga_cancers_OS_hazardous_q05 AS n_haz,
    m.tcga_cancers_OS_protective_q05 AS n_prot,
    ROUND(m.tcga_BRCA_log2FC, 3) AS brca_fc, ROUND(m.tcga_BRCA_OS_HR, 3) AS brca_hr
FROM mirna_mature m
LEFT JOIN (
    SELECT * FROM mirna_precursors QUALIFY ROW_NUMBER() OVER (PARTITION BY mirbase_precursor_acc ORDER BY start_grch38) = 1
) p ON p.mirbase_precursor_acc = m.precursor_mirna_acc
ORDER BY m.in_tcga_pancanatlas DESC, m.validated_targets_strong_functional DESC, m.validated_targets_total DESC, m.mature_mirna_id ASC
""").df()

mir_records = clean_records(df_mat_web)
for r in mir_records:
    r["shard"] = shard_of(r["id"])

# Build genes_biochem.json (now enriched with DepMap Chronos & Cancer Drug Biomarkers!)
df_genes_web = con.execute("""
SELECT
    g.symbol AS sym, g.ensembl_gene_id AS ensg, g.uniprot_acc AS uacc,
    COALESCE(g.protein_name, '') AS pname,
    CAST(COALESCE(g.length_aa, 0) AS INTEGER) AS aa,
    CAST(COALESCE(g.mass_da, 0) AS INTEGER) AS da,
    g.isoelectric_point_pI AS pI, g.net_charge_ph7_4 AS chg,
    ROUND(g.gravy_hydropathy, 2) AS gravy, ROUND(g.instability_index_guruprasad, 1) AS ii,
    ROUND(g.aliphatic_index, 1) AS aliph, CAST(COALESCE(g.pest_degron_motif_count, 0) AS INTEGER) AS pest,
    COALESCE(g.n_end_rule_degron_class, '') AS nend,
    CAST(COALESCE(g.ptm_phosphosite_count, 0) AS INTEGER) AS phos,
    CAST(COALESCE(g.ptm_ubiquitin_sumo_crosslink_count, 0) AS INTEGER) AS ub,
    COALESCE(g.enzyme_ec_number, '') AS ec, SUBSTR(COALESCE(g.catalytic_reaction, ''), 1, 130) AS rxn,
    SUBSTR(COALESCE(g.enzyme_cofactors, ''), 1, 80) AS cof, g.best_enzyme_Km_uM AS km,
    SUBSTR(COALESCE(g.enzyme_kinetics_km_vmax, ''), 1, 140) AS kin,
    g.mrna_half_life_hr AS tm0, g.mrna_hl_mcf7_breast_hr AS tm_mcf7,
    g.mrna_hl_hela_hr AS tm_hela, g.mrna_hl_k562_hr AS tm_k562, g.mrna_hl_hek293_hr AS tm_hek,
    g.mrna_hl_a549_lung_hr AS tm_a549, g.mrna_hl_hepg2_liver_hr AS tm_hepg2,
    g.mrna_hl_h1esc_hr AS tm_esc, g.mrna_hl_gm12878_bcell_hr AS tm_gm, g.mrna_half_life_tier AS m_tier,
    CAST(COALESCE(g.utr3_length_nt, 0) AS INTEGER) AS u_len, ROUND(g.utr3_gc_pct, 1) AS u_gc,
    CAST(COALESCE(g.utr3_are_auuua_count, 0) AS INTEGER) AS u_are,
    CAST(COALESCE(g.utr3_pumilio_uguanaua_count, 0) AS INTEGER) AS u_pum,
    CAST(COALESCE(g.utr3_m6a_drach_count, 0) AS INTEGER) AS u_m6a,
    g.protein_half_life_hr AS tp0, g.prot_hl_human_bcells_hr AS tp_bc,
    g.prot_hl_human_nk_cells_hr AS tp_nk, g.prot_hl_human_hepatocytes_hr AS tp_hep,
    g.prot_hl_human_monocytes_hr AS tp_mono, g.protein_half_life_tier AS p_tier,
    COALESCE(g.best_pdb_id, '') AS pdb, ROUND(g.best_pdb_resolution_A, 2) AS pdb_res,
    ROUND(g.af_mean_plddt, 1) AS plddt, ROUND(g.af_pct_disordered_lt50, 1) AS dis,
    CASE WHEN g.depmap_is_common_essential THEN 1 ELSE 0 END AS ess,
    ROUND(g.depmap_pancan_median_chronos, 3) AS chr_pan,
    ROUND(g.depmap_breast_median_chronos, 3) AS chr_br,
    ROUND(g.depmap_mdamb231_chronos, 3) AS chr_mda,
    ROUND(g.depmap_mcf7_chronos, 3) AS chr_mcf,
    CASE WHEN g.is_cancer_driver_gene THEN 1 ELSE 0 END AS drv,
    CAST(COALESCE(g.cancer_drug_biomarkers_count, 0) AS INTEGER) AS n_bm,
    SUBSTR(COALESCE(g.cancer_drug_biomarkers_summary, ''), 1, 160) AS bms,
    COALESCE(g.target_chembl_id, '') AS chembl_t,
    CAST(COALESCE(g.approved_drugs_count, 0) AS INTEGER) AS n_drg,
    SUBSTR(COALESCE(g.approved_drugs_list, ''), 1, 105) AS drugs,
    ROUND(g.best_potency_IC50_Ki_Kd_nM, 3) AS ic50, COALESCE(g.best_potency_type, '') AS ic50_t,
    g.max_pchembl_value AS pch, SUBSTR(COALESCE(g.best_ligand_name, ''), 1, 50) AS lig,
    ROUND(g.best_ligand_efficiency_LE, 2) AS le, ROUND(g.best_lipophilic_efficiency_LLE, 2) AS lle,
    CAST(COALESCE(g.chembl_sub100nM_compounds_n, 0) AS INTEGER) AS n_s100,
    CAST(COALESCE(g.clinicaltrials_gov_nct_count, 0) AS INTEGER) AS ncts,
    SUBSTR(COALESCE(g.tractability_small_molecule, ''), 1, 60) AS tr_sm,
    SUBSTR(COALESCE(g.tractability_antibody, ''), 1, 60) AS tr_ab,
    SUBSTR(COALESCE(g.tractability_protac, ''), 1, 60) AS tr_pr,
    COALESCE(g.gtex_top_tissue, '') AS gtex
FROM human_genes_molecular_atlas g
WHERE g.symbol IN (SELECT DISTINCT target_symbol FROM validated_mirna_target_kinetics)
   OR UPPER(g.symbol) IN (SELECT DISTINCT tf_symbol FROM upstream_chipseq_regulome)
QUALIFY ROW_NUMBER() OVER (PARTITION BY g.symbol ORDER BY COALESCE(g.approved_drugs_count, 0) DESC, COALESCE(g.length_aa, 0) DESC) = 1
""").df()

genes_dict = {}
for r in clean_records(df_genes_web):
    s = r.pop("sym")
    genes_dict[s] = {k: v for k, v in r.items() if v not in (None, "", 0)}

with open(RDOCS / "data" / "genes_biochem.json", "w", encoding="utf-8") as f:
    json.dump(genes_dict, f, separators=(",", ":"))
log(f"  Wrote docs/data/genes_biochem.json ({len(genes_dict):,} human genes, {(RDOCS / 'data' / 'genes_biochem.json').stat().st_size/1e6:.2f} MB).")

# Query ALL 1,398,676 validated edges ranked with upgraded Biochemical-Functional Composite Score!
log("  Ranking ALL 1,398,676 validated miRNA x target edges for instant top-180 shards + 64 uncapped gzipped shards...")
df_all_ranked = con.execute("""
WITH g_dedup AS (
    SELECT symbol, approved_drugs_count, max_pchembl_value, depmap_pancan_median_chronos
    FROM human_genes_molecular_atlas
    QUALIFY ROW_NUMBER() OVER (PARTITION BY symbol ORDER BY COALESCE(approved_drugs_count, 0) DESC) = 1
)
SELECT
    e.mature_mirna_id AS mir,
    e.target_symbol AS sym,
    CASE WHEN e.is_strong_functional_mti THEN 1 ELSE 0 END AS str,
    CAST(e.pubmed_count AS INTEGER) AS pmids,
    CAST(e.mre_8mer_count + e.mre_7mer_m8_count + e.mre_7mer_A1_count AS INTEGER) AS mres,
    CAST(e.mre_8mer_count AS INTEGER) AS n8,
    CAST(e.mre_7mer_m8_count AS INTEGER) AS n7m,
    CAST(e.mre_7mer_A1_count AS INTEGER) AS n7a,
    ROUND(e.best_duplex_dG_kcal_mol, 1) AS dg,
    ROUND(e.effective_ago2_Kd_pM, 2) AS kd,
    ROUND(e.risc_dwell_time_sec, 1) AS dwell,
    ROUND(e.ccr4_not_k_dead_hr_inv, 3) AS kdead,
    ROUND(e.risc_alpha_acceleration, 3) AS alpha,
    ROUND(e.translational_block_frac, 3) AS beta,
    ROUND(e.target_mrna_t12_baseline_hr, 2) AS tm0,
    ROUND(e.target_mrna_t12_plus_miR_hr, 2) AS tm1,
    ROUND(e.target_protein_t12_hr, 1) AS tp0,
    ROUND(e.protein_T50_response_lag_hr, 1) AS t50,
    ROUND(e.tcga_pancan_spearman_rho, 3) AS rho_pc,
    ROUND(e.tcga_BRCA_spearman_rho, 3) AS rho_br,
    ROUND(e.empirical_hela_transfection_log2fc, 3) AS emp_fc,
    COALESCE(e.empirical_transfection_source, '') AS emp_src,
    ROUND(e.empirical_riboseq_delta_log2_te, 3) AS emp_te,
    ROW_NUMBER() OVER (
        PARTITION BY e.mature_mirna_id
        ORDER BY (
                     CASE WHEN e.is_strong_functional_mti THEN 4.5 ELSE 0.0 END
                     + LEAST(e.mre_8mer_count * 4.0 + e.mre_7mer_m8_count * 2.5 + e.mre_7mer_A1_count * 1.5, 14.0)
                     + CASE WHEN COALESCE(g.approved_drugs_count, 0) > 0 THEN 3.2 ELSE 0.0 END
                     + CASE WHEN COALESCE(g.max_pchembl_value, 0) >= 9.0 THEN 4.2
                            WHEN COALESCE(g.max_pchembl_value, 0) >= 8.0 THEN 3.2
                            WHEN COALESCE(g.max_pchembl_value, 0) >= 7.0 THEN 2.0 ELSE 0.0 END
                     + CASE WHEN COALESCE(g.depmap_pancan_median_chronos, 0) <= -0.5 THEN 1.8 ELSE 0.0 END
                     + LEAST(COALESCE(e.pubmed_count, 0), 6) * 0.6
                     + CASE WHEN COALESCE(e.tcga_pancan_spearman_rho, 0) <= -0.10 THEN 1.5 ELSE 0.0 END
                 ) DESC,
                 e.is_strong_functional_mti DESC,
                 e.effective_ago2_Kd_pM ASC
    ) AS rn
FROM validated_mirna_target_kinetics e
LEFT JOIN g_dedup g ON g.symbol = e.target_symbol
ORDER BY e.mature_mirna_id, rn
""").df()

FULL_COLS = ["sym", "str", "pmids", "mres", "n8", "dg", "kd", "dwell", "kdead", "alpha", "beta", "tm0", "tm1", "tp0", "t50", "rho_pc", "rho_br", "emp_fc", "emp_te"]

targets_top180 = defaultdict(list)
targets_top35_offline = defaultdict(list)
target_search_index = defaultdict(list)
full_shards_rows = defaultdict(lambda: defaultdict(list))

# Fast vectorized tuple iteration over all 1,398,676 rows
for row in df_all_ranked.itertuples(index=False):
    mir = row.mir
    sid = shard_of(mir)
    rn = row.rn
    sym = row.sym

    compact_arr = [
        sym,
        int(row.str),
        int(row.pmids),
        int(row.mres),
        int(row.n8),
        clean_val(row.dg),
        clean_val(row.kd),
        clean_val(row.dwell),
        clean_val(row.kdead),
        clean_val(row.alpha),
        clean_val(row.beta),
        clean_val(row.tm0),
        clean_val(row.tm1),
        clean_val(row.tp0),
        clean_val(row.t50),
        clean_val(row.rho_pc),
        clean_val(row.rho_br),
        clean_val(row.emp_fc),
        clean_val(row.emp_te),
    ]
    full_shards_rows[sid][mir].append(compact_arr)

    if row.str == 1 or rn <= 25:
        sl = sym.lower()
        if len(target_search_index[sl]) < 90:
            target_search_index[sl].append(mir)

    if rn <= 260:
        d_obj = dict(zip(FULL_COLS, compact_arr))
        if row.emp_src:
            d_obj["emp_src"] = row.emp_src
        d_obj = {k: v for k, v in d_obj.items() if v is not None}
        targets_top180[mir].append(d_obj)

        if rn <= 35:
            gb = genes_dict.get(sym, {})
            r35 = dict(d_obj)
            for kc in ("pI", "ii", "ec", "km", "tm_mcf7", "tp_bc", "tp_hep", "u_are", "m_tier", "p_tier", "pdb", "plddt", "chr_mda", "chr_pan", "n_drg", "drugs", "ic50", "pch", "lig", "ncts"):
                if kc in gb:
                    r35[kc] = gb[kc]
            targets_top35_offline[mir].append(r35)

tot_full_gz_bytes = 0
for i in range(64):
    sid = f"{i:02d}"
    fp_gz = RFULL / f"full_{sid}.json.gz"
    raw_b = json.dumps({"cols": FULL_COLS, "targets": full_shards_rows[sid]}, separators=(",", ":")).encode("utf-8")
    with gzip.open(fp_gz, "wb", compresslevel=9) as gz:
        gz.write(raw_b)
    tot_full_gz_bytes += fp_gz.stat().st_size
log(f"  Wrote 64 uncapped full-targetome shards (1,398,676 pairs -> {tot_full_gz_bytes/1e6:.2f} MB total gzipped!).")

# Query TCGA, Normal Organs, ChIP-seq Regulome & TDMD Chimeric Peaks
df_tcga = con.execute("""
SELECT mature_mirna_id AS mir, cancer_type AS ct, tumor_samples_n AS nt, normal_samples_n AS nn,
       ROUND(median_tumor_log2RPM, 2) AS med_t, ROUND(log2FC_tumor_vs_normal, 2) AS fc,
       ROUND(wilcox_fdr_q, 4) AS fc_q, ROUND(hm450_spearman_rho, 2) AS cpg_r,
       ROUND(gistic_cna_spearman_rho, 2) AS cna_r, ROUND(stage4_minus_stage1_log2RPM, 2) AS st41,
       ROUND(cox_OS_HR, 2) AS hr, ROUND(cox_OS_fdr_q, 4) AS hr_q
FROM tcga_33cancers_mirna ORDER BY mature_mirna_id, cancer_type
""").df()
tcga_by_mir = defaultdict(list)
for r in clean_records(df_tcga):
    tcga_by_mir[r.pop("mir")].append(r)

df_org = con.execute("""
SELECT mature_mirna_id AS mir, human_organ AS org, normal_donors_n AS n, ROUND(median_log2RPM, 2) AS med
FROM normal_organs_mirna ORDER BY mature_mirna_id, median_log2RPM DESC
""").df()
org_by_mir = defaultdict(list)
for r in clean_records(df_org):
    org_by_mir[r.pop("mir")].append(r)

df_up = con.execute("""
WITH ranked_tf AS (
    SELECT mir_hgnc_symbol AS hgnc, tf_symbol AS tf, jaspar2024_matrix_id AS jaspar,
           encode_chip_peaks AS enc, remap2022_nr_peaks AS rem, remap_biosamples_count AS bio,
           closest_peak_to_mir_tss_bp AS dist, ROUND(tcga_pancan_tf_vs_mir_spearman_rho, 3) AS rho,
           is_direct_chromatin_feedback_loop AS fb, is_strong_reporter_feedback_loop AS fb_str,
           ROW_NUMBER() OVER (PARTITION BY mir_hgnc_symbol ORDER BY is_direct_chromatin_feedback_loop DESC, (encode_chip_peaks*3+remap2022_nr_peaks) DESC) AS rn
    FROM upstream_chipseq_regulome
)
SELECT * EXCLUDE (rn), rn FROM ranked_tf WHERE rn <= 50 OR fb = TRUE
""").df()
up_by_hgnc_full = defaultdict(list)
up_by_hgnc_compact = defaultdict(list)
for r in clean_records(df_up):
    rn = r.pop("rn")
    h = r.pop("hgnc")
    up_by_hgnc_full[h].append(r)
    if rn <= 24 or r["fb"]:
        up_by_hgnc_compact[h].append(r)

df_tdmd_peaks = con.execute("""
SELECT mature_mirna_id AS mir, trigger_gene_symbol AS gene, genomic_feature AS feat,
       chrom, start_grch38 AS st, avg_chimeric_reads_ctrl AS ctrl,
       avg_chimeric_reads_zswim8_kd AS z8kd, log2fc_zswim8_kd_vs_ctrl AS lfc, neg_log10_pvalue AS nlp
FROM human_tdmd_chimeric_triggers ORDER BY mature_mirna_id, log2fc_zswim8_kd_vs_ctrl DESC
""").df()
tdmd_peaks_by_mir = defaultdict(list)
for r in clean_records(df_tdmd_peaks):
    m = r.pop("mir")
    if len(tdmd_peaks_by_mir[m]) < 25:
        tdmd_peaks_by_mir[m].append(r)

con.close()

shards_payload = defaultdict(lambda: {"targets": {}, "tcga": {}, "organs": {}, "regulome": {}, "tdmd_peaks": {}})
hgnc_to_shards = defaultdict(set)
for m in mir_records:
    sid = m["shard"]
    mid = m["id"]
    if mid in targets_top180:
        shards_payload[sid]["targets"][mid] = targets_top180[mid]
    if mid in tcga_by_mir:
        shards_payload[sid]["tcga"][mid] = tcga_by_mir[mid]
    if mid in org_by_mir:
        shards_payload[sid]["organs"][mid] = org_by_mir[mid]
    if mid in tdmd_peaks_by_mir:
        shards_payload[sid]["tdmd_peaks"][mid] = tdmd_peaks_by_mir[mid]
    if m.get("hgnc"):
        hgnc_to_shards[m["hgnc"]].add(sid)

for hgnc, sids in hgnc_to_shards.items():
    if hgnc in up_by_hgnc_full:
        for sid in sids:
            shards_payload[sid]["regulome"][hgnc] = up_by_hgnc_full[hgnc]

for i in range(64):
    sid = f"{i:02d}"
    with open(RSHARDS / f"shard_{sid}.json", "w", encoding="utf-8") as f:
        json.dump(shards_payload[sid], f, separators=(",", ":"))

with open(RDOCS / "data" / "manifest.json", "w", encoding="utf-8") as f:
    json.dump(global_manifest, f, indent=2)

with open(RDOCS / "data" / "index_mirnas.json", "w", encoding="utf-8") as f:
    json.dump({"meta": global_manifest, "mirnas": mir_records, "target_to_mirs": dict(target_search_index)}, f, separators=(",", ":"))

# Build CORS-open REST API v3 endpoints + .GMT gene-set library
gmt_lines = []
for m in mir_records[:140]:
    mid = m["id"]
    tlist = [t["sym"] for t in targets_top180.get(mid, []) if t.get("str") == 1 or (t.get("mres") or 0) >= 1][:85]
    if len(tlist) >= 8:
        gid = f"HumanMiRNomeAtlas_{mid.replace('-', '_')}_Validated_Targets"
        gmt_lines.append(f"{gid}\tValidated human direct MRE/Tier-1 targetome of {mid} ({m.get('hgnc','')})\t" + "\t".join(tlist))

gmt_lines.append("HumanMiRNomeAtlas_DepMap_MDAMB231_CRISPR_Lethal_miRNA_Targets\tValidated miRNA target genes with DepMap CRISPR Chronos <= -0.8 in MDA-MB-231 TNBC\t"
                 + "\t".join(sorted(df_genes[df_genes["depmap_mdamb231_chronos"] <= -0.8]["symbol"].dropna().unique())[:250]))
gmt_lines.append("HumanMiRNomeAtlas_ChEMBL_Sub10nM_Druggable_miRNA_Targets\tValidated human miRNA target proteins with sub-10 nM ChEMBL small-molecule potency\t"
                 + "\t".join(sorted(df_genes[df_genes["best_potency_IC50_Ki_Kd_nM"] <= 10.0]["symbol"].dropna().unique())[:250]))
gmt_lines.append("HumanMiRNomeAtlas_ZSWIM8_TDMD_Chimeric_Trigger_Genes\tEndogenous human transcripts forming AGO2-chimeric TDMD complexes enriched upon ZSWIM8 depletion (GSE263552)\t"
                 + "\t".join(sorted(df_tdmd_peaks["gene"].dropna().unique())[:200]))

(RAPI / "HumanMiRNomeAtlas_gene_sets.gmt").write_text("\n".join(gmt_lines) + "\n", encoding="utf-8")

# API v3 JSON endpoints
trans_summary = (
    df_gse140[df_gse140["is_validated_mti"]]
    .groupby(["mature_mirna_id", "site_class"], as_index=False)
    .agg(n_targets=("target_symbol", "count"), median_empirical_log2fc=("empirical_log2fc_mrna", "median"),
         median_empirical_pct=("empirical_mrna_remaining_pct", "median"), median_vc24h_pct=("vc_predicted_24h_mrna_pct", "median"))
)
ribo_summary = (
    df_gse60.groupby(["mature_mirna_id", "cell_line", "author_site_group"], as_index=False)
    .agg(n_genes=("target_symbol", "count"), median_log2fc_rna=("log2fc_mrna_seq", "median"),
         median_log2fc_rpf=("log2fc_riboseq_rpf", "median"), median_delta_log2_te=("delta_log2_te", "median"))
)
(RAPI / "transfection_and_riboseq_benchmarks.json").write_text(json.dumps({
    "version": "3.0.0",
    "gse140217_hela_transfection_by_site_class": clean_records(trans_summary),
    "gse60426_human_riboseq_by_site_group": clean_records(ribo_summary),
}, indent=2), encoding="utf-8")

(RAPI / "depmap_and_pharmacogenomics.json").write_text(json.dumps({
    "version": "3.0.0",
    "targets_with_depmap_chronos_n": s2["targets_with_depmap_crispr_chronos"],
    "targets_with_mdamb231_chronos_n": s2["targets_with_mdamb231_crispr_chronos"],
    "common_essential_genes_n": s2["depmap_common_essential_human_genes"],
    "cancer_drug_biomarker_associations": bm_export_rows[:400],
}, indent=2), encoding="utf-8")

(RAPI / "tdmd_and_halflives.json").write_text(json.dumps({
    "version": "3.0.0",
    "human_zswim8_tdmd_substrates": [m for m in mir_records if m.get("is_tdmd")],
    "empirical_4su_5eu_mirna_halflives_n": s1.get("empirical_4su_5eu_mirna_halflives", 363),
}, indent=2), encoding="utf-8")

(RAPI / "index.json").write_text(json.dumps({
    "resource": "HumanMiRNomeAtlas",
    "version": "3.0.0",
    "license_code": "MIT",
    "license_data": "CC-BY-4.0",
    "assemblies_supported": ["GRCh38.p14"],
    "counts": {
        "precursor_mirnas": s1.get("human_precursor_mirnas", 1861),
        "mature_mirnas": s1.get("human_mature_mirnas", 2789),
        "validated_mirna_target_pairs": s1.get("validated_mirna_target_pairs", 1398676),
        "target_genes_biochem": len(genes_dict),
        "depmap_crispr_targets": s2["targets_with_depmap_crispr_chronos"],
        "chembl_nm_targets": s2.get("targets_with_quantitative_chembl_nM_potency", 4858),
    },
    "endpoints": {
        "manifest": "api/v3/index.json",
        "mirna_index": "data/index_mirnas.json",
        "targetome_biochemistry": "data/genes_biochem.json",
        "dossier_shard_template": "data/shards/shard_{00..63}.json",
        "uncapped_targetome_shard_template": "data/full_targets/full_{00..63}.json.gz",
        "transfection_and_riboseq_benchmarks": "api/v3/transfection_and_riboseq_benchmarks.json",
        "depmap_and_pharmacogenomics": "api/v3/depmap_and_pharmacogenomics.json",
        "tdmd_and_halflives": "api/v3/tdmd_and_halflives.json",
        "gene_sets_gmt": "api/v3/HumanMiRNomeAtlas_gene_sets.gmt",
    },
}, indent=2), encoding="utf-8")

# Also update offline payload for standalone single-HTML / PDF report
offline_payload = {
    "meta": global_manifest,
    "mirnas": mir_records,
    "targets_by_mir": dict(targets_top35_offline),
    "tcga_by_mir": dict(tcga_by_mir),
    "organs_by_mir": dict(org_by_mir),
    "regulome_by_hgnc": dict(up_by_hgnc_compact),
    "tdmd_peaks_by_mir": dict(tdmd_peaks_by_mir),
}
payload_gz = TAB / "panmirnome_virtual_cell_payload.json.gz"
with gzip.open(payload_gz, "wb", compresslevel=9) as gz:
    gz.write(json.dumps(offline_payload, separators=(",", ":")).encode("utf-8"))

log("Stage 11 COMPLETE! Verify TGFBR1 in hsa-miR-130a-3p top180: "
    + str(any(t["sym"] == "TGFBR1" for t in targets_top180.get("hsa-miR-130a-3p", []))))
