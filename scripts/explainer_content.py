#!/usr/bin/env python3
"""
Glossary definitions, genuine KaTeX LaTeX formula cards, contextual slide-over section guides,
and primary consortium citations for HumanMiRNomeAtlas (v3.0.0).
"""

TERM_GLOSSARY = {
    "kpi_mirnas": {
        "title": "2,789 Mature Human miRNAs & 1,861 Folded Precursors",
        "cat": "Genomics & Folding",
        "meaning": "Complete miRBase v22.1 Homo sapiens registry mapped to GRCh38.p14 and folded with ViennaRNA 2.7.2 (Turner-2004 energy parameters at 37 °C).",
        "latex": r"\Delta G_{\text{ens}} = -RT \ln Z, \quad P(\text{MFE}) = \exp\!\left(\frac{\Delta G_{\text{ens}} - \Delta G_{\text{MFE}}}{RT}\right)",
        "thresholds": "Median precursor ΔG_MFE = -36.70 kcal/mol; Drosha basal UG, apical UGU, and SRSF3 CNNC annotated.",
        "cite": "Lorenz et al. 2011 Algorithms Mol Biol (PMID: 22115189)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/22115189/",
    },
    "kpi_ago2_kd": {
        "title": "AGO2-MID & RBNS Seed Dissociation Constant (Kd)",
        "cat": "AGO2-RISC Biochemistry",
        "meaning": "Equilibrium dissociation constant governing human AGO2 5'-phosphate pocket loading (mM) and seed-paired target RNA binding (pM).",
        "latex": r"K_{d,\text{eff}} = \frac{k_{\text{off}}}{k_{\text{on}}}, \quad \tau_{\text{dwell}} = \frac{1}{k_{\text{off}}}, \quad k_{\text{on}} \approx 2.4\times 10^7\;\text{M}^{-1}\text{s}^{-1}",
        "thresholds": "5'-U MID Kd = 0.12 mM (vs 5'-G 3.30 mM); canonical 8mer Kd ~ 5–45 pM (dwell 400–5,000 s).",
        "cite": "Frank et al. 2010 Nature; McGeary et al. 2019 Science",
        "url": "https://pubmed.ncbi.nlm.nih.gov/31806698/",
    },
    "kpi_tdmd": {
        "title": "Human ZSWIM8 Target-Directed miRNA Degradation (TDMD)",
        "cat": "miRNA Turnover",
        "meaning": "Extensive 3'-supplementary target pairing exposes AGO2 to the ZSWIM8 Cullin-RING E3 ubiquitin ligase, accelerating mature miRNA clearance independent of slicing.",
        "latex": r"k_{\text{deg,miR}}^{\text{TDMD}} = \frac{\ln 2}{t_{1/2,\text{miR}}} \cdot \gamma_{\text{ZSWIM8}}, \quad \gamma_{\text{ZSWIM8}} = 2^{\max(0,\,\Delta\log_2\text{ZSWIM8-KD})}",
        "thresholds": "42 human TDMD substrates stabilized >= 1.41x (log2FC >= 0.50) upon ZSWIM8-KD/KO across MDA-MB-231, 8 breast lines & fibroblasts.",
        "cite": "Han et al. 2020 Science; Shi et al. 2020 Science (GSE236778 / GSE263552)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/33184237/",
    },
    "kpi_halflives": {
        "title": "9-Lineage Human mRNA & 4-Lineage Primary Human SILAC Protein t1/2",
        "cat": "Multi-Omic Turnover",
        "meaning": "Physical-hour human mRNA half-lives across 48 metabolic-labeling cohorts (MCF-7 breast, HeLa, K562, HEK293, A549, HepG2, H1-ESC, GM12878) paired with primary human dynamic-SILAC protein half-lives.",
        "latex": r"k_{m,0} = \frac{\ln 2}{t_{1/2,m}}, \quad k_p = \frac{\ln 2}{t_{1/2,p}}, \quad T_{50,\text{prot}} \approx t_{1/2,p} + t_{1/2,m}",
        "thresholds": "Rapid-turnover TFs (MYC, SMAD4: t1/2 < 10 h) deplete by 24 h; stable structural proteins (t1/2 > 36 h) require 48–72 h.",
        "cite": "Agarwal & Kelley 2022 Genome Biol; Mathieson et al. 2018 Nat Commun",
        "url": "https://pubmed.ncbi.nlm.nih.gov/36397092/",
    },
    "kpi_transfection": {
        "title": "Empirical Transfection RNA-seq & Ribo-seq Benchmark (GSE140217 / GSE60426)",
        "cat": "Wet-Lab Benchmark",
        "meaning": "Measured batch-normalized mRNA fold-changes in human HeLa transfections across 16 miRNAs (ln TPM converted via 1/ln 2) plus paired human Ribo-seq translational efficiency (Δlog2 TE).",
        "latex": r"\log_2\text{FC}_{\text{obs}} = \frac{\ln\text{TPM}_{\text{miR}} - \operatorname{median}_j(\ln\text{TPM}_j)}{\ln 2}, \quad \Delta\log_2\text{TE} = \log_2\text{FC}_{\text{RPF}} - \log_2\text{FC}_{\text{RNA}}",
        "thresholds": "At >= 12–24 h, CCR4-NOT mRNA deadenylation accounts for ~75–85% of steady-state repression while 43S block adds ~15–25%.",
        "cite": "McGeary et al. 2019 Science; Eichhorn et al. 2014 Mol Cell",
        "url": "https://pubmed.ncbi.nlm.nih.gov/25263593/",
    },
    "kpi_depmap": {
        "title": "DepMap CRISPR Chronos Essentiality (MDA-MB-231, MCF-7 & Pan-Cancer)",
        "cat": "Functional Lethality",
        "meaning": "CRISPR-Cas9 knockout cell-fitness effect score calibrated by Chronos across >1,000 human cancer cell lines, highlighting proliferation-essential targets repressed by a miRNA.",
        "latex": r"\text{Chronos} = 0 \;\text{(neutral)}, \quad \text{Chronos} \le -0.5 \;\text{(essential)}, \quad \text{Chronos} \approx -1.0 \;\text{(core lethal)}",
        "thresholds": "Chronos <= -0.5 indicates substantial 72 h–14 d cell-viability loss upon target depletion.",
        "cite": "Dempster et al. 2021 Genome Biol; Open Targets Platform v26",
        "url": "https://pubmed.ncbi.nlm.nih.gov/34906207/",
    },
    "kpi_chembl": {
        "title": "Quantitative ChEMBL Bioactivity (nM, pChEMBL, LE & LLE)",
        "cat": "Pharmacology",
        "meaning": "Experimentally measured small-molecule potency (IC50, Ki, Kd, EC50 in nM) standardized to pChEMBL (-log10 Molar) with thermodynamic Ligand Efficiency (LE) and Lipophilic Efficiency (LLE).",
        "latex": r"\text{pChEMBL} = -\log_{10}(C_{50\,[\text{M}]}), \quad \text{LE} = \frac{1.37\cdot\text{pChEMBL}}{N_{\text{heavy}}}, \quad \text{LLE} = \text{pChEMBL} - \text{cLogP}",
        "thresholds": "pChEMBL >= 7.0 corresponds to <= 100 nM potency; LE >= 0.30 kcal/mol/HA & LLE >= 5.0 indicate drug-like leads.",
        "cite": "Zdrazil et al. 2024 Nucleic Acids Res (ChEMBL v34 / OpenTargets)",
        "url": "https://www.ebi.ac.uk/chembl/",
    },
    "col_guruprasad": {
        "title": "Guruprasad Dipeptide Instability Index (II) & PEST Degrons",
        "cat": "Protein Physicochemistry",
        "meaning": "Sequence-intrinsic proteolytic instability weight across all 400 dipeptides combined with hydrophilic PEST motifs and N-end rule destabilizing N-termini.",
        "latex": r"\text{II} = \frac{10}{L}\sum_{i=1}^{L-1} \text{DIWV}(x_i x_{i+1})",
        "thresholds": "II < 40 predicts intrinsic folded stability in vitro; II > 40 indicates rapid ubiquitin-proteasome / PEST turnover.",
        "cite": "Guruprasad, Reddy & Pandit 1990 Protein Eng (PMID: 2075190)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/2075190/",
    },
}

FORMULA_CARDS = [
    {
        "id": "F1",
        "cat": "Coupled ODE System",
        "title": "Coupled 4th-Order Runge-Kutta (RK4) Virtual Cell Equations",
        "desc": "Simultaneously integrates time-varying free AGO2:miRNA complex, Langmuir target-site occupancy θ(t) under competing ceRNA sponge load, CCR4-NOT deadenylation-accelerated mRNA decay, and 43S-attenuated protein synthesis.",
        "latex": r"\frac{dM}{dt} = k_{\text{syn},m} - k_{m,0}\bigl(1 + \alpha_{\max}\theta(t)\bigr)M(t), \qquad \frac{dP}{dt} = k_{\text{syn},p}\bigl(1 - \beta_{\max}\theta(t)\bigr)M(t) - k_p P(t)",
        "vars": [
            [r"M(t),\; P(t)", "Normalized target mRNA and protein abundance (% of unperturbed basal steady state = 100%)"],
            [r"\theta(t)", r"Fractional AGO2-RISC occupancy: [AGO2:miR]_free(t) / ([AGO2:miR]_free(t) + K_{d,eff}(1 + C_sponge))"],
            [r"k_{m,0},\; k_p", r"Basal lineage-specific first-order decay constants ln(2)/t_{1/2,m} and ln(2)/t_{1/2,p} (h^-1)"],
            [r"\alpha_{\max},\; \beta_{\max}", "Maximal CCR4-NOT deadenylation acceleration and 43S initiation block fractions"],
        ],
        "cite": "Eichhorn et al. 2014 Mol Cell; McGeary et al. 2019 Science",
        "url": "https://pubmed.ncbi.nlm.nih.gov/31806698/",
    },
    {
        "id": "F2",
        "cat": "AGO2-RBNS Equilibrium",
        "title": "Multi-Site Cooperative AGO2-RISC Effective Dissociation Constant",
        "desc": "Combines RNA Bind-n-Seq seed affinity (8mer, 7mer-m8, 7mer-A1, 6mer), ViennaRNA 3'-supplementary pairing stabilization, and multi-MRE additive avidity across the canonical GRCh38 3'-UTR.",
        "latex": r"\frac{1}{K_{d,\text{eff}}} = \sum_{s \in \text{3'UTR}} \frac{\omega_{\text{supp}}(s)}{K_{d,\text{RBNS}}(s)}, \qquad \tau_{\text{dwell}} = \frac{1}{k_{\text{on}}\,K_{d,\text{eff}}}",
        "vars": [
            [r"K_{d,\text{RBNS}}(s)", "Site-type dissociation constant (pM) calibrated to human AGO2 RNA Bind-n-Seq"],
            [r"\omega_{\text{supp}}(s)", "3'-supplementary pairing affinity multiplier (nt 13–16 Watson-Crick helix)"],
            [r"\tau_{\text{dwell}}", "Mean physical residence time (seconds) of AGO2-RISC on the target mRNA"],
        ],
        "cite": "McGeary, Lin & Bartel 2019 Science; Salomon et al. 2015 Cell",
        "url": "https://pubmed.ncbi.nlm.nih.gov/26140592/",
    },
    {
        "id": "F3",
        "cat": "RNA Partition Function",
        "title": "Precursor Hairpin Boltzmann Ensemble Free Energy & Base-Pair Diversity",
        "desc": "Exact McCaskill dynamic-programming partition function over all valid secondary structures of the pri-/pre-miRNA hairpin at 37 °C (1 M NaCl Turner-2004 parameters).",
        "latex": r"Z = \sum_{\mathcal{S}} e^{-\Delta G(\mathcal{S})/RT}, \qquad \Delta G_{\text{ens}} = -RT\ln Z, \qquad \langle D \rangle = \sum_{i<j} p_{ij}(1 - p_{ij})",
        "vars": [
            [r"Z,\; \Delta G_{\text{ens}}", "Partition function and thermodynamic ensemble free energy (kcal/mol at 310.15 K)"],
            [r"p_{ij}", "Equilibrium marginal base-pairing probability between nucleotides i and j"],
            [r"\langle D \rangle", "Ensemble structural diversity (mean base-pair distance across thermal conformations)"],
        ],
        "cite": "McCaskill 1990 Biopolymers; Lorenz et al. 2011 ViennaRNA 2",
        "url": "https://pubmed.ncbi.nlm.nih.gov/22115189/",
    },
    {
        "id": "F4",
        "cat": "ZSWIM8 TDMD Kinetics",
        "title": "Target-Directed miRNA Degradation (TDMD) Clearance Acceleration",
        "desc": "Quantifies mature guide-strand destabilization driven by endogenous chimeric trigger RNAs that recruit the ZSWIM8 Cullin-3 E3 ubiquitin ligase to degrade AGO2.",
        "latex": r"t_{1/2,\text{miR}}^{\text{eff}} = \frac{t_{1/2,\text{miR}}^{\text{basal}}}{\gamma_{\text{TDMD}}}, \qquad \gamma_{\text{TDMD}} = 2^{\operatorname{median}(\log_2\text{FC}_{\text{ZSWIM8-KD/CTRL}})}",
        "vars": [
            [r"\log_2\text{FC}_{\text{ZSWIM8-KD}}", "Empirical mature miRNA stabilization upon ZSWIM8 depletion (MDA-MB-231, 8 breast lines, fibroblasts)"],
            [r"\gamma_{\text{TDMD}}", "Fold acceleration of basal miRNA decay caused by active endogenous ZSWIM8 TDMD"],
        ],
        "cite": "Shi et al. 2020 Science; Han et al. 2020 Science (GSE236778 / GSE263552)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/33184236/",
    },
    {
        "id": "F5",
        "cat": "Wet-Lab Transfection & Ribo-seq",
        "title": "Batch-Normalized Transfection Repression & Translational Efficiency (ΔTE)",
        "desc": "Decomposes empirical cellular repression into cytoplasmic mRNA destabilization (RNA-seq) and pure ribosome-footprint initiation/elongation blockade (Ribo-seq RPF).",
        "latex": r"\log_2\text{FC}_{\text{mRNA}} = \frac{\ln\text{TPM}_{\text{miR}} - \ln\text{TPM}_{\text{ctrl}}}{\ln 2}, \qquad \Delta\log_2\text{TE} = \log_2\text{FC}_{\text{RPF}} - \log_2\text{FC}_{\text{mRNA}}",
        "vars": [
            [r"\ln\text{TPM}", "Natural-log transcripts per million in GSE140217 (verified sum(exp(x)) = 10^6 TPM)"],
            [r"\Delta\log_2\text{TE}", "Pure translational repression shift independent of mRNA decay (GSE60426 human HeLa/HEK293T/U2OS)"],
        ],
        "cite": "McGeary et al. 2019 Science (GSE140217); Eichhorn et al. 2014 Mol Cell (GSE60426)",
        "url": "https://pubmed.ncbi.nlm.nih.gov/25263593/",
    },
    {
        "id": "F6",
        "cat": "Dynamic Profiler Statistics",
        "title": "Exact Log-Gamma Hypergeometric ORA & Benjamini-Hochberg FDR",
        "desc": "Client-side and CLI targetome pathway enrichment computed without normal approximations using exact log-factorial combinatorics.",
        "latex": r"p(X \ge k) = \sum_{x=k}^{\min(K,n)} \frac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}, \qquad q_i = \min_{j \ge i}\!\left(1,\; \frac{m \cdot p_{(j)}}{j}\right)",
        "vars": [
            [r"N,\; K,\; n,\; k", "Human protein-coding universe (19,888), gene-set size K, user query size n, and overlap k"],
            [r"m,\; q_i", "Total tested .GMT gene sets m and step-up Benjamini-Hochberg false discovery rate q_i"],
        ],
        "cite": "Benjamini & Hochberg 1995 J R Stat Soc B",
        "url": "https://doi.org/10.1111/j.2517-6161.1995.tb02031.x",
    },
]

SECTION_GUIDES = {
    "vc": {
        "title": "Coupled RK4 Biochemical Virtual Cell (0–96 h)",
        "body": (
            "<p>This workbench integrates a coupled 4th-order Runge-Kutta (<code>RK4</code>, <code>Δt = 0.05 h</code>) ODE model linking "
            "AGO2-RBNS seed dissociation kinetics (<i>K<sub>d,eff</sub></i> in pM), <code>ZSWIM8</code> TDMD mature miRNA turnover, "
            "<code>CCR4-NOT</code> deadenylation acceleration (<i>k<sub>dead</sub></i>), and <code>43S</code> translational blockade.</p>"
            "<p><strong>Why 24 h RT-qPCR and 38–72 h Protein Readouts Diverge:</strong> Target mRNAs typically turn over with half-lives of "
            "<code>2–6 h</code> (reaching near-maximal depletion by <code>12–24 h</code>), whereas folded human proteins exhibit primary SILAC half-lives "
            "spanning <code>1.5 h</code> to <code>>100 h</code>. Slow-turnover proteins exhibit a mathematical response lag (<i>T</i><sub>50</sub>) requiring "
            "<code>38–72 h</code> before protein depletion or <code>MTT</code> viability phenotypes manifest.</p>"
            "<p><strong>Wet-Lab Benchmark Overlay:</strong> When available in <code>GSE140217</code> (16 transfected human miRNAs in HeLa) or "
            "<code>GSE60426</code> (paired Ribo-seq/mRNA-seq), empirical wet-lab measurements appear directly on the trajectory plot as gold diamonds.</p>"
        ),
    },
    "struct3d": {
        "title": "Dual 3D WebGL Structural Biology Workbench (AGO2-RISC & Target Proteome)",
        "body": (
            "<p>Powered offline by vendored <code>3Dmol.js</code>, this dual WebGL workbench pairs the <strong>human AGO2–miRNA–target ternary complex</strong> "
            "with the <strong>3D experimental or AlphaFold v6 structure</strong> of any selected target protein:</p>"
            "<ul><li><strong>Left Viewport (Human AGO2 Ternary Complex):</strong> Toggle between canonical seed-paired human AGO2 (<code>RCSB PDB: 4W5N</code>, "
            "Schirle et al. 2014 <em>Science</em>) and 3'-supplementary/TDMD-paired human AGO2 (<code>RCSB PDB: 6MDZ</code>, Sheu-Gruttadauria et al. 2019 "
            "<em>Mol Cell</em>). Inspect the <code>MID</code> 5'-phosphate pocket (coloring 5'-U/A/C/G affinity), <code>PAZ</code> 3'-pocket, and <code>PIWI</code> cleft.</li>"
            "<li><strong>Right Viewport (Target Protein 3D Structure):</strong> Toggle between the highest-resolution experimental <code>RCSB PDB</code> crystal/cryo-EM "
            "structure (with co-crystallized small-molecule inhibitors rendered as sticks/spheres) and the full-length <code>AlphaFold DB v6</code> coordinate model "
            "colored by per-residue <code>pLDDT</code> confidence (<code>&gt;90</code> dark blue, <code>70–90</code> cyan, <code>50–70</code> gold, <code>&lt;50</code> disordered degrons).</li></ul>"
        ),
    },
    "targets": {
        "title": "Uncapped 1,398,676-Pair Targetome, DepMap CRISPR Essentiality & ChEMBL nM Pharmacology",
        "body": (
            "<p>By default, each miRNA loads its top biochemically &amp; functionally ranked targets instantly. Clicking "
            "<strong>Load Complete Uncapped Targetome</strong> streams and decompresses <code>data/full_targets/full_XX.json.gz</code> in-browser via "
            "<code>DecompressionStream('gzip')</code>, unlocking <strong>100% of all 1,398,676 experimentally validated human miRNA-target interactions</strong>.</p>"
            "<p>Every target is cross-annotated with <strong>DepMap CRISPR Chronos essentiality</strong> (<code>MDA-MB-231</code> TNBC, <code>MCF-7</code> luminal breast, "
            "and pan-cancer consensus), curated <strong>cancer drug sensitivity/resistance biomarkers</strong>, 9-lineage mRNA &amp; 4-lineage primary human SILAC "
            "protein half-lives, UniProt <code>pI</code>/<code>GRAVY</code>/Guruprasad Instability/<code>EC</code>/<i>K<sub>m</sub></i>, and quantitative ChEMBL <code>nM</code> potency.</p>"
        ),
    },
    "bench": {
        "title": "Dynamic Experimental Lab Bench (Client-Side RT-qPCR, Small-RNA & Hypergeometric ORA)",
        "body": (
            "<p>All uploaded or pasted experimental files are analyzed <strong>100% locally in your browser's JavaScript engine</strong> (zero server uploads, "
            "zero login required) using the exact same equations as <code>humanmirnome-profiler</code>:</p>"
            "<ul><li><strong>RT-qPCR / Immunoblot Kinetic Profiler:</strong> Upload <code>.tsv</code>/<code>.csv</code> columns (<code>gene</code>, <code>ddCt_24h</code> or "
            "<code>log2FC_mRNA_24h</code>, optional <code>protein_pct_38h</code>) to compute coupled RK4 Virtual Cell residuals, distinguish direct MRE targets from "
            "downstream transcriptional cascades, and identify DepMap CRISPR-lethal targets.</li>"
            "<li><strong>Small-RNA 5p:3p &amp; ZSWIM8 TDMD Scorer:</strong> Computes within-hairpin <code>log2((5p+1)/(3p+1))</code> ratios, <code>miR-451a/miR-144</code> "
            "AGO2-slicer control, and endogenous TDMD guide depletion.</li>"
            "<li><strong>Exact Hypergeometric ORA:</strong> Evaluates user gene lists against curated human miRNA targetomes, DepMap lethal modules, and ChEMBL druggable sets with <code>BH-FDR</code>.</li></ul>"
        ),
    },
}
