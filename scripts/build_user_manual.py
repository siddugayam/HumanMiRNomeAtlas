#!/usr/bin/env python3
"""
Builds both `USER_MANUAL.md` (repository root) and `docs/manual.html` (ArchWiki-style interactive
web reference manual) for HumanMiRNomeAtlas (v3.0.0) using only the Python >= 3.9 standard library.
"""
import html
import json
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
DOCS_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    manifest_p = DOCS_DIR / "data" / "manifest.json"
    meta = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
    s1 = meta.get("stage1", {})
    s2 = meta.get("stage2", {})
    s3 = meta.get("stage3", {})
    s4 = meta.get("stage4", {})

    n_pre = s1.get("human_precursor_mirnas", 1861)
    n_mat = s1.get("human_mature_mirnas", 2789)
    n_edges = s1.get("validated_mirna_target_pairs", 1398676)
    n_chembl = s2.get("targets_with_quantitative_chembl_nM_potency", 4858)

    manual_md = f"""# HumanMiRNomeAtlas (v3.0.0) — Complete Reference Manual & Dynamic Package Guide

**Live Web Server:** https://siddugayam.github.io/HumanMiRNomeAtlas/  
**CORS REST JSON & GMT API v3:** https://siddugayam.github.io/HumanMiRNomeAtlas/api/v3/index.json  
**Source Repository & Python Package:** https://github.com/siddugayam/HumanMiRNomeAtlas  

---

## 1. Architecture Overview

`HumanMiRNomeAtlas (v3.0.0)` unifies an **installable zero-dependency Python >= 3.9 package (`humanmirnomeatlas`)**, **command-line tools**, **20+ CORS-open JSON/gzipped/GMT web endpoints**, **SHA-256-verified transparent CSV/CSV.GZ tables (`data/`)**, and a **client-side dynamic Web Workbench (`docs/index.html`)** across all **{n_pre:,}** human precursor *MIR* genes, **{n_mat:,}** mature `hsa-miR-*` strands, and **{n_edges:,}** experimentally validated human `miRNA × target` interactions (GRCh38.p14).

### Six Integrated Molecular & Kinetic Pillars
1. **RNA Secondary-Structure Thermodynamics & AGO2-RISC Biochemistry:** Exact `ViennaRNA 2.7.2` Turner-2004 precursor folding ($\\Delta G_{{\\text{{MFE}}}}$, $\\Delta G_{{\\text{{ens}}}}$, Boltzmann frequency, ensemble diversity, Drosha/DGCR8/SRSF3 `UG`/`UGU`/`CNNC` motifs), human AGO2 MID-domain 5'-nt $K_d$ (`mM`), seed/full-guide duplex $\\Delta G$, AGO2-RBNS dissociation constants ($K_{{d,\\text{{eff}}}}$ in `pM`), $k_{{\\text{{on}}}}$, $k_{{\\text{{off}}}}$, dwell time $\\tau_{{\\text{{dwell}}}}$, and 3'-uridylation/adenylation/trimming stoichiometry (`GSE72655`).
2. **Multi-Cohort Empirical Turnover & Human `ZSWIM8` TDMD:** Mature miRNA half-lives across human 4sU pulse-chase (`GSE72655`) and 5-EU chase (`GSE129431`: `G0/G1`, `Dividing`, `ESC`, `Cyrano-KO`), 12 human *ZSWIM8*-KD/KO TDMD cohorts (`MDA-MB-231`, `MCF-7`, 6 additional breast cancer lines in `GSE236778`, 4 human fibroblast lines in `GSE318673`/`GSE318674`, plus `3,478` `SUM159` AGO2-CLASH chimeric peaks in `GSE263552`), 9-lineage physical-hour human mRNA half-lives (`MCF-7`, `HeLa`, `K562`, `HEK293`, `A549`, `HepG2`, `H1-ESC`, `GM12878`; Agarwal & Kelley 2022), 3'-UTR `ARE`/`PUM`/`m6A` counts, and 4-lineage primary human dynamic-SILAC protein half-lives (Mathieson et al. 2018).
3. **Wet-Lab Transfection RNA-seq & Paired Ribo-seq $\\Delta\\text{{TE}}$ Benchmarks (`GSE140217` & `GSE60426`):** Batch-normalized human HeLa miRNA transfection fold-changes across 16 miRNAs (verified natural-log $\\ln\\text{{TPM}}$ converted via $1/\\ln 2$; McGeary, Lin & Bartel 2019 *Science*) paired with human `HeLa`/`HEK293T`/`U2OS` Ribo-seq $\\text{{RPF}}$, $\\text{{RNA}}$, and $\\Delta\\log_2\\text{{TE}}$ translational efficiency profiles (Eichhorn, Guo & Bartel 2014 *Mol. Cell*).
4. **3D Structural Proteome (`3Dmol.js` WebGL), DepMap CRISPR Essentiality & Quantitative ChEMBL `nM` Pharmacology:** Client-side WebGL dual viewer pairing human AGO2 ternary complexes (`RCSB PDB: 4W5N` & `6MDZ`) with any target protein's experimental `RCSB PDB` ligand complex or full-length `AlphaFold DB v6` structure colored by per-residue `pLDDT`, alongside DepMap CRISPR `Chronos` gene-effect scores (`MDA-MB-231`, `MCF-7`, breast, pan-cancer), curated cancer drug sensitivity/resistance biomarkers, UniProt `pI`/charge/`GRAVY`/Guruprasad Instability/`PEST`/`EC`/$K_m$, and quantitative ChEMBL `IC50`/`Ki`/`Kd` (`{n_chembl:,}` targets).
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
- `api/v3/transfection_and_riboseq_benchmarks.json` — `GSE140217` (16 human miRNAs in HeLa) & `GSE60426` (human Ribo-seq $\\Delta\\log_2\\text{{TE}}$) empirical benchmarks.
- `api/v3/depmap_and_pharmacogenomics.json` — DepMap CRISPR `Chronos` essentiality & cancer drug-response biomarker catalog.
- `api/v3/tdmd_and_halflives.json` — Multi-cohort mature miRNA half-lives, 3'-tailing stoichiometry, and 42 human *ZSWIM8* TDMD substrates.
- `api/v3/HumanMiRNomeAtlas_gene_sets.gmt` — GSEA/Enrichr-compatible `.GMT` gene-set library.
- `data/index_mirnas.json`, `data/genes_biochem.json`, `data/shards/shard_00..63.json`, `data/full_targets/full_00..63.json.gz`.

---

## 4. Scientific Interpretation & Wet-Lab Hedging Boundaries

- **Kinetic Lag Between `24 h` RT-qPCR and `38–72 h` Protein / Viability Readouts:** Because cytoplasmic mRNA deadenylation (`CCR4-NOT`) operates on transcripts with median $t_{{1/2}} \\approx 3.8\\text{{ h}}$, mRNA knockdown typically plateaus within `12–24 h`. By contrast, long-lived human proteins ($t_{{1/2,p}} \\ge 24–60\\text{{ h}}$) retain pre-existing polypeptide pools at `24 h` and require `38–72 h` for maximal protein depletion or downstream `MTT` cell-fitness phenotypes.
- **Computational Predictions vs Experimental Proof:** Thermodynamic $\\Delta G$, AGO2-RBNS $K_d$ models, sequence-calibrated turnover priors (`[SEQ_AGO2_MID_BIOCHEM_MODEL]`, `[DEGRON_INSTABILITY_PRIOR]`), ChEMBL target potencies, and DepMap CRISPR `Chronos` scores prioritize mechanistic hypotheses; definitive causal claims require paired `24 h` RT-qPCR, `38–48 h` immunoblot/immunofluorescence, `3'-UTR` seed-mutant luciferase reporter rescue, and `72 h` viability/drug-combination assays.
"""

    (REPO_ROOT / "USER_MANUAL.md").write_text(manual_md, encoding="utf-8")

    # Render clean ArchWiki-style docs/manual.html
    manual_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HumanMiRNomeAtlas (v3.0.0) — Reference Manual &amp; Dynamic Package Documentation</title>
<link rel="stylesheet" href="vendor/katex/katex.min.css">
<script src="vendor/katex/katex.min.js"></script>
<style>
  :root {{
    --bg: #ffffff; --canvas: #f8f9fa; --ink: #202124; --ink-2: #5f6368; --line: #dadce0;
    --accent: #00709b; --emerald: #137333; --crimson: #c5221f;
    --sans: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
    --mono: "SF Mono", "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: var(--sans); color: var(--ink); background: var(--bg); line-height: 1.62; font-size: 14.5px; }}
  .topbar {{ position: sticky; top: 0; z-index: 20; background: rgba(255,255,255,0.95); backdrop-filter: blur(12px); border-bottom: 1px solid var(--line); padding: 14px 28px; display: flex; justify-content: space-between; align-items: center; }}
  .topbar a {{ color: var(--accent); text-decoration: none; font-weight: 600; font-size: 13.5px; margin-left: 16px; }}
  .layout {{ max-width: 1240px; margin: 0 auto; padding: 28px; display: grid; grid-template-columns: 250px minmax(0, 1fr); gap: 34px; }}
  @media (max-width: 900px) {{ .layout {{ grid-template-columns: 1fr; }} }}
  nav.toc {{ position: sticky; top: 76px; align-self: start; background: var(--canvas); border: 1px solid var(--line); border-radius: 12px; padding: 16px; font-size: 13px; }}
  nav.toc h4 {{ margin: 0 0 10px; font-size: 12px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--ink-2); }}
  nav.toc a {{ display: block; padding: 5px 0; color: var(--ink-2); text-decoration: none; }}
  nav.toc a:hover {{ color: var(--accent); }}
  h1 {{ font-size: 24px; margin: 0 0 8px; letter-spacing: -0.02em; }}
  h2 {{ font-size: 18px; margin: 30px 0 10px; padding-bottom: 6px; border-bottom: 1px solid var(--line); }}
  h3 {{ font-size: 15px; margin: 20px 0 8px; color: var(--accent); }}
  pre {{ background: #111827; color: #f8fafc; padding: 14px 16px; border-radius: 10px; overflow-x: auto; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; }}
  code {{ font-family: var(--mono); font-size: 12.5px; background: #f1f5f9; padding: 1px 5px; border-radius: 4px; }}
  pre code {{ background: transparent; padding: 0; color: inherit; }}
  .arch-box {{ background: #f8fcff; border: 1px solid #bae6fd; border-left: 4px solid var(--accent); border-radius: 8px; padding: 12px 16px; margin: 16px 0; font-size: 13.5px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 13px; }}
  th, td {{ border: 1px solid var(--line); padding: 8px 11px; text-align: left; }}
  th {{ background: var(--canvas); font-weight: 600; }}
</style>
</head>
<body>
  <div class="topbar">
    <div><strong>HumanMiRNomeAtlas</strong> <span style="font-family:var(--mono);font-size:12px;color:var(--ink-2);">v3.0.0 Reference Manual</span></div>
    <div>
      <a href="./index.html">&larr; Return to Live Web Workbench</a>
      <a href="api/v3/index.json" target="_blank">REST API v3</a>
      <a href="https://github.com/siddugayam/HumanMiRNomeAtlas" target="_blank">GitHub Package</a>
    </div>
  </div>
  <div class="layout">
    <nav class="toc">
      <h4>Contents</h4>
      <a href="#sec-overview">1. Architecture &amp; Six Pillars</a>
      <a href="#sec-pkg">2. Python Package &amp; CLI</a>
      <a href="#sec-ode">3. Coupled RK4 Virtual Cell</a>
      <a href="#sec-3d">4. Dual 3Dmol.js WebGL Viewer</a>
      <a href="#sec-bench">5. Dynamic Experimental Lab Bench</a>
      <a href="#sec-api">6. CORS REST API v3 &amp; Shards</a>
      <a href="#sec-license">7. Licensing &amp; Boundaries</a>
    </nav>
    <article>
      <h1>HumanMiRNomeAtlas (v3.0.0) — Reference Manual</h1>
      <p style="color:var(--ink-2);">Transparent, installable dynamic Python software package, SHA-256-verified multi-omics/biochemical compendium, dual 3D WebGL structural viewer, and coupled 4th-order Runge-Kutta (<code>RK4</code>) Virtual Cell covering all <strong>{n_pre:,}</strong> human precursor <em>MIR</em> loci, <strong>{n_mat:,}</strong> mature <code>hsa-miR-*</code> strands, and <strong>{n_edges:,}</strong> validated human target interactions (GRCh38.p14).</p>

      <h2 id="sec-overview">1. Architecture &amp; Primary Data Layers</h2>
      <table>
        <thead><tr><th>Layer</th><th>Primary Public Repositories</th><th>Coverage</th><th>Physical Units &amp; Calibration</th></tr></thead>
        <tbody>
          <tr><td>RNA Folding &amp; AGO2-RISC</td><td>miRBase v22.1, Ensembl GRCh38.113, ViennaRNA 2.7.2, AGO2-RBNS</td><td><code>{n_pre:,}</code> precursors / <code>{n_mat:,}</code> mature</td><td><code>kcal/mol</code> (37 &deg;C), MID <code>mM</code>, RBNS <code>pM</code>, Dwell <code>s</code></td></tr>
          <tr><td>Multi-State Turnover &amp; TDMD</td><td>GSE72655 (4sU), GSE129431 (5-EU), GSE236778/263552/318673 (ZSWIM8)</td><td><code>363</code> 4sU/5-EU + <code>573</code> ZSWIM8-profiled (<code>42</code> TDMD)</td><td>Half-life <code>hours</code>, 3'-U/A/Trim <code>%</code>, <code>3,478</code> CLASH peaks</td></tr>
          <tr><td>Human mRNA &amp; SILAC Protein t<sub>1/2</sub></td><td>Agarwal &amp; Kelley 2022 (48 cohorts) + Mathieson 2018 (primary SILAC)</td><td><code>19,005</code> mRNA (9 lineages) / <code>7,112</code> human SILAC</td><td>Exact physical <code>hours</code> + 3'-UTR <code>ARE/PUM/m6A</code></td></tr>
          <tr><td>Wet-Lab Transfection &amp; Ribo-seq</td><td>GSE140217 (McGeary 2019 HeLa) + GSE60426 (Eichhorn 2014 Ribo-seq)</td><td><code>16</code> transfected human miRs + <code>4</code> Ribo-seq cohorts</td><td>Natural-log <code>ln(TPM)/ln(2)</code> &amp; <code>&Delta;log2(TE)</code></td></tr>
          <tr><td>3D Proteome, DepMap &amp; ChEMBL</td><td>UniProtKB, RCSB PDB, AlphaFold v6, OpenTargets/DepMap, ChEMBL</td><td><code>8,969</code> PDB / <code>20,278</code> AF6 / <code>{n_chembl:,}</code> ChEMBL</td><td><code>Chronos</code> gene effect, <code>IC50/Ki/Kd (nM)</code>, <code>LE/LLE</code></td></tr>
          <tr><td>Oncology &amp; ChIP Regulome</td><td>TCGA PanCanAtlas (32 cancers), 20 Organs, ENCODE/ReMap/JASPAR</td><td><code>23,776</code> cancer profiles / <code>48,051</code> feedback loops</td><td><code>log2FC</code>, HM450 CpG <code>&rho;</code>, Cox OS <code>HR</code></td></tr>
        </tbody>
      </table>

      <h2 id="sec-pkg">2. Dynamic Python Package &amp; Command-Line Tools</h2>
      <p>Install directly from the repository with zero required third-party dependencies (<code>Python &ge; 3.9</code> standard library):</p>
      <pre><code>git clone https://github.com/siddugayam/HumanMiRNomeAtlas.git
cd HumanMiRNomeAtlas
pip install -e .

# Query any miRNA, target gene, seed, or uncapped 1.40M-pair shard:
humanmirnome-query hsa-miR-130a-3p --target TGFBR1
humanmirnome-query TGFBR1 --json

# Run coupled 0-96 h RK4 Virtual Cell trajectory simulations:
humanmirnome-simulate --mirna hsa-miR-130a-3p --target TGFBR1 --context breast --mode mimic2p5 --csv-out rk4.csv

# Profile your own experimental RT-qPCR, small-RNA-seq RPM, or gene-list ORA datasets:
humanmirnome-profiler --qpcr docs/examples/sample_mdamb231_qpcr_ifa.tsv --mirna hsa-miR-130a-3p
humanmirnome-profiler --smallrna docs/examples/sample_smallrna_rpm.tsv
humanmirnome-profiler --ora docs/examples/sample_target_genes.txt</code></pre>

      <h2 id="sec-ode">3. Coupled 4th-Order Runge-Kutta (RK4) Virtual Cell Equations</h2>
      <div class="arch-box">
        <strong>Kinetic Lag Principle:</strong> Cytoplasmic mRNA deadenylation (<code>CCR4-NOT</code>) acts on rapid-turnover mRNAs (median <i>t</i><sub>1/2</sub> &approx; 3.8 h), reaching quasi-steady depletion by <code>12–24 h</code> (RT-qPCR window), whereas stable human proteins (<i>t</i><sub>1/2,p</sub> &ge; 24–60 h) require <code>38–72 h</code> before polypeptide pools and cell-viability (<code>MTT</code>) phenotypes equilibrate.
      </div>

      <h2 id="sec-3d">4. Dual Offline 3Dmol.js WebGL Structural Biology Workbench</h2>
      <p>Tab 2 pairs the experimental human <strong>AGO2–guide–target ternary complex</strong> (<code>RCSB PDB: 4W5N</code> canonical seed duplex and <code>PDB: 6MDZ</code> 3'-supplementary/TDMD duplex) with any selected target protein's experimental <code>RCSB PDB</code> crystal/cryo-EM structure (highlighting co-crystallized small-molecule ligands) or full-length <code>AlphaFold DB v6</code> structure colored by per-residue <code>pLDDT</code> confidence.</p>

      <h2 id="sec-bench">5. Client-Side Dynamic Experimental Lab Bench</h2>
      <p>Tab 6 executes 100% client-side in-browser analysis of uploaded or pasted <code>.tsv</code>/<code>.csv</code> experimental tables—requiring zero login and transmitting zero data over the network—including RT-qPCR &amp; immunoblot kinetic lag residual scoring, small-RNA <code>5p:3p</code> cleavage &amp; <code>ZSWIM8</code> TDMD substrate profiling, and exact log-gamma hypergeometric Over-Representation Analysis (<code>BH-FDR</code>).</p>

      <h2 id="sec-api">6. URL Deep-Linking &amp; CORS REST API v3</h2>
      <p>Every view supports deterministic bookmarkable deep links (for example <code>#mir=hsa-miR-130a-3p&amp;target=TGFBR1&amp;tab=struct3d</code>) and programmatic CORS-open HTTPS access via <a href="examples/humanmirnome_webservice_client.py" download><code>humanmirnome_webservice_client.py</code></a>.</p>

      <h2 id="sec-license">7. Licensing &amp; Wet-Lab Validation Boundaries</h2>
      <p>Source code is licensed under the <strong>MIT License</strong>; curated atlas tables and API endpoints are licensed under <strong>CC BY 4.0</strong> with full upstream attribution to UniProtKB (<a href="https://www.uniprot.org/help/license">CC BY 4.0</a>), ChEMBL (<a href="https://www.ebi.ac.uk/chembl/">CC BY-SA 3.0</a>), Open Targets (<a href="https://platform-docs.opentargets.org/licence">Open Targets Licence</a>), Broad DepMap, RCSB PDB, AlphaFold DB, NCI GDC / TCGA, and NCBI GEO.</p>
    </article>
  </div>
</body>
</html>
"""
    (DOCS_DIR / "manual.html").write_text(manual_html, encoding="utf-8")
    print("[OK] Built USER_MANUAL.md and docs/manual.html.")


if __name__ == "__main__":
    main()
