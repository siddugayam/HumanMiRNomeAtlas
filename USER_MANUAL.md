# HumanMiRNomeAtlas (v3.0.0) — Complete Reference Manual & Dynamic Package Guide

**Live Web Server:** https://siddugayam.github.io/HumanMiRNomeAtlas/  
**CORS REST JSON & GMT API v3:** https://siddugayam.github.io/HumanMiRNomeAtlas/api/v3/index.json  
**Source Repository & Python Package:** https://github.com/siddugayam/HumanMiRNomeAtlas  

---

## 1. Architecture Overview

`HumanMiRNomeAtlas (v3.0.0)` unifies an **installable zero-dependency Python >= 3.9 package (`humanmirnomeatlas`)**, **command-line tools**, **20+ CORS-open JSON/gzipped/GMT web endpoints**, **SHA-256-verified transparent CSV/CSV.GZ tables (`data/`)**, and a **client-side dynamic Web Workbench (`docs/index.html`)** across all **1,861** human precursor *MIR* genes, **2,789** mature `hsa-miR-*` strands, and **1,398,676** experimentally validated human `miRNA × target` interactions (GRCh38.p14).

### Six Integrated Molecular & Kinetic Pillars
1. **RNA Secondary-Structure Thermodynamics & AGO2-RISC Biochemistry:** Exact `ViennaRNA 2.7.2` Turner-2004 precursor folding ($\Delta G_{\text{MFE}}$, $\Delta G_{\text{ens}}$, Boltzmann frequency, ensemble diversity, Drosha/DGCR8/SRSF3 `UG`/`UGU`/`CNNC` motifs), human AGO2 MID-domain 5'-nt $K_d$ (`mM`), seed/full-guide duplex $\Delta G$, AGO2-RBNS dissociation constants ($K_{d,\text{eff}}$ in `pM`), $k_{\text{on}}$, $k_{\text{off}}$, dwell time $\tau_{\text{dwell}}$, and 3'-uridylation/adenylation/trimming stoichiometry (`GSE72655`).
2. **Multi-Cohort Empirical Turnover & Human `ZSWIM8` TDMD:** Mature miRNA half-lives across human 4sU pulse-chase (`GSE72655`) and 5-EU chase (`GSE129431`: `G0/G1`, `Dividing`, `ESC`, `Cyrano-KO`), 12 human *ZSWIM8*-KD/KO TDMD cohorts (`MDA-MB-231`, `MCF-7`, 6 additional breast cancer lines in `GSE236778`, 4 human fibroblast lines in `GSE318673`/`GSE318674`, plus `3,478` `SUM159` AGO2-CLASH chimeric peaks in `GSE263552`), 9-lineage physical-hour human mRNA half-lives (`MCF-7`, `HeLa`, `K562`, `HEK293`, `A549`, `HepG2`, `H1-ESC`, `GM12878`; Agarwal & Kelley 2022), 3'-UTR `ARE`/`PUM`/`m6A` counts, and 4-lineage primary human dynamic-SILAC protein half-lives (Mathieson et al. 2018).
3. **Wet-Lab Transfection RNA-seq & Paired Ribo-seq $\Delta\text{TE}$ Benchmarks (`GSE140217` & `GSE60426`):** Batch-normalized human HeLa miRNA transfection fold-changes across 16 miRNAs (verified natural-log $\ln\text{TPM}$ converted via $1/\ln 2$; McGeary, Lin & Bartel 2019 *Science*) paired with human `HeLa`/`HEK293T`/`U2OS` Ribo-seq $\text{RPF}$, $\text{RNA}$, and $\Delta\log_2\text{TE}$ translational efficiency profiles (Eichhorn, Guo & Bartel 2014 *Mol. Cell*).
4. **3D Structural Proteome (`3Dmol.js` WebGL), DepMap CRISPR Essentiality & Quantitative ChEMBL `nM` Pharmacology:** Client-side WebGL dual viewer pairing human AGO2 ternary complexes (`RCSB PDB: 4W5N` & `6MDZ`) with any target protein's experimental `RCSB PDB` ligand complex or full-length `AlphaFold DB v6` structure colored by per-residue `pLDDT`, alongside DepMap CRISPR `Chronos` gene-effect scores (`MDA-MB-231`, `MCF-7`, breast, pan-cancer), curated cancer drug sensitivity/resistance biomarkers, UniProt `pI`/charge/`GRAVY`/Guruprasad Instability/`PEST`/`EC`/$K_m$, and quantitative ChEMBL `IC50`/`Ki`/`Kd` (`4,858` targets).
5. **Uncapped `1,398,676`-Pair Gzipped Targetome Shards:** Every single validated human `miRNA × target` interaction is accessible both programmatically (`client.get_uncapped_targets()`) and in-browser (`DecompressionStream('gzip')` on `docs/data/full_targets/full_00..63.json.gz`).
6. **Coupled 4th-Order Runge-Kutta (`RK4`) Virtual Cell & Dynamic Experimental Lab Bench:** Interactive `0–96 h` ODE simulator and upload/paste analysis workbench for user RT-qPCR (`ddCt`/`log2FC`), small-RNA-seq `5p:3p` & `ZSWIM8` TDMD profiling, and exact log-gamma hypergeometric `ORA` enrichment (`BH-FDR`).

---

## 2. Installation & Offline Deterministic Rebuild

### 2.1 Install as a Python Package (Zero External Dependencies Required)
```bash
git clone https://github.com/siddugayam/HumanMiRNomeAtlas.git
cd HumanMiRNomeAtlas
pip install -e .
```

### 2.2 Command-Line Interface (`CLI`) Usage
```bash
# 1. Query any mature human miRNA, precursor, seed, or specific (miRNA, target) pair:
humanmirnome-query hsa-miR-130a-3p
humanmirnome-query hsa-miR-130a-3p --target TGFBR1
humanmirnome-query TGFBR1 --json
humanmirnome-query --seed AGUGCAA

# 2. Run dynamic 0-96 h coupled RK4 Virtual Cell ODE simulations & export CSV trajectories:
humanmirnome-simulate --mirna hsa-miR-130a-3p --target TGFBR1 --context breast --mode mimic2p5 --csv-out tgfbr1_rk4.csv
humanmirnome-simulate --mirna hsa-miR-155-5p --target Bach1 --context hela --mode mimic5 --json

# 3. Analyze your own experimental RT-qPCR, small-RNA-seq RPM, or gene-list ORA datasets:
humanmirnome-profiler --qpcr docs/examples/sample_mdamb231_qpcr_ifa.tsv --mirna hsa-miR-130a-3p --context breast
humanmirnome-profiler --smallrna docs/examples/sample_smallrna_rpm.tsv
humanmirnome-profiler --ora docs/examples/sample_target_genes.txt
```

### 2.3 Clean-Room Rebuild & Unit Test Suite
```bash
python3 scripts/build_web_explorer.py
python3 scripts/build_user_manual.py
python3 -m unittest discover -s tests -v
```

### 2.4 Containerized Execution (`Docker`)
```bash
docker build -t humanmirnomeatlas:3.0.0 .
docker run --rm -p 8000:8000 humanmirnomeatlas:3.0.0
```

---

## 3. URL Deep-Linking & CORS REST JSON / GMT Web Services

### 3.1 Deep Hash Routing
Link directly to any miRNA, target molecule, and active workbench tab via URL hash parameters:
- `https://siddugayam.github.io/HumanMiRNomeAtlas/#mir=hsa-miR-130a-3p&target=TGFBR1&tab=vc`
- `https://siddugayam.github.io/HumanMiRNomeAtlas/#mir=hsa-miR-130a-3p&target=TGFBR1&tab=struct3d`
- `https://siddugayam.github.io/HumanMiRNomeAtlas/#mir=hsa-miR-7-5p&tab=rna`
- `https://siddugayam.github.io/HumanMiRNomeAtlas/#mir=hsa-miR-155-5p&tab=targets`
- `https://siddugayam.github.io/HumanMiRNomeAtlas/#tab=bench`

### 3.2 Static CORS-Open REST Endpoints
- `api/v3/index.json` — Service manifest, schema versions, and endpoint directory.
- `api/v3/transfection_and_riboseq_benchmarks.json` — `GSE140217` (16 human miRNAs in HeLa) & `GSE60426` (human Ribo-seq $\Delta\log_2\text{TE}$) empirical benchmarks.
- `api/v3/depmap_and_pharmacogenomics.json` — DepMap CRISPR `Chronos` essentiality & cancer drug-response biomarker catalog.
- `api/v3/tdmd_and_halflives.json` — Multi-cohort mature miRNA half-lives, 3'-tailing stoichiometry, and 42 human *ZSWIM8* TDMD substrates.
- `api/v3/HumanMiRNomeAtlas_gene_sets.gmt` — GSEA/Enrichr-compatible `.GMT` gene-set library.
- `data/index_mirnas.json`, `data/genes_biochem.json`, `data/shards/shard_00..63.json`, `data/full_targets/full_00..63.json.gz`.

---

## 4. Scientific Interpretation & Wet-Lab Hedging Boundaries

- **Kinetic Lag Between `24 h` RT-qPCR and `38–72 h` Protein / Viability Readouts:** Because cytoplasmic mRNA deadenylation (`CCR4-NOT`) operates on transcripts with median $t_{1/2} \approx 3.8\text{ h}$, mRNA knockdown typically plateaus within `12–24 h`. By contrast, long-lived human proteins ($t_{1/2,p} \ge 24–60\text{ h}$) retain pre-existing polypeptide pools at `24 h` and require `38–72 h` for maximal protein depletion or downstream `MTT` cell-fitness phenotypes.
- **Computational Predictions vs Experimental Proof:** Thermodynamic $\Delta G$, AGO2-RBNS $K_d$ models, sequence-calibrated turnover priors (`[SEQ_AGO2_MID_BIOCHEM_MODEL]`, `[DEGRON_INSTABILITY_PRIOR]`), ChEMBL target potencies, and DepMap CRISPR `Chronos` scores prioritize mechanistic hypotheses; definitive causal claims require paired `24 h` RT-qPCR, `38–48 h` immunoblot/immunofluorescence, `3'-UTR` seed-mutant luciferase reporter rescue, and `72 h` viability/drug-combination assays.
