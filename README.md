# Pan-Human miRNome Encyclopedia, Biochemical Atlas & Coupled RK4 Virtual Cell (v2.0)

Interactive static web application and multi-omics/biochemical compendium covering all **1,861** human precursor *MIR* genes and **2,789** mature `hsa-miR-*` strands (*Homo sapiens*, GRCh38.p14).

## Molecular, Biochemical & Kinetic Layers Included

1. **Exact RNA Folding & AGO2-RISC Biochemistry (`ViennaRNA 2.7.2` + AGO2-RBNS):**
   - Exact Turner-2004 precursor hairpin dot-bracket secondary structures, minimum free energy (`dG_MFE`), Boltzmann partition-function ensemble free energy (`dG_ens`), MFE probability, ensemble diversity, and Drosha/DGCR8/SRSF3 motifs (`UG`, `UGU`, `CNNC`).
   - 5'-terminal nucleotide human AGO2 MID-domain binding constants (`Kd` in `mM`, Frank et al. 2010 *Nature*), seed & full-guide duplex `dG`, and canonical `8mer` / `7mer-m8` AGO2-RBNS dissociation constants (`Kd` in `pM`, McGeary et al. 2019 *Science*; Salomon et al. 2015 *Cell*), `k_on`, `k_off`, and RISC target dwell times (`tau_dwell`).
   - `3'-uridylation` (`TUT4/7`), `3'-adenylation` (`TENT2`), and `3'-exonucleolytic trimming` stoichiometry (`GSE72655`).
2. **Multi-Cohort Empirical Half-Lives & Human `ZSWIM8` TDMD Turnover:**
   - Mature miRNA turnover across 4sU pulse-chase (`GSE72655`), spike-in 5-EU quiescent `G0/G1`, `Dividing`, `ESC`, and `Cyrano-KO` (`GSE129431`), plus 12 human `ZSWIM8` Target-Directed miRNA Degradation (`TDMD`) cohorts (`MDA-MB-231`, `MCF-7`, `SUM159` + 5 human breast cancer cell lines in `GSE236778`; `HFF1`, `BJ`, `IMR90`, `BJ-5ta` in `GSE318673`/`GSE318674`; and `3,478` endogenous human AGO2-chimeric TDMD trigger peaks in `GSE263552`).
   - Cell-type-resolved human target mRNA half-lives across 9 cell contexts (`MCF-7` breast, `HeLa`, `K562`, `HEK293`, `A549`, `HepG2`, `H1-ESC`, `GM12878`, `RPE` from 54 cohorts in Agarwal & Kelley 2022) + canonical GRCh38 `3'-UTR` `ARE (AUUUA)`, `PUM1/2`, and `m6A` motif counts (`19,595` genes).
   - Strictly human primary cell-type dynamic-SILAC protein half-lives (`Human B-cells`, `Human NK cells`, `Human Hepatocytes`, `Human Monocytes` across `7,112` proteins, Mathieson et al. 2018).
3. **Target Proteome Physicochemistry, Enzymology (`EC` / `Km`), 3D Structures & Quantitative ChEMBL `nM` Pharmacology:**
   - Exact Biopython `pI`, net charge at pH 7.4, `GRAVY` hydropathy, Guruprasad 400-dipeptide Instability Index, Aliphatic Index, `PEST` & `N-end rule` degrons, phosphorylation & ubiquitylation PTM site counts across `19,888` reviewed human proteins (`4,573` `EC` enzymes; `1,292` parsed `Km` values).
   - Experimental RCSB PDB (`8,969`) & AlphaFold DB v6 (`20,278`) 3D metrics.
   - Quantitative ChEMBL `IC50` / `Ki` / `Kd` / `EC50` (`nM`), `pChEMBL`, Ligand Efficiency (`LE`), Lipophilic Efficiency (`LLE`), and Small-Molecule / Antibody / PROTAC tractability across `4,858` human targets (`3,230` sub-100 nM targets; `1,047` approved-drug targets).
4. **32 TCGA Cancer Cohorts, 20 Normal Human Organs, 7 CPTAC Cohorts & ENCODE/ReMap ChIP-seq Feedback Loops:**
   - `23,776` `miRNA x cancer` profiles and `48,051` direct chromatin-bound `TF <-> miRNA` feedback loops.

## Data Licensing & Attribution

Derived strictly from public primary repositories: UniProtKB ([CC BY 4.0](https://www.uniprot.org/help/license)), ChEMBL / OpenTargets ([CC BY-SA 3.0](https://www.ebi.ac.uk/chembl/)), Ensembl GRCh38, miRBase v22.1, UCSC Genome Browser, RCSB PDB, AlphaFold DB, NCI GDC / TCGA PanCanAtlas, ClinicalTrials.gov, ENCODE, ReMap 2022, JASPAR 2024, STRING v12, and NCBI GEO (`GSE72655`, `GSE129431`, `GSE236778`, `GSE263552`, `GSE318673`, `GSE318674`).
