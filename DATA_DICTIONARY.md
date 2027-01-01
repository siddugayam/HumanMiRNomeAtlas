# HumanMiRNomeAtlas (v3.0.0) — Complete Data Dictionary & Schema Reference

All tables in `data/` and JSON/gzipped shards in `docs/data/` and `docs/api/v3/` are generated deterministically from primary public biomedical repositories and verified by SHA-256 checksums in `data/snapshot_manifest.json`.

---

## 1. `data/human_mirna_precursors_1861_thermodynamics_grch38.csv`
**1,861 rows (human precursor *MIR* loci mapped to GRCh38.p14) × 24 columns.**
- `mirbase_precursor_id` / `mirbase_precursor_acc`: Canonical miRBase v22.1 precursor identifier (`hsa-mir-130a`) and accession (`MI0000448`).
- `hgnc_symbol`: Official HGNC precursor gene symbol (*MIR130A*).
- `chrom`, `start_grch38`, `end_grch38`, `strand`: 1-based closed GRCh38.p14 genomic coordinates.
- `genomic_context` & `host_gene_symbol`: Host transcriptional architecture (`Host_SameStrand`, `Intergenic`, `Antisense_Overlap`) and Ensembl GRCh38.113 host locus.
- `genomic_cluster_id`: 10 kb polycistronic *MIR* genomic cluster identifier (`Singleton` if isolated).
- `hairpin_rna_sequence`: Primary precursor RNA sequence (`5' -> 3'`, `A/C/G/U`).
- `vienna_dot_bracket`: Exact Minimum Free Energy (`MFE`) secondary structure computed by `ViennaRNA 2.7.2` (`Turner-2004` parameters, `37 °C`, `1 M NaCl`).
- `vienna_mfe_dG_kcal_mol`: Hairpin Minimum Free Energy $\Delta G_{\text{MFE}}$ (`kcal/mol`; human median `-36.70 kcal/mol`).
- `vienna_ensemble_dG_kcal_mol`: McCaskill partition-function ensemble free energy $\Delta G_{\text{ens}} = -RT \ln Z$ (`kcal/mol`).
- `vienna_mfe_boltzmann_prob`: Equilibrium Boltzmann probability $P(\text{MFE}) = \exp((\Delta G_{\text{ens}} - \Delta G_{\text{MFE}})/RT)$ (`0–1`).
- `vienna_ensemble_diversity`: Mean pairwise base-pair distance across the thermal Boltzmann ensemble (`bp`).
- `vienna_paired_bp_count`, `vienna_apical_loop_nt`, `vienna_internal_bulges_count`: Structural stem base-pair count, apical loop length (`nt`), and internal bulge count.
- `pri_basal_UG_motif`, `pri_apical_UGU_GUG_motif`, `pri_downstream_CNNC_motif`: Boolean presence of Microprocessor DROSHA (`-14 nt UG`), DGCR8 (`apical UGU/GUG`), and SRSF3 (`+17 nt CNNC`) processing motifs.
- `phyloP100way_mean` & `phastCons100way_mean`: Mean UCSC 100-vertebrate evolutionary basewise conservation across the hairpin locus.

---

## 2. `data/human_mirna_mature_2789_complete_biochemical_atlas.csv`
**2,789 rows (all human mature `hsa-miR-*` / `hsa-let-7*` guide & passenger strands) × 62 columns.**
- `mature_mirna_id` & `mature_mirna_acc`: miRBase v22.1 mature identifier (`hsa-miR-130a-3p`) and accession (`MIMAT0000425`).
- `hgnc_symbol`, `precursor_mirna_id`, `precursor_mirna_acc`, `arm`: Parent *MIR* symbol, precursor ID/accession, and processed arm (`5p` or `3p`).
- `mature_rna_sequence` & `seed_7mer_m8_rna`: Mature `5' -> 3'` sequence and `nt 2–8` canonical seed sequence.
- `nt5_identity`, `ago2_mid_5p_Kd_mM`, `ago2_5p_loading_efficiency_rel`: 5'-terminal nucleotide (`U`, `A`, `C`, `G`), experimental human AGO2 MID-domain nucleotide monophosphate $K_d$ (`U: 0.12`, `A: 0.26`, `C: 2.40`, `G: 3.30 mM`; Frank et al. 2010 *Nature*), and relative AGO2 loading efficiency (`0–1`).
- `vienna_seed_duplex_dG_kcal_mol` & `vienna_full_guide_duplex_dG_kcal_mol`: Exact `ViennaRNA` duplex free energy (`kcal/mol` at `37 °C`) for seed-only (`nt 2–8`) and full-length guide-target RNA duplexes.
- `ago2_canonical_8mer_Kd_pM` & `ago2_canonical_7mer_m8_Kd_pM`: Sequence-calibrated human AGO2 RNA Bind-n-Seq (`RBNS`) dissociation constants (`pM`; McGeary et al. 2019 *Science*).
- `half_life_steady_hr`, `half_life_human_4su_hr`, `half_life_g0_contact_inhibited_hr`, `half_life_dividing_hr`, `half_life_esc_stem_hr`, `half_life_cyrano_ko_hr`, `half_life_biochem_model_hr`, `half_life_evidence_tier`: Multi-cohort mature miRNA half-lives (`hours`) integrating human 4sU pulse-chase (`GSE72655`, `n = 204`), 5-EU metabolic chase (`GSE129431`, `n = 363` empirical total), human `ZSWIM8`-TDMD scaling, and explicit `[SEQ_AGO2_MID_BIOCHEM_MODEL]` provenance tags.
- `biochem_3p_uridylation_pct`, `biochem_3p_adenylation_pct`, `biochem_3p_nontemplated_tail_pct`, `biochem_3p_trimmed_pct`: Empirical 3'-end TUT4/7 uridylation, TENT2 adenylation, and 3'-exonucleolytic trimming stoichiometry (`%` of reads in `GSE72655`).
- `mdamb231_mirna_tpm` & `mcf7_mirna_tpm`: Baseline mature miRNA expression (`TPM`) in human TNBC `MDA-MB-231` and luminal `MCF-7` breast cancer cells (`GSE236778`).
- `tdmd_zswim8_log2fc_mdamb231`, `tdmd_zswim8_log2fc_8breast_median`, `tdmd_zswim8_log2fc_human_fibroblasts`, `is_human_zswim8_tdmd_substrate`, `tdmd_decay_acceleration_fold`, `tdmd_chimeric_trigger_genes`: Empirical mature miRNA stabilization upon *ZSWIM8* knockdown/knockout across 8 human breast cancer cell lines (`GSE236778`), 4 human fibroblast cohorts (`GSE318673`/`GSE318674`), and `SUM159` AGO2-chimeric TDMD trigger transcripts (`GSE263552`).
- `validated_targets_total` & `validated_targets_strong_functional`: Experimentally validated human target counts across `multiMiR` (`miRTarBase`, `TarBase`, `miRecords`; total `1,398,676` pairs) and Tier-1 reporter/immunoblot targets.
- `depmap_essential_targets_pancan_n` & `depmap_essential_targets_mdamb231_n`: Number of validated human targets with DepMap CRISPR `Chronos <= -0.5` essentiality in pan-cancer consensus and `MDA-MB-231` cells.
- `empirical_gse140217_transfected`, `empirical_gse140217_median_8mer_log2fc`: Flag and empirical HeLa transfection `8mer` target median $\log_2\text{FC}$ (`GSE140217`).
- `top_normal_human_organ`, `normal_organ_tau_specificity`, `tcga_cancers_upregulated_q05`, `tcga_cancers_downregulated_q05`, `tcga_cancers_cpg_silenced_q05`, `tcga_cancers_OS_hazardous_q05`, `tcga_BRCA_log2FC`, `tcga_BRCA_OS_HR`: Normal 20-organ tissue specificity (`Tau`) and 32-cancer TCGA PanCanAtlas differential expression, HM450 promoter methylation silencing, and Cox survival hazard counts.

---

## 3. `data/human_targetome_biochemistry_halflives_depmap_chembl.csv.gz`
**18,693+ rows (all validated human miRNA target genes & upstream ChIP-seq TFs) × 66 columns.**
- **Protein Identity & Physicochemistry (`UniProtKB` + `Biopython`):** `symbol`, `ensembl_gene_id`, `uniprot_acc`, `protein_name`, `length_aa`, `mass_da`, `isoelectric_point_pI`, `net_charge_ph7_4`, `gravy_hydropathy`, `instability_index_guruprasad`, `aliphatic_index`, `pest_degron_motif_count`, `n_end_rule_degron_class`, `ptm_phosphosite_count`, `ptm_ubiquitin_sumo_crosslink_count`.
- **Catalytic Enzymology:** `enzyme_ec_number`, `catalytic_reaction`, `enzyme_cofactors`, `best_enzyme_Km_uM` (parsed experimental $K_m$ in $\mu\text{M}$), `enzyme_kinetics_km_vmax`.
- **9-Lineage Human mRNA Half-Lives & 3'-UTR Decay Motifs (Physical Hours):** `mrna_half_life_hr` (48-cohort physical-hour consensus, Agarwal & Kelley 2022), `mrna_hl_mcf7_breast_hr`, `mrna_hl_hela_hr`, `mrna_hl_k562_hr`, `mrna_hl_hek293_hr`, `mrna_hl_a549_lung_hr`, `mrna_hl_hepg2_liver_hr`, `mrna_hl_h1esc_hr`, `mrna_hl_gm12878_bcell_hr`, `mrna_half_life_tier`, `utr3_length_nt`, `utr3_gc_pct`, `utr3_are_auuua_count`, `utr3_pumilio_uguanaua_count`, `utr3_m6a_drach_count`.
- **4-Lineage Primary Human Dynamic-SILAC Protein Half-Lives (Hours):** `protein_half_life_hr`, `prot_hl_human_bcells_hr`, `prot_hl_human_nk_cells_hr`, `prot_hl_human_hepatocytes_hr`, `prot_hl_human_monocytes_hr` (Mathieson et al. 2018), `protein_half_life_tier`.
- **3D Structural Proteome:** `best_pdb_id`, `best_pdb_resolution_A`, `af_mean_plddt`, `af_pct_disordered_lt50`.
- **DepMap CRISPR Essentiality & Cancer Drug Biomarkers (v3.0):** `depmap_is_common_essential`, `depmap_pancan_median_chronos`, `depmap_breast_median_chronos`, `depmap_mdamb231_chronos`, `depmap_mcf7_chronos`, `cancer_drug_biomarkers_count`, `cancer_drug_biomarkers_summary`.
- **Quantitative ChEMBL Pharmacology & Tractability:** `target_chembl_id`, `approved_drugs_count`, `approved_drugs_list`, `best_potency_IC50_Ki_Kd_nM`, `best_potency_type`, `max_pchembl_value`, `best_ligand_name`, `best_ligand_efficiency_LE`, `best_lipophilic_efficiency_LLE`, `chembl_sub100nM_compounds_n`, `clinicaltrials_gov_nct_count`, `tractability_small_molecule`, `tractability_antibody`, `tractability_protac`.

---

## 4. `data/validation_gse140217_hela_transfection_benchmarks.csv.gz` & `data/validation_gse60426_human_riboseq_te_benchmarks.csv`
- **Empirical Wet-Lab Benchmarks:** Pairwise comparisons between measured batch-normalized HeLa transfection mRNA fold-changes (`GSE140217`, converted from $\ln\text{TPM}$ via $1/\ln 2$ across 16 human miRNAs) and paired human Ribo-seq $\text{RPF}$ / $\text{RNA}$ / $\Delta\log_2\text{TE}$ changes (`GSE60426` across `HeLa`, `HEK293T`, and `U2OS`) against the coupled RK4 Virtual Cell predictions and GRCh38 `8mer` / `7mer-m8` / `7mer-A1` MRE counts.

---

## 5. Sharded Dynamic Web & CLI Payloads (`docs/data/` & `docs/api/v3/`)
- `docs/data/index_mirnas.json`: All `2,789` mature human miRNAs + global target-to-miRNA reverse index.
- `docs/data/genes_biochem.json`: Shared biochemical, turnover, DepMap CRISPR, 3D PDB/AlphaFold, and ChEMBL dictionary across all validated human target genes.
- `docs/data/shards/shard_00.json` .. `shard_63.json`: Instant top-ranked target kinetics, 32-cancer TCGA profiles, 20-organ baselines, ENCODE/ReMap ChIP-seq upstream regulators, and `SUM159` chimeric TDMD peaks.
- `docs/data/full_targets/full_00.json.gz` .. `full_63.json.gz`: **100% uncapped `1,398,676`-edge human targetome** compressed in 64 deterministic gzipped shards (stream-decompressed in browser via `DecompressionStream('gzip')` and in Python via `humanmirnomeatlas.AtlasClient.get_uncapped_targets()`).
- `docs/api/v3/index.json`, `docs/api/v3/transfection_and_riboseq_benchmarks.json`, `docs/api/v3/depmap_and_pharmacogenomics.json`, `docs/api/v3/tdmd_and_halflives.json`, `docs/api/v3/HumanMiRNomeAtlas_gene_sets.gmt`: CORS-open REST JSON & `.GMT` endpoints.
