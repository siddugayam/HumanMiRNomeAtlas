#!/usr/bin/env Rscript
suppressPackageStartupMessages({
  library(data.table)
  library(ggplot2)
  library(patchwork)
})

args_all <- commandArgs(trailingOnly = FALSE)
file_arg <- grep("^--file=", args_all, value = TRUE)
script_dir <- if (length(file_arg) > 0) dirname(normalizePath(sub("^--file=", "", file_arg[1]))) else getwd()
base_dir <- normalizePath(file.path(script_dir, ".."))
repo_data <- if (dir.exists(file.path(base_dir, "data"))) file.path(base_dir, "data") else if (dir.exists(file.path(base_dir, "repo_pkg", "data"))) file.path(base_dir, "repo_pkg", "data") else file.path(base_dir, "repo_export", "data")
fig_dir   <- file.path(base_dir, "figures")
dir.create(fig_dir, showWarnings = FALSE, recursive = TRUE)

theme_pub <- function() {
  theme_minimal(base_size = 11, base_family = "sans") +
    theme(
      plot.title       = element_text(face = "bold", size = 11.8, hjust = 0, margin = margin(b = 4)),
      plot.subtitle    = element_text(size = 9.2, color = "#475569", hjust = 0, margin = margin(b = 8)),
      axis.title       = element_text(face = "bold", size = 9.8, color = "#1e293b"),
      axis.text        = element_text(size = 8.8, color = "#334155"),
      panel.grid.minor = element_blank(),
      panel.grid.major = element_line(color = "#e2e8f0", linewidth = 0.35),
      legend.position  = "bottom",
      legend.title     = element_text(face = "bold", size = 8.8),
      legend.text      = element_text(size = 8.3),
      plot.margin      = margin(14, 30, 14, 20)
    )
}

g140 <- fread(cmd = paste("gzip -dc", shQuote(file.path(repo_data, "validation_gse140217_hela_transfection_benchmarks.csv.gz"))))
g60  <- fread(file.path(repo_data, "validation_gse60426_human_riboseq_te_benchmarks.csv"))
tgt  <- fread(cmd = paste("gzip -dc", shQuote(file.path(repo_data, "human_targetome_biochemistry_halflives_depmap_chembl.csv.gz"))))

# Panel A: GSE140217 Empirical HeLa Transfection Repression by Canonical GRCh38 Site Class
g140_sub <- g140[site_class %in% c("8mer", "7mer-m8", "7mer-A1", "Validated_CLIP", "No_Validated_Site") &
                 empirical_log2fc_mrna >= -2.2 & empirical_log2fc_mrna <= 1.2]
g140_sub[, site_class := factor(site_class,
                                levels = c("8mer", "7mer-m8", "7mer-A1", "Validated_CLIP", "No_Validated_Site"),
                                labels = c("Canonical 8mer", "Canonical 7mer-m8", "Canonical 7mer-A1", "Non-Seed CLIP", "No Validated Site"))]

p7a <- ggplot(g140_sub, aes(x = site_class, y = empirical_log2fc_mrna, fill = site_class)) +
  geom_hline(yintercept = 0, linetype = "dashed", color = "#64748b", linewidth = 0.5) +
  geom_violin(alpha = 0.32, color = NA, trim = TRUE) +
  geom_boxplot(width = 0.24, outlier.shape = NA, alpha = 0.88, color = "#0f172a") +
  coord_cartesian(ylim = c(-1.45, 0.75)) +
  scale_fill_manual(values = c("Canonical 8mer" = "#D55E00", "Canonical 7mer-m8" = "#0072B2",
                               "Canonical 7mer-A1" = "#009E73", "Non-Seed CLIP" = "#E69F00",
                               "No Validated Site" = "#94a3b8"), guide = "none") +
  labs(title = "A. Empirical HeLa miRNA-Transfection Target Repression (GSE140217)",
       subtitle = sprintf("16 transfected human miRNAs (McGeary, Lin & Bartel 2019 Science; N = %s measured pairs)",
                          format(nrow(g140), big.mark = ",")),
       x = "GRCh38 Target Site Architecture", y = "Measured HeLa mRNA log2 Fold-Change") +
  theme_pub() +
  theme(axis.text.x = element_text(angle = 16, hjust = 1))

# Panel B: Coupled RK4 Virtual Cell vs GSE140217 Empirical Remaining mRNA (%) Across Transfected miRNAs
bench_mir <- g140[is_validated_mti == TRUE & site_class %in% c("8mer", "7mer-m8", "7mer-A1") & !is.na(vc_predicted_24h_mrna_pct),
                  .(obs_med = median(empirical_mrna_remaining_pct, na.rm = TRUE),
                    pred_med = median(vc_predicted_24h_mrna_pct, na.rm = TRUE),
                    n_pairs = .N),
                  by = .(mature_mirna_id, site_class)]
r_cor <- suppressWarnings(cor(bench_mir$pred_med, bench_mir$obs_med, use = "complete.obs"))

p7b <- ggplot(bench_mir, aes(x = pred_med, y = obs_med, color = site_class, size = n_pairs)) +
  geom_smooth(aes(group = 1), method = "lm", se = TRUE, color = "#475569", fill = "#cbd5e1", alpha = 0.25, linewidth = 0.6, linetype = "dashed") +
  geom_point(alpha = 0.88) +
  scale_color_manual(values = c("8mer" = "#D55E00", "7mer-m8" = "#0072B2", "7mer-A1" = "#009E73"), name = "Seed Class") +
  scale_size_continuous(range = c(2.2, 5.6), name = "Target N") +
  labs(title = "B. Coupled RK4 Virtual Cell vs Wet-Lab HeLa Transfection Cohort Medians",
       subtitle = sprintf("Monotonic seed-affinity hierarchy across 16 human miRNAs x seed classes (Pearson r = %.2f)",
                          ifelse(is.na(r_cor), 0, r_cor)),
       x = "Virtual Cell RK4 Predicted 24 h mRNA Remaining (%)",
       y = "Empirical GSE140217 Measured HeLa mRNA Remaining (%)") +
  theme_pub()

# Panel C: Paired Human Ribo-seq vs mRNA-seq Translational Efficiency (GSE60426)
g60_clean <- g60[author_site_group %in% c("Proteomics-supported site-containing gene", "Site-containing gene", "No-site control")]
g60_clean[, site_tier := factor(author_site_group,
                                levels = c("Proteomics-supported site-containing gene", "Site-containing gene", "No-site control"),
                                labels = c("Proteomics-Supported MRE (n=196)", "Canonical MRE Targets (n=5,019)", "No-Site Controls (n=4,885)"))]
g60_sum <- g60_clean[, .(mRNA_Decay = median(log2fc_mrna_seq, na.rm = TRUE),
                         RiboSeq_RPF = median(log2fc_riboseq_rpf, na.rm = TRUE),
                         Pure_Delta_TE = median(delta_log2_te, na.rm = TRUE)),
                     by = .(site_tier)]
g60_long <- melt(g60_sum, id.vars = "site_tier", variable.name = "Modality", value.name = "Median_log2FC")
g60_long[, Modality := factor(Modality,
                              levels = c("RiboSeq_RPF", "mRNA_Decay", "Pure_Delta_TE"),
                              labels = c("Total Ribo-seq RPF", "mRNA-seq Destabilization", "Pure Translational Block (Delta TE)"))]

p7c <- ggplot(g60_long, aes(x = site_tier, y = Median_log2FC, fill = Modality)) +
  geom_hline(yintercept = 0, color = "#64748b", linewidth = 0.45) +
  geom_col(position = position_dodge(width = 0.76), width = 0.68) +
  scale_fill_manual(values = c("Total Ribo-seq RPF" = "#D55E00",
                               "mRNA-seq Destabilization" = "#0072B2",
                               "Pure Translational Block (Delta TE)" = "#7e22ce"),
                    name = "Assay Readout") +
  guides(fill = guide_legend(ncol = 2)) +
  labs(title = "C. Human Ribo-seq vs mRNA-seq Repression Partitioning (GSE60426)",
       subtitle = "Eichhorn, Guo & Bartel 2014 Mol Cell (Human HeLa & HEK293T: mRNA decay vs pure Delta TE)",
       x = "Empirical Human Target Classification", y = "Median log2 Fold-Change") +
  theme_pub() +
  theme(axis.text.x = element_text(angle = 12, hjust = 1))

# Panel D: DepMap CRISPR Chronos Essentiality (MDA-MB-231 TNBC vs Pan-Cancer Consensus)
dep_dt <- tgt[!is.na(depmap_mdamb231_chronos) & !is.na(depmap_pancan_median_chronos)]
dep_dt[, pharm_tier := fifelse(!is.na(best_potency_IC50_Ki_Kd_nM) & best_potency_IC50_Ki_Kd_nM <= 100 & depmap_mdamb231_chronos <= -0.5,
                               "Essential + ChEMBL <100 nM Ligand",
                       fifelse(depmap_mdamb231_chronos <= -0.5,
                               "MDA-MB-231 CRISPR Essential (Chronos <= -0.5)",
                       fifelse(!is.na(best_potency_IC50_Ki_Kd_nM) & best_potency_IC50_Ki_Kd_nM <= 100,
                               "Non-Essential + ChEMBL <100 nM Ligand", "Non-Essential Validated Target")))]

p7d <- ggplot(dep_dt, aes(x = depmap_pancan_median_chronos, y = depmap_mdamb231_chronos, color = pharm_tier)) +
  geom_hline(yintercept = -0.5, linetype = "dotted", color = "#dc2626", linewidth = 0.5) +
  geom_vline(xintercept = -0.5, linetype = "dotted", color = "#dc2626", linewidth = 0.5) +
  geom_point(alpha = 0.48, size = 1.2) +
  scale_color_manual(values = c("Essential + ChEMBL <100 nM Ligand" = "#D55E00",
                                "MDA-MB-231 CRISPR Essential (Chronos <= -0.5)" = "#7e22ce",
                                "Non-Essential + ChEMBL <100 nM Ligand" = "#0072B2",
                                "Non-Essential Validated Target" = "#94a3b8"),
                     name = "Vulnerability & Druggability") +
  guides(color = guide_legend(ncol = 2)) +
  labs(title = "D. DepMap CRISPR Chronos Lethality: MDA-MB-231 TNBC vs Pan-Cancer",
       subtitle = sprintf("N = %s human miRNA target genes across 1,258 DepMap screens (dotted = -0.5 essentiality)",
                          format(nrow(dep_dt), big.mark = ",")),
       x = "Pan-Cancer Median CRISPR Chronos Gene Effect",
       y = "MDA-MB-231 TNBC CRISPR Chronos Gene Effect") +
  theme_pub()

fig7 <- (p7a + p7b) / (p7c + p7d) +
  plot_annotation(
    title = "Figure 7 | Empirical Wet-Lab Transfection & Ribo-seq Validation, DepMap CRISPR Essentiality & Druggable Coupling",
    subtitle = "McGeary 2019 HeLa Transfection RNA-seq (GSE140217) + Eichhorn 2014 Human Ribo-seq (GSE60426) + Broad DepMap Chronos + ChEMBL Potency",
    theme = theme(plot.title = element_text(face = "bold", size = 13.8),
                  plot.subtitle = element_text(size = 10.2, color = "#475569"))
  )

out_png <- file.path(fig_dir, "Fig_PanMiR_7_Empirical_Transfection_Validation_and_DepMap_CRISPR_Drug_Coupling.png")
out_pdf <- file.path(fig_dir, "Fig_PanMiR_7_Empirical_Transfection_Validation_and_DepMap_CRISPR_Drug_Coupling.pdf")
ggsave(out_png, fig7, width = 17.4, height = 11.6, dpi = 300, bg = "white")
ggsave(out_pdf, fig7, width = 17.4, height = 11.6, bg = "white")
cat("[OK] Rendered Figure 7 (300-DPI PNG + Vector PDF).\n")
