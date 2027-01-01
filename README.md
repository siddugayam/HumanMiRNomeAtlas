# HumanMiRNomeAtlas (v3.0.0)

**Dynamic Python package, SHA-256-verified biochemical & multi-omics database, dual 3D WebGL structural workbench (`3Dmol.js`), uncapped `1,398,676`-pair human targetome, multi-cohort half-life ($t_{1/2}$) & `ZSWIM8` TDMD atlas, empirical `GSE140217`/`GSE60426` transfection & Ribo-seq $\Delta\text{TE}$ benchmarks, `Broad DepMap` CRISPR `Chronos` essentiality (`N = 1,258` screens), quantitative `ChEMBL` `nM` pharmacology, and coupled 4th-order Runge-Kutta (`RK4`) Virtual Cell across all `1,861` human precursor *MIR* genes and `2,789` mature `hsa-miR-*` strands (GRCh38.p14)**

[![Web Server](https://img.shields.io/badge/Web_Server-Live_HTTPS_(No_Login)-00709b.svg)](https://siddugayam.github.io/HumanMiRNomeAtlas/)
[![User Manual](https://img.shields.io/badge/User_Manual-Reference_Docs-0088cc.svg)](https://siddugayam.github.io/HumanMiRNomeAtlas/manual.html)
[![REST API v3](https://img.shields.io/badge/REST_API_v3-CORS_JSON_%26_GMT-137333.svg)](https://siddugayam.github.io/HumanMiRNomeAtlas/api/v3/index.json)
[![Python Package](https://img.shields.io/badge/Python_Package-Stdlib_%E2%89%A53.9_(Zero_Deps)-3776ab.svg)](pyproject.toml)
[![Container](https://img.shields.io/badge/Container-Dockerfile-2496ed.svg)](Dockerfile)
[![CI Reproducibility](https://github.com/siddugayam/HumanMiRNomeAtlas/actions/workflows/ci_verify_and_deploy.yml/badge.svg)](https://github.com/siddugayam/HumanMiRNomeAtlas/actions/workflows/ci_verify_and_deploy.yml)
[![Code License: MIT](https://img.shields.io/badge/Code_License-MIT-blue.svg)](LICENSE)
[![Data License: CC BY 4.0](https://img.shields.io/badge/Data_License-CC_BY_4.0-green.svg)](LICENSE-data.md)

<p align="center">
  <img src="figures/Graphical_Abstract.svg" alt="HumanMiRNomeAtlas v3.0.0 Graphical Abstract" width="100%">
</p>

---

## Overview

**HumanMiRNomeAtlas (v3.0.0)** is an open, transparent, zero-dependency Python software package (`humanmirnomeatlas`), command-line toolkit, CORS-open REST JSON/GMT web service, and interactive client-side computational workbench unifying quantitative RNA thermodynamics, AGO2-RISC binding kinetics, multi-lineage cellular turnover, 3D structural biology, CRISPR cell-fitness lethality, small-molecule pharmacology, and coupled ordinary differential equation (`ODE`) simulation across the entire human microRNAome (*Homo sapiens*, GRCh38.p14).

### Key Integrative & Dynamic Capabilities in v3.0.0
1. **Exact RNA Folding & AGO2-RISC Dissociation Kinetics (`1,861` precursors / `2,789` mature strands):** `ViennaRNA 2.7.2` (`Turner-2004`, `37 °C`) precursor hairpin $\Delta G_{\text{MFE}}$ (median `-36.70 kcal/mol`), McCaskill partition-function $\Delta G_{\text{ens}}$, Boltzmann frequency, ensemble diversity, Microprocessor `UG`/`UGU`/`CNNC` motifs, human AGO2 MID-pocket 5'-nucleotide $K_d$ (`U: 0.12`, `A: 0.26`, `C: 2.40`, `G: 3.30 mM`), RNA Bind-n-Seq (`RBNS`) seed $K_{d,\text{eff}}$ (`pM`), $k_{\text{on}}$, $k_{\text{off}}$, RISC target dwell time $\tau_{\text{dwell}}$, and 3'-uridylation/adenylation/trimming stoichiometry (`GSE72655`).
2. **Multi-Cohort Empirical Half-Lives ($t_{1/2}$) & Human `ZSWIM8` TDMD (`12` cohorts + `3,478` CLASH chimeras):** Mature miRNA turnover across human 4sU pulse-chase (`GSE72655`) and 5-EU chase (`GSE129431`: `G0/G1`, `Dividing`, `ESC`, `Cyrano-KO`), 12 human *ZSWIM8*-KD/KO TDMD datasets (`MDA-MB-231`, `MCF-7`, 6 breast cancer lines in `GSE236778`, 4 human fibroblast cohorts in `GSE318673`/`GSE318674`, and `SUM159` AGO2-chimeric trigger peaks in `GSE263552`), **9-lineage physical-hour human mRNA half-lives** (`19,005` genes across 48 converted cohorts including `MCF-7` breast 4sU, `HeLa`, `K562`, `HEK293`, `A549`, `HepG2`, `H1-ESC`, `GM12878`; Agarwal & Kelley 2022), GRCh38 `3'-UTR` `ARE`/`PUM`/`m6A` decay motifs, and **4-lineage primary human dynamic-SILAC protein half-lives** (`7,112` human proteins across B-cells, NK cells, hepatocytes, and monocytes; Mathieson et al. 2018).
3. **Empirical Wet-Lab Transfection RNA-seq & Paired Human Ribo-seq $\Delta\text{TE}$ Benchmarks (`GSE140217` & `GSE60426`):** `59,654` batch-normalized HeLa miRNA transfection measurements across 16 human miRNAs (verified natural-log $\ln\text{TPM}$ converted via $1/\ln 2$; McGeary, Lin & Bartel 2019 *Science*) paired with `28,026` human `HeLa`/`HEK293T`/`U2OS` Ribo-seq $\text{RPF}$, $\text{RNA}$, and $\Delta\log_2\text{TE}$ translational efficiency records (Eichhorn, Guo & Bartel 2014 *Mol. Cell*).
4. **Uncapped `1,398,676`-Pair Gzipped Targetome, DepMap CRISPR `Chronos` Essentiality & Quantitative ChEMBL `nM` Pharmacology:** `100%` of all `1,398,676` experimentally validated human `miRNA × target` edges distributed in 64 stream-decompressing `.json.gz` shards, cross-annotated with Broad DepMap CRISPR `Chronos` gene-effect scores (`MDA-MB-231` TNBC, `MCF-7`, breast lineage, and pan-cancer consensus across `1,258` screens), curated cancer drug sensitivity/resistance biomarkers, UniProt `pI`/charge/`GRAVY`/Guruprasad Instability/`PEST`/`EC`/$K_m$ (`1,292` parsed $K_m$ values), `8,969` RCSB PDB & `20,278` AlphaFold v6 3D models, and `4,858` targets with quantitative ChEMBL `IC50`/`Ki`/`Kd` (`3,230` sub-100 nM).
5. **Dual Offline `3Dmol.js` WebGL Structural Workbench, Coupled `RK4` Virtual Cell & Client-Side Experimental Lab Bench:** Interactive `0–96 h` 4th-order Runge-Kutta (`RK4`) ODE simulator, dual 3D WebGL viewer pairing human AGO2 ternary RISC (`PDB: 4W5N` & `6MDZ`) with target `PDB`/`AlphaFold v6` structures, and zero-upload client-side/CLI profilers for user RT-qPCR (`ddCt`/`log2FC`), small-RNA-seq `5p:3p` & `ZSWIM8` TDMD scoring, and exact log-gamma hypergeometric `ORA` (`BH-FDR`).

---

## Quick Start: Installing the Dynamic Package, Running CLI Simulations & Verifying Checksums

### 1. Install package & run clean-room offline rebuild + unit tests (zero external packages required)
```bash
git clone https://github.com/siddugayam/HumanMiRNomeAtlas.git
cd HumanMiRNomeAtlas
pip install -e .

python3 scripts/build_web_explorer.py
python3 scripts/build_user_manual.py
python3 -m unittest discover -s tests -v
```

> **Reference Documentation & Data Dictionary:** Read the [User Manual (`USER_MANUAL.md`)](USER_MANUAL.md), [Web Manual (`manual.html`)](https://siddugayam.github.io/HumanMiRNomeAtlas/manual.html), and column-by-column [Data Dictionary (`DATA_DICTIONARY.md`)](DATA_DICTIONARY.md).

### 2. Command-line querying, coupled RK4 Virtual Cell simulation & experimental profiling
```bash
# Query any mature human miRNA, precursor, seed, or uncapped (miRNA, target) pair:
humanmirnome-query hsa-miR-130a-3p --target TGFBR1
humanmirnome-query TGFBR1 --json
humanmirnome-query --seed AGUGCAA

# Run dynamic 0-96 h coupled RK4 Virtual Cell trajectory simulations (with CSV export):
humanmirnome-simulate --mirna hsa-miR-130a-3p --target TGFBR1 --context breast --mode mimic2p5 --csv-out tgfbr1_rk4.csv
humanmirnome-simulate --mirna hsa-miR-155-5p --target BACH1 --context hela --mode mimic5

# Analyze experimental RT-qPCR/IFA tables, small-RNA-seq RPM matrices, or gene-list ORA:
humanmirnome-profiler --qpcr docs/examples/sample_mdamb231_qpcr_ifa.tsv --mirna hsa-miR-130a-3p --context breast
humanmirnome-profiler --smallrna docs/examples/sample_smallrna_rpm.tsv
humanmirnome-profiler --ora docs/examples/sample_target_genes.txt

# Query CORS-open REST JSON API v3 directly over HTTPS:
curl -sL https://siddugayam.github.io/HumanMiRNomeAtlas/api/v3/index.json
```

### 3. Containerized Web Server & CLI (`Docker`)
```bash
docker build -t humanmirnomeatlas:3.0.0 .
docker run --rm -p 8000:8000 humanmirnomeatlas:3.0.0
```

---

## Repository Directory Layout

```text
HumanMiRNomeAtlas/
├── humanmirnomeatlas/          # Installable zero-dependency Python >=3.9 package (AtlasClient, RK4 ODE, Profiler)
├── data/                       # Transparent CSV/CSV.GZ primary tables, validation benchmarks & SHA-256 manifest
├── docs/                       # Live Web Workbench (index.html, manual.html, vendored 3Dmol.js + KaTeX, api/v3/, data/)
├── figures/                    # Vector PDF + 300-DPI PNG plates (Figures 1–7) & Graphical_Abstract.svg
├── notebooks/                  # Interactive Jupyter quickstart notebook
├── scripts/                    # Deterministic data/web/manual builders & zero-install CLI entrypoints
├── tests/                      # Automated SHA-256, schema, unit, path-hygiene & RK4 ODE test suite
├── CITATION.cff / .zenodo.json # Machine-readable citation & Zenodo archival metadata
├── DATA_DICTIONARY.md          # Complete column-by-column schema, units & provenance reference
└── USER_MANUAL.md              # Complete CLI, Python API, REST Web Service & Web Workbench manual
```

---

## Data Attribution and Licensing
- **HumanMiRNomeAtlas Source Code (`humanmirnomeatlas/`, `scripts/`, `tests/`):** [MIT License](LICENSE) · **Curated Data, Figures & API (`data/`, `figures/`, `docs/`):** [CC BY 4.0](LICENSE-data.md).
- Upstream public consortia and repositories are attributed per their open licenses: **UniProtKB** ([CC BY 4.0](https://www.uniprot.org/help/license)), **ChEMBL** ([CC BY-SA 3.0](https://www.ebi.ac.uk/chembl/)), **Open Targets Platform** ([Open Targets Licence](https://platform-docs.opentargets.org/licence)), **Broad DepMap** ([CC BY 4.0](https://depmap.org/portal/)), **RCSB Protein Data Bank** ([Usage Policy](https://www.rcsb.org/pages/usage-policy)), **AlphaFold Protein Structure Database v6** ([CC BY 4.0](https://alphafold.ebi.ac.uk/)), **miRBase v22.1**, **Ensembl GRCh38.113**, **UCSC Genome Browser**, **GTEx v8**, **Human Protein Atlas**, **NCI GDC / TCGA PanCanAtlas**, **CPTAC**, **ClinicalTrials.gov**, **ENCODE**, **ReMap 2022**, **JASPAR 2024**, **STRING v12.0**, and **NCBI GEO** (`GSE72655`, `GSE129431`, `GSE140217`, `GSE60426`, `GSE236778`, `GSE263552`, `GSE318673`, `GSE318674`).
