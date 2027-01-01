#!/usr/bin/env python3
"""
Compiles `docs/index.html`, `docs/manifest.webmanifest`, and `docs/.nojekyll` for
HumanMiRNomeAtlas (v3.0.0) in the clean minimalist Google/Apple light workbench aesthetic
with vendored offline `3Dmol.js` + `KaTeX`, deep `#mir=...&target=...&tab=...` hash routing,
100% uncapped `1.40M`-pair gzipped targetome streaming, empirical `GSE140217`/`GSE60426` overlays,
DepMap CRISPR Chronos essentiality, and a client-side Dynamic Experimental Lab Bench.

Zero external packages required (Python >= 3.9 standard library).
"""
import json
import pathlib
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DOCS_DIR = REPO_ROOT / "docs"
sys.path.insert(0, str(SCRIPT_DIR))

from explainer_content import FORMULA_CARDS, SECTION_GUIDES, TERM_GLOSSARY


def main() -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    manifest_p = DOCS_DIR / "data" / "manifest.json"
    meta = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
    s1 = meta.get("stage1", {})
    s2 = meta.get("stage2", {})
    s3 = meta.get("stage3", {})
    s4 = meta.get("stage4", {})

    n_pre = s1.get("human_precursor_mirnas", 1861)
    n_mat = s1.get("human_mature_mirnas", 2789)
    n_edges = s1.get("validated_mirna_target_pairs", 1398676)
    n_emp_hl = s1.get("empirical_4su_5eu_mirna_halflives", 363)
    n_tdmd = s1.get("human_zswim8_tdmd_substrates", 42)
    n_mrna_hl = s4.get("empirical_human_mrna_halflives_mapped", 19005)
    n_prot_hl = s4.get("human_only_silac_protein_halflives", 7112)
    n_chembl = s2.get("targets_with_quantitative_chembl_nM_potency", 4858)
    n_depmap = s2.get("targets_with_depmap_crispr_chronos", 18000)

    (DOCS_DIR / "manifest.webmanifest").write_text(json.dumps({
        "name": "HumanMiRNomeAtlas (v3.0.0) — Dynamic miRNome Biochemical & Virtual Cell Workbench",
        "short_name": "HumanMiRNomeAtlas",
        "start_url": "./index.html",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#00709b",
        "description": "Client-side coupled RK4 Virtual Cell, dual 3Dmol.js AGO2-RISC & target viewer, uncapped 1.40M targetome, DepMap CRISPR Chronos, ChEMBL nM pharmacology, and RT-qPCR / small-RNA / ORA profiler.",
        "icons": [{
            "src": "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23111315'/%3E%3Ccircle cx='23' cy='32' r='10' fill='%23009f4d'/%3E%3Ccircle cx='41' cy='32' r='10' fill='%2300709b'/%3E%3C/svg%3E",
            "sizes": "64x64",
            "type": "image/svg+xml",
        }],
    }, indent=2), encoding="utf-8")

    glossary_json = json.dumps(TERM_GLOSSARY, ensure_ascii=False)
    formulas_json = json.dumps(FORMULA_CARDS, ensure_ascii=False)
    guides_json = json.dumps(SECTION_GUIDES, ensure_ascii=False)

    html_out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>HumanMiRNomeAtlas (v3.0.0) — Human miRNome Biochemical, 3D Structural, Turnover &amp; Coupled RK4 Virtual Cell Server</title>
<meta name="description" content="Open, login-free dynamic web server and Python package for RNA thermodynamics, AGO2-RISC dissociation kinetics, multi-cohort half-lives, ZSWIM8 TDMD, 3D AGO2/target structures, DepMap CRISPR Chronos, ChEMBL nM pharmacology, and coupled RK4 Virtual Cell simulations across all 2,789 human mature miRNAs.">
<meta property="og:title" content="HumanMiRNomeAtlas (v3.0.0) — Pan-Human miRNome Biochemical &amp; Coupled RK4 Virtual Cell Server">
<meta property="og:description" content="Dual 3Dmol.js AGO2-RISC &amp; target viewer, uncapped 1.40M targetome, GSE140217/GSE60426 transfection benchmarks, DepMap CRISPR, ChEMBL nM ligands, and client-side RT-qPCR/ORA Lab Bench.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://siddugayam.github.io/HumanMiRNomeAtlas/">
<link rel="canonical" href="https://siddugayam.github.io/HumanMiRNomeAtlas/">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23111315'/%3E%3Ccircle cx='11.5' cy='16' r='5' fill='%23009f4d'/%3E%3Ccircle cx='20.5' cy='16' r='5' fill='%2300709b'/%3E%3C/svg%3E">
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "HumanMiRNomeAtlas: Pan-Human miRNome Biochemical, Thermodynamic, Multi-Cohort Half-Life, ZSWIM8 TDMD, 3D Structural, DepMap CRISPR & Coupled RK4 Virtual Cell Package",
  "version": "3.0.0",
  "url": "https://siddugayam.github.io/HumanMiRNomeAtlas/",
  "sameAs": "https://github.com/siddugayam/HumanMiRNomeAtlas",
  "description": "Biochemical, structural, multi-omic, and kinetic database and software package covering 1,861 human precursor MIR genes, 2,789 mature hsa-miR strands, and 1,398,676 validated human miRNA-target interactions.",
  "license": "https://creativecommons.org/licenses/by/4.0/",
  "isAccessibleForFree": true,
  "creator": [
    {{"@type": "Person", "name": "Gayam Prasanna Kumar Reddy", "identifier": "https://orcid.org/0000-0001-5032-364X"}}
  ],
  "distribution": [
    {{"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": "https://siddugayam.github.io/HumanMiRNomeAtlas/api/v3/index.json"}}
  ]
}}
</script>
<link rel="stylesheet" href="vendor/katex/katex.min.css">
<script src="vendor/katex/katex.min.js"></script>
<script src="vendor/3Dmol-min.js"></script>
<style>
  :root {{
    --bg: #ffffff;
    --canvas: #f8f9fa;
    --surface: #ffffff;
    --subtle: #f3f4f6;
    --ink: #202124;
    --ink-2: #5f6368;
    --ink-3: #80868b;
    --line: #dadce0;
    --line-soft: #ebeef2;
    --accent: #00709b;
    --accent-soft: rgba(0, 112, 155, 0.08);
    --crimson: #c5221f;
    --amber: #b06000;
    --emerald: #137333;
    --purple: #6b21a8;
    --sans: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    --mono: "SF Mono", "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace;
  }}
  * {{ box-sizing: border-box; }}
  html {{ -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }}
  body {{ margin: 0; font-family: var(--sans); background: var(--bg); color: var(--ink); font-size: 13.8px; line-height: 1.52; overflow-x: hidden; }}
  .wrap {{ max-width: 1500px; margin: 0 auto; padding: 0 24px; }}

  /* Sticky Minimal Frosted Top Navigation Bar */
  .topbar {{
    position: sticky; top: 0; z-index: 40; height: 60px;
    background: rgba(255, 255, 255, 0.93);
    backdrop-filter: saturate(180%) blur(16px); -webkit-backdrop-filter: saturate(180%) blur(16px);
    border-bottom: 1px solid var(--line-soft);
  }}
  .topbar-inner {{ height: 100%; display: flex; align-items: center; justify-content: space-between; gap: 12px; }}
  .brand {{ display: flex; align-items: center; gap: 9px; font-size: 16px; font-weight: 600; letter-spacing: -0.02em; color: var(--ink); cursor: pointer; white-space: nowrap; }}
  .brand-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #009f4d; box-shadow: 11px 0 0 var(--accent); margin-right: 11px; }}
  .ver-pill {{ font-family: var(--mono); font-size: 11px; font-weight: 500; color: var(--ink-2); background: var(--subtle); padding: 1px 7px; border-radius: 999px; }}
  .nav-tabs {{ display: flex; align-items: center; gap: 4px; overflow-x: auto; scrollbar-width: none; }}
  .nav-tabs::-webkit-scrollbar {{ display: none; }}
  .nav-tab {{
    border: none; background: transparent; padding: 6px 10px; border-radius: 999px;
    font-family: var(--sans); font-size: 12.4px; font-weight: 500; color: var(--ink-2);
    cursor: pointer; white-space: nowrap; transition: background 0.15s ease, color 0.15s ease;
  }}
  .nav-tab:hover {{ background: var(--subtle); color: var(--ink); }}
  .nav-tab.active {{ background: var(--accent-soft); color: var(--accent); font-weight: 600; }}
  .top-links {{ display: flex; align-items: center; gap: 13px; font-size: 12.5px; white-space: nowrap; }}
  .top-links a {{ color: var(--ink-2); text-decoration: none; font-weight: 500; }}
  .top-links a:hover {{ color: var(--accent); }}

  /* Dedicated Public Consortium Cross-Reference Bar */
  .public-bar {{ background: #f8fafc; border-bottom: 1px solid var(--line-soft); padding: 7px 0; font-size: 11.5px; }}
  .public-bar-inner {{ display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 6px 12px; }}
  .pub-links {{ display: flex; flex-wrap: wrap; align-items: center; gap: 5px; }}
  .xref-pill {{
    display: inline-flex; align-items: center; gap: 4px; padding: 2px 9px; border-radius: 999px;
    border: 1px solid var(--line-soft); background: #ffffff; color: var(--ink-2);
    text-decoration: none; font-size: 11px; transition: all 0.12s ease; white-space: nowrap; cursor: pointer;
  }}
  .xref-pill:hover {{ border-color: var(--accent); color: var(--accent); background: var(--accent-soft); }}

  /* Google-Simple Centered Search Hero */
  .search-hero {{ padding: 24px 0 18px; text-align: center; border-bottom: 1px solid var(--line-soft); background: var(--bg); }}
  .search-shell {{ position: relative; max-width: 740px; margin: 0 auto; }}
  .search-box {{
    display: flex; align-items: center; height: 48px; padding: 0 15px 0 18px;
    background: #ffffff; border: 1px solid var(--line); border-radius: 999px;
    box-shadow: 0 1px 6px rgba(32, 33, 36, 0.08); transition: box-shadow 0.18s ease, border-color 0.18s ease;
  }}
  .search-box:focus-within {{ border-color: rgba(0, 112, 155, 0.55); box-shadow: 0 2px 14px rgba(0, 112, 155, 0.15); }}
  .search-box input {{ flex: 1; border: none; outline: none; font-size: 14.5px; font-family: var(--sans); color: var(--ink); background: transparent; }}
  .search-kbd {{ font-family: var(--mono); font-size: 11px; color: var(--ink-3); border: 1px solid var(--line); border-radius: 5px; padding: 1px 6px; margin-left: 8px; }}
  .suggest-menu {{
    position: absolute; top: 54px; left: 0; right: 0; background: #ffffff; border: 1px solid var(--line);
    border-radius: 14px; box-shadow: 0 10px 28px rgba(32, 33, 36, 0.14); text-align: left; padding: 6px; z-index: 50; display: none;
  }}
  .suggest-menu.open {{ display: block; }}
  .sug-row {{ display: flex; justify-content: space-between; align-items: center; padding: 8px 12px; border-radius: 8px; cursor: pointer; font-size: 13px; }}
  .sug-row:hover {{ background: var(--canvas); }}
  .sug-cat {{ font-family: var(--mono); font-size: 10.5px; color: var(--ink-3); }}
  .quick-row {{ display: flex; justify-content: center; align-items: center; flex-wrap: wrap; gap: 7px; margin-top: 12px; }}
  .chip {{
    border: 1px solid var(--line-soft); background: var(--canvas); color: var(--ink-2);
    font-size: 12px; padding: 5px 11px; border-radius: 999px; cursor: pointer; transition: all 0.14s ease;
  }}
  .chip:hover, .chip.active {{ border-color: var(--accent); color: var(--accent); background: #ffffff; font-weight: 600; }}
  .stat-ribbon {{ margin-top: 11px; display: flex; justify-content: center; flex-wrap: wrap; gap: 18px; font-size: 12px; color: var(--ink-3); }}
  .stat-ribbon strong {{ color: var(--ink-2); font-weight: 600; }}

  /* Workspace & 2-Column Responsive Layout (Zero 1280px Overflow) */
  main.workspace {{ background: var(--canvas); min-height: calc(100vh - 220px); padding: 22px 0 48px; }}
  .explorer-grid {{ display: grid; grid-template-columns: 300px minmax(0, 1fr); gap: 18px; align-items: start; }}
  .explorer-grid > * {{ min-width: 0; max-width: 100%; }}
  @media (max-width: 1060px) {{ .explorer-grid {{ grid-template-columns: 1fr; }} }}

  .card {{
    background: var(--surface); border: 1px solid var(--line-soft); border-radius: 14px;
    padding: 18px 20px; box-shadow: 0 1px 3px rgba(32, 33, 36, 0.03); margin-bottom: 16px; min-width: 0;
  }}
  .card-head {{ display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 12px; }}
  .card-head h2, .card-head h3 {{ margin: 0; font-size: 15.5px; font-weight: 600; letter-spacing: -0.015em; }}
  .meta-note {{ font-size: 12px; color: var(--ink-3); }}

  /* Left Directory Sidebar */
  .dir-card {{ position: sticky; top: 72px; padding: 14px; }}
  .dir-input {{ width: 100%; height: 34px; padding: 0 10px; border: 1px solid var(--line); border-radius: 8px; font-size: 12.5px; margin-bottom: 8px; }}
  .mir-list {{ max-height: 570px; overflow-y: auto; border: 1px solid var(--line-soft); border-radius: 9px; background: #fff; }}
  .mir-item {{ padding: 8px 10px; border-bottom: 1px solid var(--line-soft); cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 12.5px; }}
  .mir-item:hover {{ background: #f8fafd; }}
  .mir-item.sel {{ background: var(--accent-soft); border-left: 3px solid var(--accent); font-weight: 600; }}

  /* Metric Tiles, Controls, Segmented Buttons & Guides */
  .metrics-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(142px, 1fr)); gap: 9px; margin-bottom: 12px; }}
  .m-tile {{ background: var(--canvas); border: 1px solid var(--line-soft); border-radius: 10px; padding: 9px 11px; min-width: 0; }}
  .m-lbl {{ font-size: 11px; color: var(--ink-3); display: block; margin-bottom: 2px; }}
  .m-val {{ font-size: 15px; font-weight: 600; color: var(--ink); font-variant-numeric: tabular-nums; overflow-wrap: anywhere; }}
  .m-sub {{ font-size: 11px; color: var(--ink-2); margin-top: 2px; }}

  .seg-group {{ display: inline-flex; flex-wrap: wrap; gap: 2px; background: #e9ecef; padding: 3px; border-radius: 9px; }}
  .seg-btn {{ border: none; background: transparent; padding: 6px 13px; border-radius: 7px; font-family: var(--sans); font-size: 12.5px; font-weight: 500; color: var(--ink-2); cursor: pointer; }}
  .seg-btn.active {{ background: #ffffff; color: var(--ink); font-weight: 600; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}

  .guide-btn, .btn-subtle, .btn-primary {{
    display: inline-flex; align-items: center; gap: 5px; height: 32px; padding: 0 12px;
    border-radius: 8px; font-size: 12px; font-weight: 600; cursor: pointer; transition: all 0.14s ease; white-space: nowrap;
  }}
  .guide-btn, .btn-subtle {{ border: 1px solid var(--line); background: #ffffff; color: var(--ink-2); }}
  .guide-btn:hover, .btn-subtle:hover {{ border-color: var(--accent); color: var(--accent); }}
  .btn-primary {{ border: 1px solid var(--accent); background: var(--accent); color: #ffffff; }}
  .btn-primary:hover {{ opacity: 0.92; }}

  .controls {{ display: flex; flex-wrap: wrap; gap: 9px; align-items: center; margin-bottom: 11px; }}
  select, input[type="text"].ctrl-input {{
    height: 34px; padding: 0 10px; border: 1px solid var(--line); border-radius: 8px;
    font-size: 12.5px; font-family: var(--sans); color: var(--ink); background: #ffffff; max-width: 100%;
  }}
  .dyn-ctrl-strip {{
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px 14px; padding: 8px 12px;
    margin-bottom: 11px; background: #f8fafd; border: 1px solid rgba(0, 112, 155, 0.16); border-radius: 9px; font-size: 12px; color: var(--ink-2);
  }}
  .dyn-ctrl-strip label {{ display: inline-flex; align-items: center; gap: 6px; font-weight: 500; }}
  .dyn-range {{ width: 110px; accent-color: var(--accent); cursor: pointer; }}
  .dyn-val-pill {{ display: inline-block; min-width: 44px; text-align: center; padding: 1px 7px; border-radius: 999px; background: #fff; border: 1px solid var(--line); font-family: var(--mono); font-size: 11px; font-weight: 700; color: var(--accent); }}

  .seq-box {{
    font-family: var(--mono); background: #111827; color: #e2e8f0; padding: 10px 14px;
    border-radius: 9px; font-size: 12.5px; letter-spacing: 0.03em; margin: 8px 0 12px;
    overflow-x: auto; white-space: pre; max-width: 100%;
  }}
  .seed-hl {{ background: #f59e0b; color: #111827; font-weight: 800; padding: 1px 3px; border-radius: 3px; }}
  .guide-hl {{ background: #38bdf8; color: #111827; font-weight: 800; padding: 0 2px; border-radius: 2px; }}

  .table-guide {{
    display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 14px;
    padding: 8px 12px; margin-bottom: 10px; background: var(--canvas); border: 1px solid var(--line-soft);
    border-left: 3px solid var(--accent); border-radius: 8px; font-size: 12px; color: var(--ink-2);
  }}
  .table-wrap {{ overflow-x: auto; max-height: 580px; overflow-y: auto; border: 1px solid var(--line-soft); border-radius: 10px; max-width: 100%; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 12.5px; font-variant-numeric: tabular-nums; }}
  th, td {{ padding: 8px 11px; border-bottom: 1px solid var(--line-soft); text-align: left; vertical-align: top; }}
  th {{ background: #fafafa; position: sticky; top: 0; z-index: 2; font-size: 11.3px; font-weight: 600; color: var(--ink-2); border-bottom: 1px solid var(--line); white-space: nowrap; }}
  th.sortable {{ cursor: pointer; user-select: none; }}
  th.sortable:hover {{ background: #f1f3f5; color: var(--ink); }}
  th.sortable::after {{ content: " ↕"; font-size: 10px; color: #bdc1c6; font-weight: 400; }}
  th.sortable.sort-asc {{ color: var(--accent); }}
  th.sortable.sort-asc::after {{ content: " ▲"; color: var(--accent); }}
  th.sortable.sort-desc {{ color: var(--accent); }}
  th.sortable.sort-desc::after {{ content: " ▼"; color: var(--accent); }}
  tbody tr:hover td {{ background: #f8fafd; }}
  code {{ font-family: var(--mono); font-size: 11.8px; }}

  .tag {{ display: inline-flex; align-items: center; gap: 4px; font-size: 11px; font-weight: 600; padding: 2px 7px; border-radius: 999px; background: var(--subtle); color: var(--ink); white-space: nowrap; }}
  .tag-blue {{ background: rgba(0,112,155,0.10); color: var(--accent); }}
  .tag-green {{ background: rgba(19,115,51,0.11); color: var(--emerald); }}
  .tag-red {{ background: rgba(197,34,31,0.11); color: var(--crimson); }}
  .tag-amber {{ background: rgba(176,96,0,0.12); color: var(--amber); }}
  .tag-purple {{ background: rgba(107,33,168,0.10); color: var(--purple); }}

  /* Dual 3Dmol.js WebGL Structural Stage */
  .dual-3d-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  @media (max-width: 1020px) {{ .dual-3d-grid {{ grid-template-columns: 1fr; }} }}
  .mol3d-stage {{
    position: relative; width: 100%; height: 430px; background: #0f172a;
    border-radius: 11px; border: 1px solid #1e293b; overflow: hidden;
  }}
  .mol3d-overlay {{
    position: absolute; bottom: 10px; left: 10px; right: 10px; z-index: 5;
    background: rgba(15, 23, 42, 0.84); color: #e2e8f0; padding: 7px 11px;
    border-radius: 8px; font-size: 11.5px; pointer-events: none;
  }}

  /* Dynamic Lab Bench & Equation Cards */
  textarea.batch-area {{
    width: 100%; min-height: 118px; padding: 10px 12px; border: 1px solid var(--line);
    border-radius: 10px; font-size: 12.2px; font-family: var(--mono); color: var(--ink); background: #ffffff;
  }}
  .enrichr-row {{
    position: relative; min-height: 29px; background: #f3f5f8; border-radius: 6px;
    overflow: hidden; display: flex; align-items: center; justify-content: space-between;
    padding: 4px 10px; font-size: 12px; margin-bottom: 5px;
  }}
  .enrichr-fill {{ position: absolute; left: 0; top: 0; bottom: 0; background: rgba(0, 112, 155, 0.16); z-index: 0; }}
  .enrichr-lbl, .enrichr-val {{ position: relative; z-index: 1; }}

  .eq-grid {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 15px; }}
  @media (max-width: 980px) {{ .eq-grid {{ grid-template-columns: 1fr; }} }}
  .eq-card {{ background: #ffffff; border: 1px solid var(--line-soft); border-radius: 12px; padding: 16px 18px; display: flex; flex-direction: column; gap: 10px; }}
  .eq-math-box {{ background: var(--canvas); border-radius: 9px; padding: 13px 10px; overflow-x: auto; text-align: center; min-height: 56px; }}
  .eq-vars {{ padding: 8px 10px; background: #fafbfc; border: 1px solid var(--line-soft); border-radius: 8px; font-size: 11.5px; }}

  /* Dotted Interactive KaTeX Popovers & Slide-Over Drawer */
  [data-term] {{ border-bottom: 1px dotted rgba(95, 99, 104, 0.6); cursor: help; }}
  [data-term]:hover {{ color: var(--accent); border-bottom-color: var(--accent); }}
  .popover {{
    position: fixed; z-index: 9999; width: 410px; max-width: calc(100vw - 24px);
    background: #ffffff; color: var(--ink); border: 1px solid var(--line); border-radius: 13px;
    padding: 13px 15px; box-shadow: 0 12px 32px rgba(32, 33, 36, 0.18); display: none;
  }}
  .popover.visible {{ display: block; }}
  .pop-math {{ background: var(--canvas); border: 1px solid var(--line-soft); border-radius: 8px; padding: 8px; margin: 7px 0; overflow-x: auto; text-align: center; }}

  #dyn-plot-tip {{
    position: fixed; z-index: 9999; pointer-events: none; background: rgba(15, 20, 28, 0.95);
    color: #f8fafc; border: 1px solid rgba(148, 163, 184, 0.3); border-radius: 8px;
    padding: 7px 10px; font-size: 11.5px; line-height: 1.45; display: none;
  }}

  .drawer-backdrop {{ position: fixed; inset: 0; background: rgba(32, 33, 36, 0.25); z-index: 90; display: none; }}
  .drawer-backdrop.open {{ display: block; }}
  .drawer {{
    position: fixed; top: 0; right: 0; bottom: 0; width: 440px; max-width: 92vw;
    background: #ffffff; border-left: 1px solid var(--line); box-shadow: -8px 0 28px rgba(32, 33, 36, 0.12);
    z-index: 95; padding: 22px; overflow-y: auto; transform: translateX(100%); transition: transform 0.2s ease;
  }}
  .drawer.open {{ transform: translateX(0); }}

  .hedge-banner {{
    background: #fffbeb; border: 1px solid #fde68a; border-left: 4px solid var(--amber);
    border-radius: 8px; padding: 9px 13px; font-size: 12px; color: #78350f; margin-top: 10px;
  }}
  footer {{ border-top: 1px solid var(--line-soft); background: #ffffff; padding: 22px 0; color: var(--ink-3); font-size: 12px; }}
</style>
</head>
<body>

<header class="topbar">
  <div class="wrap topbar-inner">
    <div class="brand" id="brandHome" title="Reset to flagship hsa-miR-130a-3p -> TGFBR1">
      <span class="brand-dot"></span>
      <span>HumanMiRNomeAtlas</span>
      <span class="ver-pill">v3.0.0</span>
    </div>
    <nav class="nav-tabs" id="topNavTabs">
      <button class="nav-tab active" data-tab="vc">Virtual Cell</button>
      <button class="nav-tab" data-tab="struct3d">3D Structures</button>
      <button class="nav-tab" data-tab="targets">Targetome &amp; Drugs</button>
      <button class="nav-tab" data-tab="rna">RNA &amp; TDMD</button>
      <button class="nav-tab" data-tab="tcga">TCGA &amp; Regulome</button>
      <button class="nav-tab" data-tab="bench">Lab Bench</button>
      <button class="nav-tab" data-tab="eq">Equations &amp; API</button>
    </nav>
    <div class="top-links">
      <a href="manual.html" target="_blank" rel="noopener">Manual</a>
      <a href="api/v3/index.json" target="_blank" rel="noopener">API v3</a>
      <a href="https://github.com/siddugayam/HumanMiRNomeAtlas" target="_blank" rel="noopener">GitHub</a>
    </div>
  </div>
</header>

<div class="public-bar">
  <div class="wrap public-bar-inner">
    <div id="pubActiveLabel" style="font-weight:600; color:var(--ink-2);">Initializing human miRNome index...</div>
    <div class="pub-links" id="pubXrefBar"></div>
  </div>
</div>

<section class="search-hero">
  <div class="wrap">
    <div class="search-shell">
      <div class="search-box">
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#80868b" stroke-width="2" style="margin-right:10px;flex-shrink:0;"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
        <input type="text" id="omniSearch" placeholder="Search any human miRNA (hsa-miR-130a-3p, miR-155), seed (AGUGCAA), target protein (TGFBR1, SMAD4, PTEN, MYC), or chr..." autocomplete="off">
        <span class="search-kbd">&#8984;K</span>
      </div>
      <div class="suggest-menu" id="suggestMenu"></div>
    </div>

    <div class="quick-row">
      <button class="chip" data-preset="hsa-miR-130a-3p|TGFBR1|vc">hsa-miR-130a-3p &rarr; TGFBR1 (0.14 nM)</button>
      <button class="chip" data-preset="hsa-miR-155-5p|USP8|vc">hsa-miR-155-5p &rarr; USP8 (HeLa + Ribo-seq)</button>
      <button class="chip" data-preset="hsa-miR-7-5p||rna">hsa-miR-7-5p (ZSWIM8 TDMD / LINC00632)</button>
      <button class="chip" data-preset="hsa-let-7a-5p|KRAS|vc">hsa-let-7a-5p &rarr; KRAS</button>
      <button class="chip" data-preset="hsa-miR-130a-3p|TGFBR1|struct3d">3D AGO2-RISC (4W5N) + Target</button>
      <button class="chip" data-preset="||bench">Upload RT-qPCR / ORA Lab Bench</button>
      <button class="chip" data-preset="||eq">KaTeX Equations &amp; REST API v3 &rarr;</button>
    </div>

    <div class="stat-ribbon">
      <span data-term="kpi_mirnas"><strong>{n_pre:,} / {n_mat:,}</strong> folded precursors / mature miRNAs</span>
      <span data-term="kpi_ago2_kd"><strong>{n_edges:,}</strong> uncapped AGO2-RBNS kinetic pairs</span>
      <span data-term="kpi_tdmd"><strong>{n_emp_hl}</strong> 4sU/5-EU t<sub>1/2</sub> + <strong>{n_tdmd}</strong> ZSWIM8 TDMD</span>
      <span data-term="kpi_halflives"><strong>{n_mrna_hl:,} / {n_prot_hl:,}</strong> human mRNA / SILAC protein t<sub>1/2</sub></span>
      <span data-term="kpi_transfection"><strong>16 miRs + 4 Ribo-seq</strong> wet-lab benchmarks</span>
      <span data-term="kpi_depmap"><strong>{n_depmap:,}</strong> DepMap CRISPR Chronos</span>
      <span data-term="kpi_chembl"><strong>{n_chembl:,}</strong> ChEMBL nM targets</span>
    </div>

    <div class="stat-ribbon" style="margin-top:6px;font-size:11.5px;gap:14px;">
      <span><strong>Open Licence:</strong> <a href="https://github.com/siddugayam/HumanMiRNomeAtlas/blob/main/LICENSE" target="_blank" rel="noopener" style="color:var(--accent);text-decoration:none;font-weight:600;">MIT (Package)</a> &middot; <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener" style="color:var(--accent);text-decoration:none;font-weight:600;">CC BY 4.0 (Data)</a></span>
      <span>Zero Login &middot; 100% Client-Side Computation</span>
      <span><a href="examples/humanmirnome_webservice_client.py" download style="color:var(--accent);text-decoration:none;font-weight:600;">&#8681; Python REST Client (<code>.py</code>)</a></span>
      <span><a href="examples/sample_mdamb231_qpcr_ifa.tsv" download style="color:var(--accent);text-decoration:none;font-weight:600;">&#8681; Sample <code>qPCR_IFA.tsv</code></a> &middot; <a href="examples/sample_smallrna_rpm.tsv" download style="color:var(--accent);text-decoration:none;font-weight:600;">Sample <code>smallRNA.tsv</code></a></span>
      <span><a href="manual.html" target="_blank" rel="noopener" style="color:var(--emerald);text-decoration:none;font-weight:600;">Reference Manual &amp; CLI Guide &rarr;</a></span>
    </div>
  </div>
</section>

<main class="workspace">
  <div class="wrap">
    <div class="explorer-grid" id="mainGrid">
      <!-- LEFT DIRECTORY SIDEBAR -->
      <aside class="card dir-card" id="dirSidebar">
        <input type="text" class="dir-input" id="dirFilterInput" placeholder="Filter 2,789 miRNAs or targets...">
        <div style="display:flex;flex-wrap:wrap;gap:4px;margin-bottom:8px;" id="dirPills">
          <button class="chip active" data-flt="all" style="padding:3px 8px;font-size:11px;">All ({n_mat:,})</button>
          <button class="chip" data-flt="gse140" style="padding:3px 8px;font-size:11px;">Wet-Lab (16)</button>
          <button class="chip" data-flt="tdmd" style="padding:3px 8px;font-size:11px;">TDMD ({n_tdmd})</button>
          <button class="chip" data-flt="emp_hl" style="padding:3px 8px;font-size:11px;">4sU/5-EU ({n_emp_hl})</button>
          <button class="chip" data-flt="mda" style="padding:3px 8px;font-size:11px;">MDA-MB-231</button>
          <button class="chip" data-flt="tcga" style="padding:3px 8px;font-size:11px;">TCGA (743)</button>
          <button class="chip" data-flt="haz" style="padding:3px 8px;font-size:11px;">OS Hazard</button>
        </div>
        <div class="meta-note" id="dirCount" style="margin-bottom:6px;">Loading...</div>
        <div class="mir-list" id="mirList"></div>
      </aside>

      <!-- RIGHT WORKBENCH CONTENT -->
      <div id="contentCol">
        <div class="card" id="mirSummaryCard"></div>

        <!-- TAB 1: COUPLED RK4 VIRTUAL CELL -->
        <section id="panel_vc" class="tab-panel">
          <div class="card">
            <div class="card-head">
              <div>
                <h2>Coupled 4th-Order Runge-Kutta (RK4) Biochemical Virtual Cell (0–96 h)</h2>
                <div class="meta-note">Langmuir AGO2-RISC occupancy &theta;(t) + ZSWIM8 TDMD + CCR4-NOT deadenylation + 43S block + Empirical GSE140217/GSE60426 Wet-Lab Overlay</div>
              </div>
              <div style="display:flex;gap:7px;">
                <button class="btn-subtle" id="btnExportRk4Csv">&#8681; Trajectory CSV</button>
                <button class="guide-btn" data-guide="vc">&#9432; How this works</button>
              </div>
            </div>

            <div class="controls">
              <select id="vcViewMode">
                <option value="single">Single-Target Coupled Trajectory (mRNA + Protein + &theta; + RISC)</option>
                <option value="fleet">10-Target Fleet Protein Synchrony Overlay</option>
              </select>
              <select id="vcTargetSel" style="min-width:250px;font-weight:600;"></select>
              <select id="vcContextSel">
                <option value="breast">Breast Cancer (MCF-7 4sU mRNA + MDA-MB-231 TDMD)</option>
                <option value="consensus">Pan-Human Consensus (48-Cohort mRNA + Primary SILAC)</option>
                <option value="hela">Cervical Carcinoma (HeLa Metabolic mRNA — GSE140217 Match)</option>
                <option value="k562">Myeloid / Leukemia (K562 4sU mRNA + Monocyte SILAC)</option>
                <option value="hek293">Embryonic Kidney (HEK293 4sU mRNA)</option>
                <option value="a549">Lung Adenocarcinoma (A549 4sU mRNA)</option>
                <option value="hep">Liver / Hepatocellular (HepG2 mRNA + Primary Hepatocyte SILAC)</option>
                <option value="lymph">Lymphoid (GM12878 4sU mRNA + Primary B-Cell SILAC)</option>
                <option value="esc">Embryonic Stem Cell (H1-ESC mRNA + ESC 5-EU miRNA)</option>
              </select>
              <select id="vcModeSel">
                <option value="mimic10">10.0 &mu;M Mimic (450 pM RISC)</option>
                <option value="mimic5">5.0 &mu;M Mimic (260 pM RISC)</option>
                <option value="mimic2p5" selected>2.5 &mu;M Physiological Mimic (150 pM RISC)</option>
                <option value="tumor4x">4x Endogenous Tumor Overexpression (95 pM)</option>
                <option value="antagomir90">90% LNA-AntagomiR Therapeutic Rescue</option>
                <option value="custom">Custom [AGO2:miRNA] pM Slider</option>
              </select>
              <select id="vcTdmdSel">
                <option value="wt">Endogenous Human ZSWIM8 TDMD Active</option>
                <option value="z8ko">ZSWIM8-KO / TDMD Ablated</option>
                <option value="trig2p5">High Chimeric TDMD Trigger (2.5x Faster Decay)</option>
              </select>
            </div>

            <div class="dyn-ctrl-strip">
              <label>Active [AGO2:miRNA]<sub>0</sub>:
                <input type="range" class="dyn-range" id="vcRiscSlider" min="15" max="600" step="15" value="150">
                <span class="dyn-val-pill" id="vcRiscVal">150 pM</span>
              </label>
              <label>Competing ceRNA Sponge Pool (<i>C</i><sub>sponge</sub>):
                <input type="range" class="dyn-range" id="vcSpongeSlider" min="0" max="5" step="0.25" value="0.5">
                <span class="dyn-val-pill" id="vcSpongeVal">0.50x</span>
              </label>
              <span id="vcWetlabBadge" style="margin-left:auto;"></span>
            </div>

            <div class="metrics-grid" id="vcMetricTiles"></div>
            <div style="position:relative;">
              <canvas id="vcCanvas" width="1060" height="390" style="width:100%;height:390px;border:1px solid var(--line-soft);border-radius:10px;background:#ffffff;cursor:crosshair;"></canvas>
            </div>
            <div id="vcSnapshotRow" style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;"></div>
            <div class="hedge-banner">
              <strong>Kinetic &amp; Wet-Lab Boundary:</strong> Coupled <code>RK4</code> predictions separate rapid cytoplasmic mRNA deadenylation (<code>12–24 h</code> RT-qPCR window) from slow-turnover polypeptide persistence (<code>38–72 h</code> immunoblot/IFA and <code>MTT</code> viability window). Gold diamonds mark measured human <code>GSE140217</code> HeLa transfection fold-changes where empirically profiled.
            </div>
          </div>
        </section>

        <!-- TAB 2: DUAL 3DMOL.JS WEBGL STRUCTURAL WORKBENCH -->
        <section id="panel_struct3d" class="tab-panel" style="display:none;">
          <div class="card">
            <div class="card-head">
              <div>
                <h2>Dual 3D Biomolecular Structure Workbench — Human AGO2-RISC Ternary Complex &amp; Target Proteome</h2>
                <div class="meta-note">Client-side WebGL rendering powered offline by vendored <code>3Dmol.js</code> (RCSB PDB mmCIF &amp; AlphaFold DB v6 per-residue pLDDT)</div>
              </div>
              <button class="guide-btn" data-guide="struct3d">&#9432; How this works</button>
            </div>

            <div class="dual-3d-grid">
              <!-- LEFT 3D VIEWER: HUMAN AGO2-MIRNA-TARGET TERNARY COMPLEX -->
              <div style="border:1px solid var(--line-soft);border-radius:12px;padding:13px;background:var(--canvas);">
                <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:9px;">
                  <strong>A. Human AGO2–Guide–Target Ternary Complex</strong>
                  <select id="ago2PdbSel" style="height:30px;font-size:12px;font-weight:600;">
                    <option value="4W5N">RCSB PDB: 4W5N (Seed-Paired Human AGO2, 2.89 &Aring;)</option>
                    <option value="6MDZ">RCSB PDB: 6MDZ (3'-Supplementary / TDMD AGO2, 3.40 &Aring;)</option>
                  </select>
                </div>
                <div style="display:flex;flex-wrap:wrap;gap:5px;margin-bottom:8px;">
                  <button class="btn-subtle" id="btnAgoFull" style="height:27px;font-size:11.5px;">Full Complex</button>
                  <button class="btn-subtle" id="btnAgoSeed" style="height:27px;font-size:11.5px;">Zoom Seed Duplex (nt 2–8)</button>
                  <button class="btn-subtle" id="btnAgoMid" style="height:27px;font-size:11.5px;">MID 5'-PO<sub>4</sub> Pocket</button>
                  <button class="btn-subtle" id="btnAgoSpin" style="height:27px;font-size:11.5px;">Spin 360&deg;</button>
                </div>
                <div class="mol3d-stage" id="viewerAgo2">
                  <div class="mol3d-overlay" id="ago2OverlayText">Click tab or controls to load Human AGO2 ternary structure...</div>
                </div>
              </div>

              <!-- RIGHT 3D VIEWER: TARGET PROTEIN EXPERIMENTAL PDB OR ALPHAFOLD V6 -->
              <div style="border:1px solid var(--line-soft);border-radius:12px;padding:13px;background:var(--canvas);">
                <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:9px;">
                  <strong>B. Target Protein 3D Structure &amp; Ligand Pocket</strong>
                  <div style="display:flex;gap:6px;flex-wrap:wrap;">
                    <select id="molTargetSel" style="height:30px;font-size:12px;font-weight:600;max-width:190px;"></select>
                    <select id="molSourceSel" style="height:30px;font-size:12px;">
                      <option value="af">AlphaFold DB v6 (Full-Length pLDDT)</option>
                      <option value="pdb">Experimental RCSB PDB + Ligands</option>
                    </select>
                  </div>
                </div>
                <div style="display:flex;flex-wrap:wrap;gap:5px;margin-bottom:8px;">
                  <button class="btn-subtle" id="btnTgtReset" style="height:27px;font-size:11.5px;">Reset View</button>
                  <button class="btn-subtle" id="btnTgtSurface" style="height:27px;font-size:11.5px;">Toggle Pocket Surface</button>
                  <button class="btn-subtle" id="btnTgtSpin" style="height:27px;font-size:11.5px;">Spin 360&deg;</button>
                  <input type="text" class="ctrl-input" id="customGene3d" placeholder="Any HGNC gene (e.g. TGFBR1)..." style="height:27px;width:175px;font-size:11.5px;">
                </div>
                <div class="mol3d-stage" id="viewerTarget">
                  <div class="mol3d-overlay" id="targetOverlayText">Select any validated target to render 3D structure...</div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- TAB 3: UNCAPPED TARGETOME, DEPMAP CRISPR & CHEMBL PHARMACOLOGY -->
        <section id="panel_targets" class="tab-panel" style="display:none;">
          <div class="card">
            <div class="card-head">
              <div>
                <h2>Validated Human Targetome, DepMap CRISPR Chronos Essentiality, Enzymology &amp; ChEMBL nM Pharmacology</h2>
                <div class="meta-note" id="targetCountNote">Biochemically ranked primary targets loaded; click Load Complete Uncapped Targetome for 100% of validated pairs.</div>
              </div>
              <div style="display:flex;gap:7px;flex-wrap:wrap;">
                <button class="btn-primary" id="btnLoadUncapped">Load Complete Uncapped Targetome</button>
                <button class="guide-btn" data-guide="targets">&#9432; How this works</button>
              </div>
            </div>

            <div class="controls">
              <input type="text" class="ctrl-input" id="tgtSearchBox" placeholder="Search target symbol, EC number, drug, or ligand (e.g. TGFBR1, SMAD4, kinase, galunisertib)..." style="width:340px;">
              <div id="tgtSubPills" style="display:flex;flex-wrap:wrap;gap:5px;"></div>
            </div>
            <div class="table-guide">
              <span>Click any column header (<code>↕</code>) to sort ascending/descending. Click <strong>RK4</strong> to simulate kinetics or <strong>3D</strong> to inspect structure.</span>
              <span id="tgtPageControls"></span>
            </div>
            <div class="table-wrap" id="targetsTableWrap"></div>
          </div>
        </section>

        <!-- TAB 4: RNA THERMODYNAMICS, MULTI-COHORT HALF-LIVES & ZSWIM8 TDMD -->
        <section id="panel_rna" class="tab-panel" style="display:none;">
          <div class="card" id="rnaContentCard"></div>
        </section>

        <!-- TAB 5: 32 TCGA CANCERS, 20 NORMAL ORGANS & CHIP-SEQ REGULOME -->
        <section id="panel_tcga" class="tab-panel" style="display:none;">
          <div class="card" id="tcgaContentCard"></div>
        </section>

        <!-- TAB 6: CLIENT-SIDE DYNAMIC EXPERIMENTAL LAB BENCH -->
        <section id="panel_bench" class="tab-panel" style="display:none;">
          <div class="card">
            <div class="card-head">
              <div>
                <h2>Dynamic Experimental Lab Bench — Client-Side RT-qPCR / WB Profiler, Small-RNA Scorer &amp; Hypergeometric ORA</h2>
                <div class="meta-note">100% browser-local execution (zero server uploads) &bull; Same exact mathematical engine as <code>humanmirnome-profiler</code></div>
              </div>
              <button class="guide-btn" data-guide="bench">&#9432; How this works</button>
            </div>

            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:14px;">
              <div class="seg-group" id="benchModeGroup">
                <button class="seg-btn active" data-bmode="qpcr">1. RT-qPCR &amp; Protein Lag Concordance</button>
                <button class="seg-btn" data-bmode="smallrna">2. Small-RNA 5p:3p &amp; ZSWIM8 TDMD Scorer</button>
                <button class="seg-btn" data-bmode="ora">3. Exact Hypergeometric Targetome ORA (BH-FDR)</button>
              </div>
              <div style="display:flex;gap:7px;flex-wrap:wrap;">
                <label class="btn-subtle" style="cursor:pointer;">
                  &#128194; Upload .TSV / .CSV / .TXT
                  <input type="file" id="benchFileInput" accept=".tsv,.csv,.txt" style="display:none;">
                </label>
                <button class="btn-subtle" id="btnLoadSampleBench">Load Sample Dataset</button>
                <button class="btn-primary" id="btnRunBench">&#9654; Run Dynamic Analysis</button>
              </div>
            </div>

            <div class="controls" id="benchQpcrControls">
              <label style="font-size:12.5px;font-weight:600;">Perturbed miRNA:
                <input type="text" class="ctrl-input" id="benchMirInput" value="hsa-miR-130a-3p" style="width:170px;font-family:var(--mono);">
              </label>
              <label style="font-size:12.5px;font-weight:600;">Lineage:
                <select id="benchCtxSel">
                  <option value="breast" selected>Breast Cancer (MCF-7 / MDA-MB-231)</option>
                  <option value="hela">HeLa Cervical</option>
                  <option value="consensus">Pan-Human Consensus</option>
                </select>
              </label>
              <label style="font-size:12.5px;font-weight:600;">Dose:
                <select id="benchDoseSel">
                  <option value="mimic10">10.0 &mu;M Mimic (450 pM RISC)</option>
                  <option value="mimic5">5.0 &mu;M Mimic (260 pM RISC)</option>
                  <option value="mimic2p5" selected>2.5 &mu;M Mimic (150 pM RISC)</option>
                </select>
              </label>
            </div>

            <textarea class="batch-area" id="benchTextarea" spellcheck="false"></textarea>
            <div id="benchOutput" style="margin-top:14px;"></div>
          </div>
        </section>

        <!-- TAB 7: KATEX EQUATIONS, REST API V3 & ATLAS FIGURES -->
        <section id="panel_eq" class="tab-panel" style="display:none;">
          <div class="card">
            <div class="card-head">
              <h2>Biophysical, Thermodynamic &amp; Kinetic Equations (KaTeX)</h2>
              <span class="meta-note">Hover any dotted metric across the server for live inline equation popovers</span>
            </div>
            <div class="eq-grid" id="eqGalleryGrid"></div>
          </div>

          <div class="card">
            <div class="card-head">
              <h2>CORS-Open REST JSON &amp; .GMT Web Services (API v3) &amp; Python CLI Package</h2>
              <a class="btn-subtle" href="examples/humanmirnome_webservice_client.py" download>&#8681; Download Python Client</a>
            </div>
            <div class="table-wrap">
              <table>
                <thead><tr><th>Endpoint</th><th>Format</th><th>Contents</th><th>Live Link</th></tr></thead>
                <tbody>
                  <tr><td><code>api/v3/index.json</code></td><td>JSON</td><td>Service directory, counts, and schema manifest</td><td><a href="api/v3/index.json" target="_blank">Open JSON</a></td></tr>
                  <tr><td><code>api/v3/transfection_and_riboseq_benchmarks.json</code></td><td>JSON</td><td>GSE140217 (16 human miRs in HeLa) &amp; GSE60426 (Ribo-seq &Delta;TE)</td><td><a href="api/v3/transfection_and_riboseq_benchmarks.json" target="_blank">Open JSON</a></td></tr>
                  <tr><td><code>api/v3/depmap_and_pharmacogenomics.json</code></td><td>JSON</td><td>Broad DepMap CRISPR Chronos &amp; Cancer Drug Response Biomarkers</td><td><a href="api/v3/depmap_and_pharmacogenomics.json" target="_blank">Open JSON</a></td></tr>
                  <tr><td><code>api/v3/tdmd_and_halflives.json</code></td><td>JSON</td><td>42 Human ZSWIM8 TDMD substrates &amp; 4sU/5-EU turnover summary</td><td><a href="api/v3/tdmd_and_halflives.json" target="_blank">Open JSON</a></td></tr>
                  <tr><td><code>api/v3/HumanMiRNomeAtlas_gene_sets.gmt</code></td><td>GMT</td><td>Curated human miRNA targetomes, DepMap lethal &amp; ChEMBL &lt;10 nM sets</td><td><a href="api/v3/HumanMiRNomeAtlas_gene_sets.gmt" target="_blank">Download GMT</a></td></tr>
                  <tr><td><code>data/full_targets/full_00..63.json.gz</code></td><td>GZIP JSON</td><td>100% uncapped 1,398,676 validated human miRNA &times; target pairs</td><td><a href="data/full_targets/full_00.json.gz" target="_blank">Shard 00</a></td></tr>
                </tbody>
              </table>
            </div>
          </div>

          <div class="card">
            <div class="card-head"><h2>Publication Synthesis Plates (Figures 1–7, 300 DPI)</h2></div>
            <div style="display:grid;grid-template-columns:1fr;gap:18px;">
              <div><strong>Figure 7 | Empirical Wet-Lab Transfection (GSE140217) &amp; Ribo-seq (GSE60426) Validation, DepMap CRISPR Chronos &amp; Druggability</strong><img src="figures/Fig_PanMiR_7_Empirical_Transfection_Validation_and_DepMap_CRISPR_Drug_Coupling.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 7"></div>
              <div><strong>Figure 5 | RNA Secondary-Structure Thermodynamics, AGO2 Biochemical Kd &amp; Human ZSWIM8 TDMD Atlas</strong><img src="figures/Fig_PanMiR_5_RNA_Thermodynamics_AGO2_Biochemistry_and_Human_TDMD.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 5"></div>
              <div><strong>Figure 6 | Multi-Lineage Human mRNA/Protein Half-Lives, 3'-UTR Motifs, Proteome Physicochemistry &amp; ChEMBL nM Potency</strong><img src="figures/Fig_PanMiR_6_MultiCell_HalfLives_Protein_Biochemistry_and_ChEMBL_Potency.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 6"></div>
              <div><strong>Figure 1 | Human miRNome Genomics, Conservation, Microprocessor Motifs &amp; Turnover</strong><img src="figures/Fig_PanMiR_1_Genomic_Evolution_and_Turnover_Atlas.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 1"></div>
              <div><strong>Figure 2 | 20 Normal Human Solid Organs &amp; 32-Cancer TCGA Multi-Omics / Survival</strong><img src="figures/Fig_PanMiR_2_NormalBody_and_33Cancer_MultiOmics_Atlas.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 2"></div>
              <div><strong>Figure 3 | Validated Human Targetome, GRCh38 MREs, 3D Proteome &amp; ChEMBL Pharmacology</strong><img src="figures/Fig_PanMiR_3_Targetome_MREs_3DProteome_and_Druggability.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 3"></div>
              <div><strong>Figure 4 | ENCODE/ReMap ChIP-seq Regulome, Chromatin Feedback Loops &amp; Virtual Cell Kinetics</strong><img src="figures/Fig_PanMiR_4_Regulome_FeedbackLoops_and_VirtualCell_Kinetics.png" loading="lazy" style="width:100%;border-radius:10px;border:1px solid var(--line-soft);margin-top:6px;" alt="Figure 4"></div>
            </div>
          </div>
        </section>
      </div>
    </div>
  </div>
</main>

<footer>
  <div class="wrap">
    <strong>HumanMiRNomeAtlas (v3.0.0)</strong> &bull; Dynamic Python Package (MIT) &amp; Open Biochemical Reference (CC BY 4.0) &bull;
    Primary Attribution: UniProtKB (<a href="https://www.uniprot.org/help/license" target="_blank" rel="noopener">CC BY 4.0</a>),
    ChEMBL (<a href="https://www.ebi.ac.uk/chembl/" target="_blank" rel="noopener">CC BY-SA 3.0</a>),
    Open Targets Platform (<a href="https://platform-docs.opentargets.org/licence" target="_blank" rel="noopener">Licence</a>),
    Broad DepMap CRISPR, RCSB PDB, AlphaFold DB v6, miRBase v22.1, Ensembl GRCh38.113, ViennaRNA 2.7.2, NCI GDC / TCGA PanCanAtlas, ENCODE, ReMap 2022, JASPAR 2024, STRING v12.0,
    NCBI GEO (<code>GSE140217</code>, <code>GSE60426</code>, <code>GSE72655</code>, <code>GSE129431</code>, <code>GSE236778</code>, <code>GSE263552</code>, <code>GSE318673</code>, <code>GSE318674</code>),
    Agarwal &amp; Kelley 2022, and Mathieson et al. 2018.
  </div>
</footer>

<div class="popover" id="termPopover"></div>
<div id="dyn-plot-tip"></div>
<div class="drawer-backdrop" id="drawerBackdrop"></div>
<aside class="drawer" id="guideDrawer">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
    <strong id="drawerTitle" style="font-size:16px;">Guide</strong>
    <button class="btn-subtle" id="btnCloseDrawer">Close &times;</button>
  </div>
  <div id="drawerBody" style="font-size:13.5px;color:var(--ink-2);line-height:1.6;"></div>
</aside>

<script>
const TERM_GLOSSARY = {glossary_json};
const FORMULA_CARDS = {formulas_json};
const SECTION_GUIDES = {guides_json};

(async function() {{
  let INDEX = null, GENES = {{}}, GMT_SETS = [];
  const SHARD_CACHE = {{}}, FULL_SHARD_CACHE = {{}};
  let curMir = null, curTargetSym = 'TGFBR1', curTab = 'vc', curDirFlt = 'all';
  let curTgtSubFlt = 'all', curTgtPage = 0, uncappedActiveForMir = {{}};
  let tgtSortCol = 'rn', tgtSortAsc = true;
  let lastRk4Csv = '', lastHoverSim = null;
  let viewerAgo = null, viewerTgt = null, agoSpinning = false, tgtSpinning = false, tgtSurfOn = false;
  let loadedAgoPdb = '', loadedTgtKey = '';
  let benchMode = 'qpcr';

  const esc = s => String(s ?? '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
  const fmt = (v, dp=2, suf='') => (v === null || v === undefined || Number.isNaN(v)) ? '—' : (typeof v === 'number' ? v.toFixed(dp) : v) + suf;

  function renderMathStr(latex, displayMode=false) {{
    if (window.katex && latex) {{
      try {{ return window.katex.renderToString(latex, {{ throwOnError: false, displayMode }}); }} catch (e) {{}}
    }}
    return `<code>${{esc(latex)}}</code>`;
  }}

  // Parse hash state (#mir=hsa-miR-130a-3p&target=TGFBR1&tab=vc)
  function parseHash() {{
    const h = new URLSearchParams(window.location.hash.replace(/^#/, ''));
    const mId = h.get('mir') || h.get('mirna') || 'hsa-miR-130a-3p';
    const tSym = h.get('target') || h.get('tgt') || (mId === 'hsa-miR-130a-3p' ? 'TGFBR1' : '');
    const tb = h.get('tab') || 'vc';
    return {{ mId, tSym, tb }};
  }}

  function syncHash() {{
    if (!curMir) return;
    const parts = [`mir=${{encodeURIComponent(curMir.id)}}`];
    if (curTargetSym) parts.push(`target=${{encodeURIComponent(curTargetSym)}}`);
    parts.push(`tab=${{encodeURIComponent(curTab)}}`);
    history.replaceState(null, '', '#' + parts.join('&'));
  }}

  try {{
    const [idxR, genR] = await Promise.all([fetch('data/index_mirnas.json'), fetch('data/genes_biochem.json')]);
    INDEX = await idxR.json();
    GENES = await genR.json();
  }} catch (err) {{
    document.getElementById('pubActiveLabel').textContent = 'Error loading data/index_mirnas.json: ' + err.message;
    return;
  }}

  async function ensureShard(sid) {{
    if (!SHARD_CACHE[sid]) {{
      const r = await fetch(`data/shards/shard_${{sid}}.json`);
      SHARD_CACHE[sid] = await r.json();
    }}
    return SHARD_CACHE[sid];
  }}

  async function ensureFullTargets(mirId, sid) {{
    if (!FULL_SHARD_CACHE[sid]) {{
      const resp = await fetch(`data/full_targets/full_${{sid}}.json.gz`);
      const buf = await resp.arrayBuffer();
      const ds = new DecompressionStream('gzip');
      const txt = await new Response(new Blob([buf]).stream().pipeThrough(ds)).text();
      const raw = JSON.parse(txt);
      const cols = raw.cols;
      const expanded = {{}};
      for (const [mid, rows] of Object.entries(raw.targets)) {{
        expanded[mid] = rows.map((arr, idx) => {{
          const obj = {{ rn: idx + 1 }};
          cols.forEach((c, ci) => {{ if (arr[ci] !== null) obj[c] = arr[ci]; }});
          return obj;
        }});
      }}
      FULL_SHARD_CACHE[sid] = expanded;
    }}
    return FULL_SHARD_CACHE[sid][mirId] || [];
  }}

  async function ensureGmt() {{
    if (GMT_SETS.length > 0) return GMT_SETS;
    try {{
      const txt = await (await fetch('api/v3/HumanMiRNomeAtlas_gene_sets.gmt')).text();
      GMT_SETS = txt.split('\\n').filter(Boolean).map(ln => {{
        const p = ln.split('\\t');
        return {{ id: p[0], desc: p[1], genes: p.slice(2) }};
      }});
    }} catch (e) {{}}
    return GMT_SETS;
  }}

  const init = parseHash();
  curMir = INDEX.mirnas.find(m => m.id.toLowerCase() === init.mId.toLowerCase()) || INDEX.mirnas[0];
  curTargetSym = init.tSym;
  curTab = init.tb;

  // Render Equation Gallery
  document.getElementById('eqGalleryGrid').innerHTML = FORMULA_CARDS.map(fc => `
    <div class="eq-card">
      <div>
        <div style="font-family:var(--mono);font-size:10.5px;color:var(--accent);text-transform:uppercase;">${{esc(fc.cat)}} &bull; ${{esc(fc.id)}}</div>
        <div style="font-size:14.5px;font-weight:600;margin:3px 0 6px;">${{esc(fc.title)}}</div>
        <div style="font-size:12.5px;color:var(--ink-2);">${{esc(fc.desc)}}</div>
      </div>
      <div class="eq-math-box">${{renderMathStr(fc.latex, true)}}</div>
      <div class="eq-vars">${{fc.vars.map(v => `<div style="margin-bottom:4px;"><span>${{renderMathStr(v[0], false)}}</span> &mdash; <span style="color:var(--ink-2);">${{esc(v[1])}}</span></div>`).join('')}}</div>
      <div style="font-size:11.5px;color:var(--ink-3);border-top:1px solid var(--line-soft);padding-top:6px;">
        Primary Reference: <a href="${{esc(fc.url)}}" target="_blank" rel="noopener" style="color:var(--accent);text-decoration:none;font-weight:600;">${{esc(fc.cite)}} &nearr;</a>
      </div>
    </div>
  `).join('');

  // Floating [data-term] KaTeX Popover
  const popEl = document.getElementById('termPopover');
  document.body.addEventListener('mouseover', e => {{
    const tEl = e.target.closest('[data-term]');
    if (!tEl) return;
    const info = TERM_GLOSSARY[tEl.dataset.term];
    if (!info) return;
    popEl.innerHTML = `
      <div style="font-family:var(--mono);font-size:10px;color:var(--accent);text-transform:uppercase;">${{esc(info.cat)}}</div>
      <div style="font-size:13.5px;font-weight:600;margin:2px 0 5px;">${{esc(info.title)}}</div>
      <div style="font-size:12px;color:var(--ink-2);">${{esc(info.meaning)}}</div>
      <div class="pop-math">${{renderMathStr(info.latex, false)}}</div>
      <div style="font-size:11.5px;color:var(--ink-3);">${{esc(info.thresholds)}}</div>
      <div style="font-size:11px;color:var(--accent);margin-top:5px;">${{esc(info.cite)}}</div>
    `;
    const rect = tEl.getBoundingClientRect();
    popEl.style.left = Math.min(window.innerWidth - 425, Math.max(12, rect.left)) + 'px';
    popEl.style.top = Math.min(window.innerHeight - 230, rect.bottom + 8) + 'px';
    popEl.classList.add('visible');
  }});
  document.body.addEventListener('mouseout', e => {{
    if (e.target.closest('[data-term]')) popEl.classList.remove('visible');
  }});

  // Slide-over Contextual Guide Drawer
  function openDrawer(key) {{
    const g = SECTION_GUIDES[key];
    if (!g) return;
    document.getElementById('drawerTitle').textContent = g.title;
    document.getElementById('drawerBody').innerHTML = g.body;
    document.getElementById('drawerBackdrop').classList.add('open');
    document.getElementById('guideDrawer').classList.add('open');
  }}
  function closeDrawer() {{
    document.getElementById('drawerBackdrop').classList.remove('open');
    document.getElementById('guideDrawer').classList.remove('open');
  }}
  document.getElementById('btnCloseDrawer').addEventListener('click', closeDrawer);
  document.getElementById('drawerBackdrop').addEventListener('click', closeDrawer);
  document.body.addEventListener('click', e => {{
    const gb = e.target.closest('[data-guide]');
    if (gb) openDrawer(gb.dataset.guide);
  }});

  // Omni-Search (Cmd+K) & Live Autocomplete
  const omniEl = document.getElementById('omniSearch');
  const sugEl = document.getElementById('suggestMenu');
  document.addEventListener('keydown', e => {{
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {{ e.preventDefault(); omniEl.focus(); }}
  }});
  omniEl.addEventListener('input', () => {{
    const q = omniEl.value.trim().toLowerCase();
    if (q.length < 2) {{ sugEl.classList.remove('open'); return; }}
    const hits = [];
    for (const m of INDEX.mirnas) {{
      if (m.id.toLowerCase().includes(q) || (m.hgnc && m.hgnc.toLowerCase().includes(q)) || (m.seed && m.seed.toLowerCase() === q)) {{
        hits.push({{ type: 'miRNA', id: m.id, sub: `${{m.hgnc}} • ${{m.chrom || ''}} • ${{m.n_val}} targets • t1/2=${{fmt(m.hl,1)}}h` }});
        if (hits.length >= 6) break;
      }}
    }}
    const qUp = q.toUpperCase();
    for (const gSym of Object.keys(GENES)) {{
      if (gSym.startsWith(qUp)) {{
        const g = GENES[gSym];
        const mirs = (INDEX.target_to_mirs && INDEX.target_to_mirs[gSym.toLowerCase()]) || [];
        hits.push({{ type: 'Target', id: gSym, mir: mirs[0] || 'hsa-miR-130a-3p', sub: `UniProt ${{g.uacc || 'ncRNA'}} • PDB ${{g.pdb || 'AF'}} • ChEMBL ${{g.ic50 ? g.ic50+' nM' : '—'}} (${{mirs.length}} miRs)` }});
        if (hits.length >= 11) break;
      }}
    }}
    if (hits.length === 0) {{ sugEl.classList.remove('open'); return; }}
    sugEl.innerHTML = hits.map((h, i) => `
      <div class="sug-row" data-idx="${{i}}" data-type="${{h.type}}" data-id="${{esc(h.id)}}" data-mir="${{esc(h.mir || '')}}">
        <div><strong>${{esc(h.id)}}</strong> <span style="color:var(--ink-2);font-size:12px;">${{esc(h.sub)}}</span></div>
        <span class="sug-cat">${{h.type}}</span>
      </div>
    `).join('');
    sugEl.classList.add('open');
  }});
  sugEl.addEventListener('click', async e => {{
    const row = e.target.closest('.sug-row');
    if (!row) return;
    sugEl.classList.remove('open');
    omniEl.value = '';
    if (row.dataset.type === 'miRNA') {{
      const found = INDEX.mirnas.find(x => x.id === row.dataset.id);
      if (found) {{ curMir = found; curTargetSym = ''; renderDirList(); await renderDossier(); }}
    }} else {{
      const tgt = row.dataset.id;
      const mFound = INDEX.mirnas.find(x => x.id === row.dataset.mir) || curMir;
      curMir = mFound; curTargetSym = tgt;
      document.getElementById('dirFilterInput').value = tgt;
      renderDirList();
      await renderDossier();
    }}
  }});
  document.addEventListener('click', e => {{ if (!e.target.closest('.search-shell')) sugEl.classList.remove('open'); }});

  // Preset Chips
  document.querySelectorAll('[data-preset]').forEach(btn => {{
    btn.addEventListener('click', async () => {{
      const [mId, tSym, tb] = btn.dataset.preset.split('|');
      if (mId) {{
        const f = INDEX.mirnas.find(x => x.id === mId);
        if (f) curMir = f;
      }}
      if (tSym !== undefined) curTargetSym = tSym;
      if (tb) curTab = tb;
      renderDirList();
      await renderDossier();
    }});
  }});

  document.getElementById('brandHome').addEventListener('click', async () => {{
    curMir = INDEX.mirnas.find(x => x.id === 'hsa-miR-130a-3p') || INDEX.mirnas[0];
    curTargetSym = 'TGFBR1'; curTab = 'vc';
    renderDirList(); await renderDossier();
  }});

  // Left Directory List
  function renderDirList() {{
    const q = document.getElementById('dirFilterInput').value.trim().toLowerCase();
    let tgtSet = null;
    if (q.length >= 2 && INDEX.target_to_mirs) {{
      tgtSet = new Set();
      if (INDEX.target_to_mirs[q]) INDEX.target_to_mirs[q].forEach(x => tgtSet.add(x));
      else {{
        for (const [k, arr] of Object.entries(INDEX.target_to_mirs)) {{
          if (k.startsWith(q)) arr.forEach(x => tgtSet.add(x));
        }}
      }}
    }}
    const filtered = INDEX.mirnas.filter(m => {{
      if (curDirFlt === 'gse140' && !m.has_gse140) return false;
      if (curDirFlt === 'tdmd' && !m.is_tdmd) return false;
      if (curDirFlt === 'emp_hl' && !(m.hl_tier && m.hl_tier.startsWith('EMPIRICAL_'))) return false;
      if (curDirFlt === 'mda' && (m.mda_tpm === null || m.mda_tpm < 5)) return false;
      if (curDirFlt === 'tcga' && !m.in_tcga) return false;
      if (curDirFlt === 'haz' && (!m.n_haz || m.n_haz < 1)) return false;
      if (!q) return true;
      if (m.id.toLowerCase().includes(q) || (m.hgnc && m.hgnc.toLowerCase().includes(q)) || (m.seed && m.seed.toLowerCase().includes(q)) || (m.chrom && m.chrom.toLowerCase() === q)) return true;
      return tgtSet ? tgtSet.has(m.id) : false;
    }});
    document.getElementById('dirCount').textContent = `Showing ${{Math.min(filtered.length, 450).toLocaleString()}} of ${{filtered.length.toLocaleString()}} human miRNAs`;
    document.getElementById('mirList').innerHTML = filtered.slice(0, 450).map(m => `
      <div class="mir-item ${{curMir && curMir.id === m.id ? 'sel' : ''}}" data-id="${{esc(m.id)}}">
        <div style="min-width:0;">
          <div style="overflow:hidden;text-overflow:ellipsis;">${{esc(m.id)}} ${{m.is_tdmd ? '<span class="tag tag-red">TDMD</span>' : ''}} ${{m.has_gse140 ? '<span class="tag tag-amber">HeLa</span>' : ''}}</div>
          <div class="meta-note"><em>${{esc(m.hgnc || '')}}</em> &bull; ${{esc(m.chrom || '')}} &bull; t<sub>1/2</sub>=${{fmt(m.hl,1)}}h</div>
        </div>
        <div style="text-align:right;flex-shrink:0;">
          <span class="tag tag-blue">${{(m.n_val || 0).toLocaleString()}}</span>
          <div class="meta-note">Kd=${{fmt(m.kd8,0)}}pM</div>
        </div>
      </div>
    `).join('');
  }}

  document.getElementById('dirFilterInput').addEventListener('input', renderDirList);
  document.getElementById('dirPills').addEventListener('click', e => {{
    const b = e.target.closest('[data-flt]');
    if (!b) return;
    document.querySelectorAll('#dirPills .chip').forEach(c => c.classList.remove('active'));
    b.classList.add('active');
    curDirFlt = b.dataset.flt;
    renderDirList();
  }});
  document.getElementById('mirList').addEventListener('click', async e => {{
    const item = e.target.closest('.mir-item');
    if (!item) return;
    const found = INDEX.mirnas.find(x => x.id === item.dataset.id);
    if (found) {{ curMir = found; curTargetSym = ''; curTgtPage = 0; renderDirList(); await renderDossier(); }}
  }});

  // Top Navigation Tabs
  document.getElementById('topNavTabs').addEventListener('click', e => {{
    const btn = e.target.closest('.nav-tab');
    if (!btn) return;
    activateTab(btn.dataset.tab);
  }});

  function activateTab(tb) {{
    curTab = tb;
    document.querySelectorAll('.nav-tab').forEach(b => b.classList.toggle('active', b.dataset.tab === curTab));
    ['vc', 'struct3d', 'targets', 'rna', 'tcga', 'bench', 'eq'].forEach(k => {{
      const el = document.getElementById('panel_' + k);
      if (el) el.style.display = (k === curTab) ? 'block' : 'none';
    }});
    syncHash();
    if (curTab === 'vc') runVirtualCell();
    if (curTab === 'struct3d') initAndRender3D();
    if (curTab === 'bench' && !document.getElementById('benchTextarea').value.trim()) loadSampleForBench();
  }}

  function updatePublicXrefBar(m, tSym) {{
    const g = GENES[tSym] || {{}};
    document.getElementById('pubActiveLabel').innerHTML =
      `Active Focus: <strong>${{esc(m.id)}}</strong> (<em>${{esc(m.hgnc)}}</em>) ${{tSym ? '&rarr; <strong><em>' + esc(tSym) + '</em></strong>' : ''}}`;
    const links = [
      `<a class="xref-pill" href="https://www.mirbase.org/mature/${{encodeURIComponent(m.acc)}}" target="_blank" rel="noopener">miRBase: ${{esc(m.acc)}} &nearr;</a>`,
      m.chrom && m.pos ? `<a class="xref-pill" href="https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=${{encodeURIComponent(m.chrom)}}:${{Math.max(1,m.pos-200)}}-${{m.pos+250}}" target="_blank" rel="noopener">UCSC GRCh38 &nearr;</a>` : '',
      g.uacc ? `<a class="xref-pill" href="https://www.uniprot.org/uniprotkb/${{encodeURIComponent(g.uacc)}}" target="_blank" rel="noopener">UniProt: ${{esc(g.uacc)}} &nearr;</a>` : '',
      g.pdb ? `<a class="xref-pill" href="https://www.rcsb.org/structure/${{encodeURIComponent(g.pdb)}}" target="_blank" rel="noopener">RCSB PDB: ${{esc(g.pdb)}} &nearr;</a>` : '',
      g.uacc ? `<a class="xref-pill" href="https://alphafold.ebi.ac.uk/entry/${{encodeURIComponent(g.uacc)}}" target="_blank" rel="noopener">AlphaFold v6 &nearr;</a>` : '',
      g.chembl_t ? `<a class="xref-pill" href="https://www.ebi.ac.uk/chembl/target_report_card/${{encodeURIComponent(g.chembl_t)}}/" target="_blank" rel="noopener">ChEMBL: ${{esc(g.chembl_t)}} &nearr;</a>` : '',
      g.ensg ? `<a class="xref-pill" href="https://platform.opentargets.org/target/${{encodeURIComponent(g.ensg)}}" target="_blank" rel="noopener">OpenTargets &nearr;</a>` : '',
      tSym ? `<a class="xref-pill" href="https://depmap.org/portal/gene/${{encodeURIComponent(tSym)}}?tab=overview" target="_blank" rel="noopener">DepMap CRISPR &nearr;</a>` : '',
      `<button class="xref-pill" id="btnCopyDeepLink">&#128279; Copy Deep Link</button>`
    ].filter(Boolean);
    document.getElementById('pubXrefBar').innerHTML = links.join('');
    const cp = document.getElementById('btnCopyDeepLink');
    if (cp) cp.addEventListener('click', () => {{
      syncHash();
      navigator.clipboard.writeText(window.location.href);
      cp.textContent = 'Copied URL!';
      setTimeout(() => {{ cp.textContent = '🔗 Copy Deep Link'; }}, 1500);
    }});
  }}

  function highlightSeed(seq) {{
    if (!seq || seq.length < 8) return esc(seq || '');
    return esc(seq.slice(0, 1)) + '<span class="seed-hl" title="Seed Positions 2-8">' + esc(seq.slice(1, 8)) + '</span>' + esc(seq.slice(8));
  }}

  async function getActiveTargetsList(m) {{
    if (uncappedActiveForMir[m.id]) {{
      return await ensureFullTargets(m.id, m.shard);
    }}
    const sh = await ensureShard(m.shard);
    return ((sh.targets && sh.targets[m.id]) || []).map((t, i) => ({{ ...t, rn: i + 1 }}));
  }}

  async function renderDossier() {{
    const m = curMir;
    if (!m) return;
    const shard = await ensureShard(m.shard);
    const tgts = await getActiveTargetsList(m);

    if (!curTargetSym && tgts.length > 0) curTargetSym = tgts[0].sym;
    if (curTargetSym && !tgts.some(t => t.sym.toUpperCase() === curTargetSym.toUpperCase()) && !uncappedActiveForMir[m.id] && (m.n_val || 0) > tgts.length) {{
      // Automatically pull uncapped shard if deep-linked target lies outside top-180!
      uncappedActiveForMir[m.id] = true;
    }}
    const activeTgts = await getActiveTargetsList(m);
    if (!curTargetSym && activeTgts.length > 0) curTargetSym = activeTgts[0].sym;

    document.getElementById('mirSummaryCard').innerHTML = `
      <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;align-items:baseline;">
        <div>
          <h2 style="margin:0;font-size:18px;">${{esc(m.id)}} <span class="meta-note">(${{esc(m.acc)}} &bull; <em>${{esc(m.hgnc)}}</em> &bull; ${{esc(m.chrom || '')}}:${{m.pos ? m.pos.toLocaleString() : ''}} ${{esc(m.strand || '')}})</span></h2>
          <div class="meta-note" style="margin-top:3px;">
            Host: <strong>${{esc(m.host || 'Intergenic')}}</strong> &bull; Cluster: <code>${{esc(m.clust || 'Singleton')}}</code> &bull;
            <span data-term="kpi_ago2_kd">5'-<strong>${{esc(m.nt5)}}</strong> MID <i>K<sub>d</sub></i>=${{fmt(m.mid_kd,2)}} mM &bull; 8mer <i>K<sub>d</sub></i>=<strong>${{fmt(m.kd8,1)}} pM</strong></span> &bull;
            <span data-term="kpi_mirnas">Hairpin &Delta;G<sub>MFE</sub>=<strong>${{fmt(m.pre_mfe,1)}} kcal/mol</strong></span> &bull;
            MDA-MB-231: <strong>${{m.mda_tpm !== null ? fmt(m.mda_tpm,1)+' TPM' : '—'}}</strong>
          </div>
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:5px;">
          <span class="tag tag-green">t<sub>1/2</sub>: ${{fmt(m.hl,2)}} h (${{esc(m.hl_tier)}})</span>
          ${{m.is_tdmd ? `<span class="tag tag-red" data-term="kpi_tdmd">ZSWIM8 TDMD (${{fmt(m.tdmd_mult,2)}}x)</span>` : ''}}
          ${{m.has_gse140 ? `<span class="tag tag-amber" data-term="kpi_transfection">HeLa 8mer log2FC: ${{fmt(m.gse140_8mer_fc,2)}}</span>` : ''}}
          <span class="tag tag-blue">${{(m.n_val||0).toLocaleString()}} Targets (${{m.n_ess_mda||0}} MDA-Essential / ${{m.n_s100||0}} &lt;100nM)</span>
        </div>
      </div>
      <div class="seq-box">5'- ${{highlightSeed(m.seq)}} -3'   <span style="color:#94a3b8;font-size:11.5px;">(${{m.seq ? m.seq.length : 0}} nt, GC ${{fmt(m.gc,1)}}%, Seed &Delta;G=${{fmt(m.seed_dg,1)}} kcal/mol, Full Duplex &Delta;G=${{fmt(m.full_dg,1)}} kcal/mol)</span></div>
    `;

    // Populate Virtual Cell & 3D Target Selectors
    const vcSel = document.getElementById('vcTargetSel');
    const molSel = document.getElementById('molTargetSel');
    if (activeTgts.length === 0) {{
      vcSel.innerHTML = `<option value="-1">Canonical 8mer Benchmark Target (Kd=${{fmt(m.kd8,1)}} pM)</option>`;
      molSel.innerHTML = `<option value="TGFBR1">TGFBR1 (P36897)</option>`;
    }} else {{
      let selIdx = activeTgts.findIndex(t => t.sym.toUpperCase() === (curTargetSym || '').toUpperCase());
      if (selIdx < 0) {{ selIdx = 0; curTargetSym = activeTgts[0].sym; }}
      const optList = activeTgts.slice(0, 600);
      if (selIdx >= 600) optList.unshift(activeTgts[selIdx]);
      vcSel.innerHTML = optList.map(t => {{
        const g = GENES[t.sym] || {{}};
        const empTag = t.emp_fc !== undefined ? ` • HeLa:${{(100*Math.pow(2,t.emp_fc)).toFixed(0)}}%` : '';
        const nmTag = g.ic50 !== undefined && g.ic50 <= 100 ? ` • ${{g.ic50}}nM` : '';
        return `<option value="${{esc(t.sym)}}" ${{t.sym.toUpperCase() === curTargetSym.toUpperCase() ? 'selected' : ''}}>${{esc(t.sym)}} (Kd=${{fmt(t.kd,1)}}pM, mRNA ${{fmt(t.tm0,1)}}->${{fmt(t.tm1,1)}}h${{empTag}}${{nmTag}})</option>`;
      }}).join('');
      const molOpts = optList.slice(0, 300);
      if (!molOpts.some(x => x.sym.toUpperCase() === curTargetSym.toUpperCase()) && activeTgts[selIdx]) {{
        molOpts.unshift(activeTgts[selIdx]);
      }}
      molSel.innerHTML = molOpts.map(t => {{
        const g = GENES[t.sym] || {{}};
        return `<option value="${{esc(t.sym)}}" ${{t.sym.toUpperCase() === curTargetSym.toUpperCase() ? 'selected' : ''}}>${{esc(t.sym)}} (${{g.pdb || g.uacc || 'AF'}})</option>`;
      }}).join('');
    }}

    updatePublicXrefBar(m, curTargetSym);
    renderTargetsTab(activeTgts);
    renderRnaTab(m, shard, activeTgts.slice(0, 80));
    renderTcgaAndRegTab(m, shard);
    activateTab(curTab);
  }}

  // ============================================================================
  // TAB 1: COUPLED RK4 VIRTUAL CELL ENGINE + EMPIRICAL WET-LAB OVERLAY + HOVER HUD
  // ============================================================================
  function resolveLineageHL(m, t, g, ctx) {{
    let tm = t.tm0 || g.tm0 || 4.2;
    let tp = (t.tp0 !== null && t.tp0 !== undefined) ? t.tp0 : (g.tp0 ?? null);
    let tmir = m.hl || 12.0;
    if (ctx === 'breast') {{
      if (g.tm_mcf7) tm = g.tm_mcf7;
      if (m.tdmd_mda && m.tdmd_mda > 0.2) tmir = Math.max(1.0, (m.hl_div || tmir) / Math.pow(2, m.tdmd_mda * 0.5));
    }} else if (ctx === 'hela' && g.tm_hela) tm = g.tm_hela;
    else if (ctx === 'k562') {{ if (g.tm_k562) tm = g.tm_k562; if (g.tp_mono) tp = g.tp_mono; }}
    else if (ctx === 'hek293' && g.tm_hek) tm = g.tm_hek;
    else if (ctx === 'a549' && g.tm_a549) tm = g.tm_a549;
    else if (ctx === 'hep') {{ if (g.tm_hepg2) tm = g.tm_hepg2; if (g.tp_hep) tp = g.tp_hep; }}
    else if (ctx === 'lymph') {{ if (g.tm_gm) tm = g.tm_gm; if (g.tp_bc) tp = g.tp_bc; }}
    else if (ctx === 'esc') {{ if (g.tm_esc) tm = g.tm_esc; if (m.hl_esc) tmir = m.hl_esc; }}
    return {{ tm: Math.max(0.2, tm), tp: tp !== null ? Math.max(0.15, tp) : null, tmir: Math.max(0.5, tmir) }};
  }}

  function integrateRK4(m, t, g, ctx, mode, tdmdState, spongeMul, customRisc) {{
    const hls = resolveLineageHL(m, t, g, ctx);
    const kd = Math.max(1.0, t.kd || m.kd8 || 35.0);
    const km0 = Math.LN2 / hls.tm;
    const isProt = (hls.tp !== null);
    const kp = Math.LN2 / (isProt ? hls.tp : 24.0);

    const multRaw = Math.max(1.0, m.tdmd_mult || 1.0);
    const tdmdMult = tdmdState === 'wt' ? multRaw : (tdmdState === 'z8ko' ? 1.0 / multRaw : 2.5 * multRaw);
    const effMirHL = Math.max(0.5, hls.tmir / tdmdMult);

    let risc0 = 150.0, isAntago = false;
    if (mode === 'custom') risc0 = customRisc;
    else if (mode === 'mimic10') risc0 = 450.0;
    else if (mode === 'mimic5') risc0 = 260.0;
    else if (mode === 'mimic2p5') risc0 = 150.0;
    else if (mode === 'tumor4x') risc0 = 95.0;
    else if (mode === 'antagomir90') {{ isAntago = true; risc0 = 110.0; }}

    const wash = (!isAntago && (mode.startsWith('mimic') || mode === 'custom')) ? (Math.LN2 / Math.max(effMirHL * 2.4, 4.5)) : 0.0;
    const thRef = 150.0 / (150.0 + kd);
    const aMax = (t.alpha || 0.55) / Math.max(thRef, 0.12);
    const bMax = (t.beta || 0.13) / Math.max(thRef, 0.18);

    const thInit = isAntago ? (risc0 / (risc0 + kd * (1.0 + spongeMul))) : 0.0;
    let M = 100.0, P = 100.0;
    const kSynM = 100.0 * km0 * (1.0 + Math.min(2.4, aMax * thInit));
    const kSynP = (100.0 * kp) / (100.0 * Math.max(0.2, 1.0 - Math.min(0.28, bMax * thInit)));

    const dt = 0.05, steps = Math.round(96.0 / dt);
    const ts = [], rArr = [], occArr = [], mArr = [], pArr = [];
    const rAt = tm => isAntago ? risc0 * (0.10 + 0.90 * Math.exp(-tm / 1.5)) : risc0 * Math.exp(-wash * tm);

    for (let i = 0; i <= steps; i++) {{
      const time = i * dt;
      const rf = rAt(time);
      const th = rf / (rf + kd * (1.0 + spongeMul));
      ts.push(time); rArr.push((rf / Math.max(risc0, 1)) * 100.0); occArr.push(th * 100.0); mArr.push(M); pArr.push(P);

      const fM = (mv, thv) => kSynM - km0 * (1.0 + Math.min(2.4, aMax * thv)) * mv;
      const fP = (mv, pv, thv) => kSynP * (1.0 - Math.min(0.28, bMax * thv)) * mv - kp * pv;
      const th2 = rAt(time + 0.5*dt) / (rAt(time + 0.5*dt) + kd * (1.0 + spongeMul));
      const th4 = rAt(time + dt) / (rAt(time + dt) + kd * (1.0 + spongeMul));
      const k1m = fM(M, th), k1p = fP(M, P, th);
      const k2m = fM(M + 0.5*dt*k1m, th2), k2p = fP(M + 0.5*dt*k1m, P + 0.5*dt*k1p, th2);
      const k3m = fM(M + 0.5*dt*k2m, th2), k3p = fP(M + 0.5*dt*k2m, P + 0.5*dt*k2p, th2);
      const k4m = fM(M + dt*k3m, th4), k4p = fP(M + dt*k3m, P + dt*k3p, th4);
      M += (dt/6)*(k1m + 2*k2m + 2*k3m + k4m);
      P += (dt/6)*(k1p + 2*k2p + 2*k3p + k4p);
    }}
    const th0 = rAt(0.2) / (rAt(0.2) + kd * (1.0 + spongeMul));
    const a0 = Math.min(2.4, aMax * th0);
    return {{
      ts, rArr, occArr, mArr, pArr, isProt, kd, risc0,
      tm0: hls.tm, effTm: hls.tm / (1.0 + a0), tp0: hls.tp, effMirHL,
      kdead0: km0 * a0, occ0: th0 * 100.0, dwell: t.dwell || (1.0 / (kd * 1e-12 * 2.4e7))
    }};
  }}

  async function runVirtualCell() {{
    const m = curMir;
    if (!m) return;
    const activeTgts = await getActiveTargetsList(m);
    const viewMode = document.getElementById('vcViewMode').value;
    const selSym = document.getElementById('vcTargetSel').value;
    if (selSym && selSym !== '-1') curTargetSym = selSym;
    updatePublicXrefBar(m, curTargetSym);
    syncHash();

    const ctxMode = document.getElementById('vcContextSel').value;
    const doseMode = document.getElementById('vcModeSel').value;
    const tdmdState = document.getElementById('vcTdmdSel').value;
    const customRisc = parseFloat(document.getElementById('vcRiscSlider').value || '150');
    const spongeMul = parseFloat(document.getElementById('vcSpongeSlider').value || '0.5');
    if (doseMode !== 'custom') {{
      const presetMap = {{ mimic10: 450, mimic5: 260, mimic2p5: 150, tumor4x: 95, antagomir90: 110 }};
      document.getElementById('vcRiscSlider').value = presetMap[doseMode] || 150;
    }}
    document.getElementById('vcRiscVal').textContent = document.getElementById('vcRiscSlider').value + ' pM';
    document.getElementById('vcSpongeVal').textContent = spongeMul.toFixed(2) + 'x';

    const tPrimary = activeTgts.find(x => x.sym.toUpperCase() === (curTargetSym || '').toUpperCase()) || activeTgts[0] || {{
      sym: 'Canonical_8mer_Target', kd: m.kd8 || 25.0, tm0: 4.5, tm1: 2.6, tp0: 18.0, alpha: 0.72, beta: 0.14, dwell: 1600
    }};
    const gPrimary = GENES[tPrimary.sym] || {{}};
    const sim = integrateRK4(m, tPrimary, gPrimary, ctxMode, doseMode, tdmdState, spongeMul, customRisc);
    lastHoverSim = {{ sim, sym: tPrimary.sym }};

    const idxAt = h => Math.min(sim.ts.length - 1, Math.round(h / 0.05));
    const empFc = tPrimary.emp_fc;
    const empPct = (empFc !== undefined && empFc !== null) ? 100.0 * Math.pow(2, empFc) : null;
    const pred24 = sim.mArr[idxAt(24)];

    document.getElementById('vcWetlabBadge').innerHTML = empPct !== null
      ? `<span class="tag tag-amber" data-term="kpi_transfection">&#9670; Wet-Lab GSE140217 HeLa: Obs ${{empPct.toFixed(1)}}% vs RK4 ${{pred24.toFixed(1)}}% (&Delta;=${{(pred24-empPct)>=0?'+':''}}${{(pred24-empPct).toFixed(1)}}%)${{tPrimary.emp_te !== undefined ? ' • Ribo-seq &Delta;TE=' + fmt(tPrimary.emp_te,2) : ''}}</span>`
      : `<span class="meta-note">Select a GSE140217-profiled miRNA (e.g. miR-155-5p, let-7a-5p, miR-7-5p) to overlay HeLa wet-lab diamond</span>`;

    document.getElementById('vcMetricTiles').innerHTML = `
      <div class="m-tile"><span class="m-lbl">Target Molecule</span><div class="m-val"><em>${{esc(tPrimary.sym)}}</em></div><div class="m-sub">${{esc(gPrimary.uacc || 'Model')}} &bull; ${{gPrimary.ic50 ? gPrimary.ic50+' nM' : 'No ChEMBL'}}</div></div>
      <div class="m-tile"><span class="m-lbl" data-term="kpi_ago2_kd">AGO2-RBNS K<sub>d,eff</sub></span><div class="m-val">${{fmt(sim.kd, 1)}} pM</div><div class="m-sub">Dwell &tau;=${{fmt(sim.dwell,0)}}s &bull; &theta;<sub>0</sub>=${{fmt(sim.occ0,1)}}%</div></div>
      <div class="m-tile"><span class="m-lbl">CCR4-NOT k<sub>dead</sub></span><div class="m-val">${{fmt(sim.kdead0, 3)}} h<sup>-1</sup></div><div class="m-sub">mRNA ${{fmt(sim.tm0,2)}} &rarr; ${{fmt(sim.effTm,2)}} h</div></div>
      <div class="m-tile"><span class="m-lbl" data-term="kpi_halflives">Protein Half-Life</span><div class="m-val">${{sim.isProt ? fmt(sim.tp0,1)+' h' : 'ncRNA'}}</div><div class="m-sub">T<sub>50</sub> lag: ${{fmt(tPrimary.t50,1)}} h</div></div>
      <div class="m-tile"><span class="m-lbl" data-term="kpi_depmap">DepMap CRISPR Chronos</span><div class="m-val" style="color:${{(gPrimary.chr_mda??0)<=-0.5?'var(--crimson)':'var(--ink)'}}">${{gPrimary.chr_mda !== undefined ? fmt(gPrimary.chr_mda,2) : fmt(gPrimary.chr_pan,2)}}</div><div class="m-sub">MDA-MB-231 / PanCan ${{fmt(gPrimary.chr_pan,2)}}</div></div>
      <div class="m-tile"><span class="m-lbl" data-term="kpi_tdmd">Effective miRNA t<sub>1/2</sub></span><div class="m-val">${{fmt(sim.effMirHL, 2)}} h</div><div class="m-sub">${{m.is_tdmd ? 'ZSWIM8 TDMD Active' : 'Basal AGO2 Protection'}}</div></div>
    `;

    document.getElementById('vcSnapshotRow').innerHTML = [6, 12, 24, 38, 48, 72, 96].map(h => {{
      const k = idxAt(h);
      const lbl = h===24 ? ' (RT-qPCR)' : (h===38 ? ' (IFA/WB)' : (h===72 ? ' (MTT 72h)' : ''));
      return `<span class="tag">${{h}}h${{lbl}}: mRNA ${{sim.mArr[k].toFixed(1)}}% / Prot ${{sim.isProt ? sim.pArr[k].toFixed(1)+'%' : '—'}}</span>`;
    }}).join('');

    const csvL = ['time_hr,mirna_id,target_symbol,free_risc_pct,ago2_occupancy_pct,mrna_pct,protein_pct'];
    for (let i = 0; i < sim.ts.length; i += 4) {{
      csvL.push(`${{sim.ts[i].toFixed(2)}},${{m.id}},${{tPrimary.sym}},${{sim.rArr[i].toFixed(2)}},${{sim.occArr[i].toFixed(2)}},${{sim.mArr[i].toFixed(2)}},${{sim.isProt ? sim.pArr[i].toFixed(2) : ''}}`);
    }}
    lastRk4Csv = csvL.join('\\n');

    // Draw Canvas
    const cv = document.getElementById('vcCanvas');
    const ctx = cv.getContext('2d');
    const W = cv.width, H = cv.height;
    ctx.clearRect(0, 0, W, H);
    const padL = 60, padR = 30, padT = 34, padB = 42;
    const pw = W - padL - padR, ph = H - padT - padB;

    let fleet = [];
    let maxY = Math.max(120, ...sim.mArr, ...(sim.isProt ? sim.pArr : [100]));
    if (viewMode === 'fleet' && activeTgts.length > 0) {{
      fleet = activeTgts.filter(x => x.tp0 || (GENES[x.sym] && GENES[x.sym].tp0)).slice(0, 10).map(x => ({{
        sym: x.sym, res: integrateRK4(m, x, GENES[x.sym]||{{}}, ctxMode, doseMode, tdmdState, spongeMul, customRisc)
      }}));
      fleet.forEach(f => {{ maxY = Math.max(maxY, ...f.res.pArr); }});
    }}

    const xOf = h => padL + (h / 96.0) * pw;
    const yOf = pct => padT + ph - (Math.min(pct, maxY) / maxY) * ph;

    ctx.strokeStyle = '#ebeef2'; ctx.lineWidth = 1; ctx.fillStyle = '#5f6368'; ctx.font = '11.5px sans-serif';
    for (let yv = 0; yv <= maxY; yv += (maxY > 160 ? 50 : 25)) {{
      const py = yOf(yv); ctx.beginPath(); ctx.moveTo(padL, py); ctx.lineTo(W - padR, py); ctx.stroke();
      ctx.fillText(yv + '%', 14, py + 4);
    }}
    [0, 6, 12, 24, 38, 48, 72, 96].forEach(xh => {{
      const px = xOf(xh);
      const key = (xh===24 || xh===38 || xh===72);
      ctx.strokeStyle = key ? '#9aa0a6' : '#f1f3f4';
      ctx.setLineDash(key ? [4, 4] : []);
      ctx.beginPath(); ctx.moveTo(px, padT); ctx.lineTo(px, padT + ph); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = key ? '#202124' : '#5f6368';
      const lbl = xh===24 ? '24h (qPCR)' : (xh===38 ? '38h (IFA)' : (xh===72 ? '72h (MTT)' : xh+'h'));
      ctx.fillText(lbl, px - (key ? 26 : 8), H - 14);
    }});

    const drawCurve = (tsA, yA, col, lw, dash) => {{
      ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.setLineDash(dash || []);
      ctx.beginPath();
      for (let i = 0; i < yA.length; i += 2) {{
        const px = xOf(tsA[i]), py = yOf(yA[i]);
        if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
      }}
      ctx.stroke(); ctx.setLineDash([]);
    }};

    if (viewMode === 'fleet' && fleet.length > 0) {{
      const pal = ['#00709b','#c5221f','#137333','#b06000','#6b21a8','#0284c7','#db2777','#0f766e','#4f46e5','#334155'];
      fleet.forEach((fs, k) => {{
        const col = pal[k % pal.length];
        drawCurve(fs.res.ts, fs.res.pArr, col, 2.3, []);
        ctx.fillStyle = col; ctx.font = 'bold 11.5px sans-serif';
        ctx.fillText(fs.sym, padL + 8 + (k % 5) * 185, padT - 17 + Math.floor(k / 5) * 13);
      }});
    }} else {{
      drawCurve(sim.ts, sim.rArr, '#9aa0a6', 1.6, [5, 4]);
      drawCurve(sim.ts, sim.occArr, '#6b21a8', 1.9, [2, 3]);
      drawCurve(sim.ts, sim.mArr, '#00709b', 2.8, []);
      if (sim.isProt) drawCurve(sim.ts, sim.pArr, '#c5221f', 3.0, []);

      ctx.font = 'bold 12px sans-serif';
      ctx.fillStyle = '#00709b'; ctx.fillText('— Target mRNA (%)', padL + 6, padT - 11);
      if (sim.isProt) {{ ctx.fillStyle = '#c5221f'; ctx.fillText('— Target Protein (%)', padL + 148, padT - 11); }}
      ctx.fillStyle = '#6b21a8'; ctx.fillText('··· AGO2 Occupancy θ (%)', padL + 305, padT - 11);
      ctx.fillStyle = '#5f6368'; ctx.fillText('-- Free [AGO2:miR] (%)', padL + 495, padT - 11);

      // Overlay Empirical GSE140217 Wet-Lab Diamond at 24 h!
      if (empPct !== null && doseMode !== 'antagomir90') {{
        const dx = xOf(24), dy = yOf(empPct);
        ctx.fillStyle = '#f59e0b'; ctx.strokeStyle = '#111827'; ctx.lineWidth = 1.8;
        ctx.beginPath();
        ctx.moveTo(dx, dy - 8); ctx.lineTo(dx + 8, dy); ctx.lineTo(dx, dy + 8); ctx.lineTo(dx - 8, dy); ctx.closePath();
        ctx.fill(); ctx.stroke();
        ctx.fillStyle = '#b06000'; ctx.fillText('◆ Wet-Lab HeLa 24h (' + empPct.toFixed(1) + '%)', padL + 670, padT - 11);
      }}
    }}
  }}

  // Interactive Hover HUD on Virtual Cell Canvas
  const vcCv = document.getElementById('vcCanvas');
  const tipEl = document.getElementById('dyn-plot-tip');
  vcCv.addEventListener('mousemove', e => {{
    if (!lastHoverSim) return;
    const rect = vcCv.getBoundingClientRect();
    const relX = ((e.clientX - rect.left) / rect.width) * vcCv.width;
    const padL = 60, padR = 30, pw = vcCv.width - padL - padR;
    if (relX < padL || relX > vcCv.width - padR) {{ tipEl.style.display = 'none'; return; }}
    const hr = ((relX - padL) / pw) * 96.0;
    const k = Math.min(lastHoverSim.sim.ts.length - 1, Math.max(0, Math.round(hr / 0.05)));
    const s = lastHoverSim.sim;
    tipEl.innerHTML = `
      <div style="font-weight:700;color:#7dd3fc;margin-bottom:2px;">${{esc(curMir.id)}} &rarr; ${{esc(lastHoverSim.sym)}} (t = ${{s.ts[k].toFixed(1)}} h)</div>
      <div>mRNA: <strong>${{s.mArr[k].toFixed(1)}}%</strong> &bull; Protein: <strong>${{s.isProt ? s.pArr[k].toFixed(1)+'%' : 'ncRNA'}}</strong></div>
      <div>AGO2 Occupancy &theta;: ${{s.occArr[k].toFixed(1)}}% &bull; Free RISC: ${{s.rArr[k].toFixed(1)}}%</div>
    `;
    tipEl.style.left = Math.min(window.innerWidth - 290, e.clientX + 14) + 'px';
    tipEl.style.top = (e.clientY - 68) + 'px';
    tipEl.style.display = 'block';
  }});
  vcCv.addEventListener('mouseleave', () => {{ tipEl.style.display = 'none'; }});

  ['vcViewMode', 'vcTargetSel', 'vcContextSel', 'vcModeSel', 'vcTdmdSel'].forEach(id => {{
    document.getElementById(id).addEventListener('change', runVirtualCell);
  }});
  document.getElementById('vcRiscSlider').addEventListener('input', () => {{
    document.getElementById('vcModeSel').value = 'custom';
    runVirtualCell();
  }});
  document.getElementById('vcSpongeSlider').addEventListener('input', runVirtualCell);
  document.getElementById('btnExportRk4Csv').addEventListener('click', () => {{
    if (!lastRk4Csv) return;
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([lastRk4Csv], {{ type: 'text/csv;charset=utf-8;' }}));
    a.download = `${{curMir.id}}_${{curTargetSym || 'target'}}_RK4_0_96h.csv`;
    a.click();
  }});

  // ============================================================================
  // TAB 2: DUAL OFFLINE 3DMOL.JS WEBGL STRUCTURAL WORKBENCH
  // ============================================================================
  async function initAndRender3D() {{
    if (!window.$3Dmol) return;
    if (!viewerAgo) viewerAgo = $3Dmol.createViewer(document.getElementById('viewerAgo2'), {{ backgroundColor: '#0f172a' }});
    if (!viewerTgt) viewerTgt = $3Dmol.createViewer(document.getElementById('viewerTarget'), {{ backgroundColor: '#0f172a' }});
    viewerAgo.resize(); viewerTgt.resize();
    await Promise.all([loadAgo2Structure(), loadTarget3DStructure()]);
  }}

  async function loadAgo2Structure() {{
    if (!viewerAgo) return;
    const pdbId = document.getElementById('ago2PdbSel').value || '4W5N';
    const m = curMir || INDEX.mirnas[0];
    document.getElementById('ago2OverlayText').innerHTML =
      `Loading human AGO2 ternary complex <code>RCSB PDB: ${{pdbId}}</code> for <strong>${{esc(m.id)}}</strong> (5'-${{esc(m.nt5)}} MID <i>K<sub>d</sub></i>=${{fmt(m.mid_kd,2)}} mM, 8mer <i>K<sub>d</sub></i>=${{fmt(m.kd8,1)}} pM)...`;
    if (loadedAgoPdb !== pdbId) {{
      try {{
        const cifTxt = await (await fetch(`https://files.rcsb.org/download/${{pdbId}}.cif`)).text();
        viewerAgo.clear();
        viewerAgo.addModel(cifTxt, 'cif');
        viewerAgo.setStyle({{ chain: 'A' }}, {{ cartoon: {{ color: '#64748b', opacity: 0.85 }} }});
        viewerAgo.setStyle({{ chain: 'B' }}, {{ stick: {{ colorscheme: 'cyanCarbon', radius: 0.24 }}, cartoon: {{ color: '#38bdf8' }} }});
        viewerAgo.setStyle({{ chain: ['C', 'D'] }}, {{ stick: {{ colorscheme: 'orangeCarbon', radius: 0.24 }}, cartoon: {{ color: '#fb923c' }} }});
        viewerAgo.zoomTo();
        viewerAgo.render();
        loadedAgoPdb = pdbId;
      }} catch (e) {{
        document.getElementById('ago2OverlayText').textContent = 'RCSB PDB fetch error: ' + e.message;
        return;
      }}
    }}
    document.getElementById('ago2OverlayText').innerHTML =
      `<strong>Human AGO2 (${{pdbId}})</strong> &bull; Slate: AGO2 (MID/PAZ/PIWI) &bull; Cyan: Guide miRNA (5'-${{esc(m.nt5)}}, Seed <code>${{esc(m.seed)}}</code>) &bull; Orange: Paired Target MRE RNA`;
  }}

  async function loadTarget3DStructure() {{
    if (!viewerTgt) return;
    const customSym = document.getElementById('customGene3d').value.trim().toUpperCase();
    const sym = customSym || document.getElementById('molTargetSel').value || curTargetSym || 'TGFBR1';
    const g = GENES[sym] || {{}};
    let srcMode = document.getElementById('molSourceSel').value;
    if (srcMode === 'pdb' && !g.pdb) srcMode = 'af';
    if (srcMode === 'af' && !g.uacc && g.pdb) srcMode = 'pdb';

    const key = `${{sym}}|${{srcMode}}`;
    if (!g.uacc && !g.pdb) {{
      viewerTgt.clear(); viewerTgt.render();
      document.getElementById('targetOverlayText').innerHTML = `<strong><em>${{esc(sym)}}</em></strong> is a non-coding transcript or lacks UniProt/PDB coordinates.`;
      return;
    }}
    if (loadedTgtKey === key) return;
    document.getElementById('targetOverlayText').innerHTML = `Fetching 3D coordinates for <strong><em>${{esc(sym)}}</em></strong> (${{srcMode === 'pdb' ? 'RCSB PDB ' + g.pdb : 'AlphaFold DB v6 ' + g.uacc}})...`;

    try {{
      let cifTxt = '';
      if (srcMode === 'pdb' && g.pdb) {{
        cifTxt = await (await fetch(`https://files.rcsb.org/download/${{g.pdb}}.cif`)).text();
      }} else {{
        let r = await fetch(`https://alphafold.ebi.ac.uk/files/AF-${{g.uacc}}-F1-model_v6.cif`);
        if (!r.ok) r = await fetch(`https://alphafold.ebi.ac.uk/files/AF-${{g.uacc}}-F1-model_v4.cif`);
        cifTxt = await r.text();
      }}
      viewerTgt.clear();
      viewerTgt.removeAllSurfaces();
      tgtSurfOn = false;
      viewerTgt.addModel(cifTxt, 'cif');
      if (srcMode === 'af') {{
        viewerTgt.setStyle({{}}, {{
          cartoon: {{
            colorfunc: atom => {{
              const b = atom.b || 0;
              if (b >= 90) return '#1d4ed8';
              if (b >= 70) return '#38bdf8';
              if (b >= 50) return '#facc15';
              return '#fb923c';
            }}
          }}
        }});
      }} else {{
        viewerTgt.setStyle({{ hetflag: false }}, {{ cartoon: {{ color: 'spectrum' }} }});
        viewerTgt.setStyle({{ hetflag: true, not: {{ resn: ['HOH', 'WAT', 'SO4', 'GOL', 'EDO', 'PEG'] }} }},
                           {{ stick: {{ colorscheme: 'greenCarbon', radius: 0.28 }}, sphere: {{ scale: 0.28, opacity: 0.85 }} }});
      }}
      viewerTgt.zoomTo();
      viewerTgt.render();
      loadedTgtKey = key;
      document.getElementById('targetOverlayText').innerHTML =
        srcMode === 'af'
          ? `<strong><em>${{esc(sym)}}</em></strong> &bull; AlphaFold v6 (<code>${{esc(g.uacc)}}</code>, mean pLDDT=${{fmt(g.plddt,1)}}, disordered=${{fmt(g.dis,1)}}%) &bull; Blue &ge;90, Cyan 70–90, Gold 50–70, Orange &lt;50`
          : `<strong><em>${{esc(sym)}}</em></strong> &bull; Experimental RCSB PDB <code>${{esc(g.pdb)}}</code> (${{g.pdb_res ? g.pdb_res+' &Aring;' : 'Cryo-EM/X-ray'}}) &bull; Co-crystallized ligands in green sticks${{g.ic50 ? ' • Best ChEMBL=' + g.ic50 + ' nM (' + esc(g.lig||'') + ')' : ''}}`;
    }} catch (e) {{
      document.getElementById('targetOverlayText').textContent = '3D structure fetch error: ' + e.message;
    }}
  }}

  document.getElementById('ago2PdbSel').addEventListener('change', loadAgo2Structure);
  document.getElementById('btnAgoFull').addEventListener('click', () => {{ if (viewerAgo) {{ viewerAgo.zoomTo(); viewerAgo.render(); }} }});
  document.getElementById('btnAgoSeed').addEventListener('click', () => {{ if (viewerAgo) {{ viewerAgo.zoomTo({{ chain: 'B', resi: '2-8' }}); viewerAgo.render(); }} }});
  document.getElementById('btnAgoMid').addEventListener('click', () => {{ if (viewerAgo) {{ viewerAgo.zoomTo({{ chain: 'B', resi: '1-2' }}); viewerAgo.render(); }} }});
  document.getElementById('btnAgoSpin').addEventListener('click', () => {{ if (viewerAgo) {{ agoSpinning = !agoSpinning; viewerAgo.spin(agoSpinning ? 'y' : false); }} }});

  document.getElementById('molTargetSel').addEventListener('change', e => {{
    document.getElementById('customGene3d').value = '';
    curTargetSym = e.target.value;
    syncHash();
    updatePublicXrefBar(curMir, curTargetSym);
    loadTarget3DStructure();
  }});
  document.getElementById('molSourceSel').addEventListener('change', loadTarget3DStructure);
  document.getElementById('customGene3d').addEventListener('keydown', e => {{ if (e.key === 'Enter') loadTarget3DStructure(); }});
  document.getElementById('btnTgtReset').addEventListener('click', () => {{ if (viewerTgt) {{ viewerTgt.zoomTo(); viewerTgt.render(); }} }});
  document.getElementById('btnTgtSpin').addEventListener('click', () => {{ if (viewerTgt) {{ tgtSpinning = !tgtSpinning; viewerTgt.spin(tgtSpinning ? 'y' : false); }} }});
  document.getElementById('btnTgtSurface').addEventListener('click', () => {{
    if (!viewerTgt) return;
    if (tgtSurfOn) {{ viewerTgt.removeAllSurfaces(); tgtSurfOn = false; }}
    else {{ viewerTgt.addSurface($3Dmol.SurfaceType.VDW, {{ opacity: 0.28, color: '#e2e8f0' }}, {{ hetflag: false }}); tgtSurfOn = true; }}
    viewerTgt.render();
  }});

  // ============================================================================
  // TAB 3: UNCAPPED TARGETOME, DEPMAP CRISPR & CHEMBL PHARMACOLOGY (SORTABLE)
  // ============================================================================
  document.getElementById('btnLoadUncapped').addEventListener('click', async () => {{
    if (!curMir) return;
    const btn = document.getElementById('btnLoadUncapped');
    btn.textContent = 'Streaming & Decompressing .json.gz...';
    uncappedActiveForMir[curMir.id] = true;
    curTgtPage = 0;
    await renderDossier();
  }});

  document.getElementById('tgtSearchBox').addEventListener('input', async () => {{
    curTgtPage = 0;
    renderTargetsTab(await getActiveTargetsList(curMir));
  }});

  function renderTargetsTab(tgts) {{
    const m = curMir;
    const btnUnc = document.getElementById('btnLoadUncapped');
    const isUnc = !!uncappedActiveForMir[m.id] || tgts.length >= (m.n_val || 0);
    btnUnc.style.display = isUnc ? 'none' : 'inline-flex';
    btnUnc.textContent = `Load All ${{(m.n_val || 0).toLocaleString()}} Uncapped Validated Targets (.json.gz)`;
    document.getElementById('targetCountNote').textContent = isUnc
      ? `Complete uncapped human targetome active: all ${{tgts.length.toLocaleString()}} experimentally validated targets loaded.`
      : `Showing top ${{tgts.length.toLocaleString()}} biochemically & functionally ranked targets (of ${{(m.n_val || 0).toLocaleString()}} total validated pairs).`;

    const counts = {{
      all: tgts.length,
      t1: tgts.filter(t => t.str === 1).length,
      mda_ess: tgts.filter(t => ((GENES[t.sym]||{{}}).chr_mda ?? 0) <= -0.5).length,
      pan_ess: tgts.filter(t => ((GENES[t.sym]||{{}}).chr_pan ?? 0) <= -0.5).length,
      nm: tgts.filter(t => ((GENES[t.sym]||{{}}).ic50 ?? 99999) <= 100).length,
      ec: tgts.filter(t => !!(GENES[t.sym]||{{}}).ec).length,
      emp: tgts.filter(t => t.emp_fc !== undefined && t.emp_fc !== null).length,
      drg: tgts.filter(t => ((GENES[t.sym]||{{}}).n_drg || 0) > 0).length,
    }};
    document.getElementById('tgtSubPills').innerHTML = [
      ['all', `All (${{counts.all.toLocaleString()}})`],
      ['t1', `Tier-1 Reporter (${{counts.t1}})`],
      ['mda_ess', `MDA-MB-231 Essential (${{counts.mda_ess}})`],
      ['pan_ess', `PanCan Essential (${{counts.pan_ess}})`],
      ['nm', `ChEMBL <100 nM (${{counts.nm}})`],
      ['ec', `EC Enzymes (${{counts.ec}})`],
      ['emp', `Wet-Lab GSE140217 (${{counts.emp}})`],
      ['drg', `Approved Drugs (${{counts.drg}})`],
    ].map(([k, lbl]) => `<button class="chip ${{curTgtSubFlt===k?'active':''}}" data-tsub="${{k}}">${{lbl}}</button>`).join('');

    const q = document.getElementById('tgtSearchBox').value.trim().toLowerCase();
    let rows = tgts.filter(t => {{
      const g = GENES[t.sym] || {{}};
      if (curTgtSubFlt === 't1' && t.str !== 1) return false;
      if (curTgtSubFlt === 'mda_ess' && !((g.chr_mda ?? 0) <= -0.5)) return false;
      if (curTgtSubFlt === 'pan_ess' && !((g.chr_pan ?? 0) <= -0.5)) return false;
      if (curTgtSubFlt === 'nm' && !((g.ic50 ?? 99999) <= 100)) return false;
      if (curTgtSubFlt === 'ec' && !g.ec) return false;
      if (curTgtSubFlt === 'emp' && (t.emp_fc === undefined || t.emp_fc === null)) return false;
      if (curTgtSubFlt === 'drg' && !((g.n_drg || 0) > 0)) return false;
      if (!q) return true;
      return t.sym.toLowerCase().includes(q) || (g.pname && g.pname.toLowerCase().includes(q)) ||
             (g.ec && g.ec.toLowerCase().includes(q)) || (g.drugs && g.drugs.toLowerCase().includes(q)) ||
             (g.lig && g.lig.toLowerCase().includes(q)) || (g.bms && g.bms.toLowerCase().includes(q));
    }});

    const valOf = (t, col) => {{
      const g = GENES[t.sym] || {{}};
      if (col === 'sym') return t.sym;
      if (col === 'kd') return t.kd ?? 999999;
      if (col === 'tm0') return t.tm0 ?? 999;
      if (col === 'tp0') return (t.tp0 ?? g.tp0) ?? 9999;
      if (col === 'emp') return t.emp_fc ?? 99;
      if (col === 'chr_mda') return g.chr_mda ?? 99;
      if (col === 'ii') return g.ii ?? -1;
      if (col === 'ic50') return g.ic50 ?? 1e9;
      return t.rn ?? 999999;
    }};
    rows.sort((a, b) => {{
      const va = valOf(a, tgtSortCol), vb = valOf(b, tgtSortCol);
      const cmp = typeof va === 'string' ? va.localeCompare(vb) : (va - vb);
      return tgtSortAsc ? cmp : -cmp;
    }});

    const PAGE = 150;
    const totalPages = Math.max(1, Math.ceil(rows.length / PAGE));
    if (curTgtPage >= totalPages) curTgtPage = totalPages - 1;
    const pageRows = rows.slice(curTgtPage * PAGE, (curTgtPage + 1) * PAGE);

    document.getElementById('tgtPageControls').innerHTML = rows.length > PAGE
      ? `Showing ${{curTgtPage*PAGE+1}}–${{Math.min(rows.length,(curTgtPage+1)*PAGE)}} of ${{rows.length.toLocaleString()}} &nbsp;
         <button class="btn-subtle" id="pgPrev" ${{curTgtPage===0?'disabled':''}} style="height:25px;">&lsaquo; Prev</button>
         <button class="btn-subtle" id="pgNext" ${{curTgtPage>=totalPages-1?'disabled':''}} style="height:25px;">Next &rsaquo;</button>`
      : `${{rows.length.toLocaleString()}} matching validated targets`;

    const thCls = c => `sortable ${{tgtSortCol===c ? (tgtSortAsc ? 'sort-asc' : 'sort-desc') : ''}}`;
    document.getElementById('targetsTableWrap').innerHTML = `
      <table>
        <thead><tr>
          <th class="${{thCls('rn')}}" data-scol="rn">#</th>
          <th class="${{thCls('sym')}}" data-scol="sym">Target (UniProt)</th>
          <th class="${{thCls('kd')}}" data-scol="kd" data-term="kpi_ago2_kd">AGO2 K<sub>d,eff</sub> (&tau;)</th>
          <th class="${{thCls('tm0')}}" data-scol="tm0" data-term="kpi_halflives">mRNA t<sub>1/2</sub> (MCF-7)</th>
          <th class="${{thCls('tp0')}}" data-scol="tp0">SILAC Prot t<sub>1/2</sub></th>
          <th class="${{thCls('emp')}}" data-scol="emp" data-term="kpi_transfection">Wet-Lab HeLa</th>
          <th class="${{thCls('chr_mda')}}" data-scol="chr_mda" data-term="kpi_depmap">DepMap Chronos (MDA / Pan)</th>
          <th class="${{thCls('ii')}}" data-scol="ii" data-term="col_guruprasad">pI / II / EC (K<sub>m</sub>)</th>
          <th class="${{thCls('ic50')}}" data-scol="ic50" data-term="kpi_chembl">ChEMBL nM / Drugs / Biomarkers</th>
          <th>Actions</th>
        </tr></thead>
        <tbody>${{pageRows.map(t => {{
          const g = GENES[t.sym] || {{}};
          const cMda = g.chr_mda;
          const empStr = (t.emp_fc !== undefined && t.emp_fc !== null)
            ? `<strong>${{(100*Math.pow(2,t.emp_fc)).toFixed(1)}}%</strong> (${{fmt(t.emp_fc,2)}})`
            : '<span class="meta-note">—</span>';
          return `<tr>
            <td class="meta-note">${{t.rn}}</td>
            <td><strong><em>${{esc(t.sym)}}</em></strong> ${{t.str ? '<span class="tag tag-blue">Tier-1</span>' : ''}}<br><span class="meta-note">${{esc(g.uacc || 'ncRNA')}} &bull; ${{t.pmids||0}} PMIDs</span></td>
            <td><strong>${{fmt(t.kd,1)}} pM</strong><br><span class="meta-note">&tau;=${{fmt(t.dwell,0)}}s &bull; ${{t.mres||0}} MRE (${{t.n8||0}} 8m)</span></td>
            <td>${{fmt(t.tm0,2)}}&rarr;<strong>${{fmt(t.tm1,2)}}h</strong><br><span class="meta-note">MCF7: ${{fmt(g.tm_mcf7,2)}}h &bull; ARE:${{g.u_are||0}}</span></td>
            <td><strong>${{(t.tp0||g.tp0) ? fmt(t.tp0||g.tp0,1)+'h' : 'ncRNA'}}</strong><br><span class="meta-note">T<sub>50</sub>=${{fmt(t.t50,1)}}h</span></td>
            <td>${{empStr}}${{t.emp_te !== undefined ? `<br><span class="meta-note">&Delta;TE=${{fmt(t.emp_te,2)}}</span>` : ''}}</td>
            <td><strong style="color:${{(cMda??0)<=-0.5?'var(--crimson)':'inherit'}}">${{fmt(cMda,2)}}</strong> / ${{fmt(g.chr_pan,2)}}<br>${{g.ess ? '<span class="tag tag-red">Core Essential</span>' : ''}}</td>
            <td>pI ${{fmt(g.pI,1)}} &bull; II=${{fmt(g.ii,1)}}<br><span class="meta-note">${{g.ec ? 'EC '+esc(g.ec) : 'Non-enz'}} ${{g.km ? 'Km='+g.km+'µM' : ''}}</span></td>
            <td>${{g.ic50 !== undefined ? `<strong>${{g.ic50}} nM</strong> (pCh ${{fmt(g.pch,1)}})<br><span class="meta-note">${{esc(g.lig||'')}}</span>` : '<span class="meta-note">No ChEMBL</span>'}}${{g.n_drg ? `<br><span class="tag tag-green">${{g.n_drg}} Appr</span> <span class="meta-note">${{esc(g.drugs)}}</span>` : ''}}${{g.bms ? `<br><span class="meta-note">${{esc(g.bms)}}</span>` : ''}}</td>
            <td style="white-space:nowrap;">
              <button class="btn-subtle act-rk4" data-sym="${{esc(t.sym)}}" style="height:25px;padding:0 7px;font-size:11px;">RK4</button>
              <button class="btn-subtle act-3d" data-sym="${{esc(t.sym)}}" style="height:25px;padding:0 7px;font-size:11px;">3D</button>
            </td>
          </tr>`;
        }}).join('')}}</tbody>
      </table>
    `;
  }}

  document.getElementById('panel_targets').addEventListener('click', async e => {{
    const pill = e.target.closest('[data-tsub]');
    if (pill) {{ curTgtSubFlt = pill.dataset.tsub; curTgtPage = 0; renderTargetsTab(await getActiveTargetsList(curMir)); return; }}
    const th = e.target.closest('[data-scol]');
    if (th) {{
      const col = th.dataset.scol;
      if (tgtSortCol === col) tgtSortAsc = !tgtSortAsc; else {{ tgtSortCol = col; tgtSortAsc = true; }}
      renderTargetsTab(await getActiveTargetsList(curMir)); return;
    }}
    if (e.target.id === 'pgPrev') {{ curTgtPage = Math.max(0, curTgtPage - 1); renderTargetsTab(await getActiveTargetsList(curMir)); return; }}
    if (e.target.id === 'pgNext') {{ curTgtPage += 1; renderTargetsTab(await getActiveTargetsList(curMir)); return; }}
    const bRk = e.target.closest('.act-rk4');
    if (bRk) {{ curTargetSym = bRk.dataset.sym; await renderDossier(); activateTab('vc'); return; }}
    const b3d = e.target.closest('.act-3d');
    if (b3d) {{ curTargetSym = b3d.dataset.sym; loadedTgtKey = ''; await renderDossier(); activateTab('struct3d'); return; }}
  }});

  // ============================================================================
  // TAB 4: RNA THERMODYNAMICS, MULTI-COHORT HALF-LIVES & ZSWIM8 TDMD
  // ============================================================================
  function renderRnaTab(m, shard, topTgts) {{
    const tdPeaks = (shard.tdmd_peaks && shard.tdmd_peaks[m.id]) || [];
    const idx = (m.pre_seq && m.seq) ? m.pre_seq.indexOf(m.seq) : -1;
    const preHtml = m.pre_seq
      ? (idx >= 0 ? esc(m.pre_seq.slice(0, idx)) + '<span class="guide-hl">' + esc(m.pre_seq.slice(idx, idx + m.seq.length)) + '</span>' + esc(m.pre_seq.slice(idx + m.seq.length)) : esc(m.pre_seq))
      : 'Precursor hairpin coordinates unmapped.';

    document.getElementById('rnaContentCard').innerHTML = `
      <div class="card-head"><h2>Precursor Hairpin Thermodynamics (ViennaRNA 2.7.2), Multi-State Half-Lives &amp; Human ZSWIM8 TDMD</h2></div>
      <div class="seq-box">5'- ${{preHtml}} -3'  (${{m.pre_seq ? m.pre_seq.length : 0}} nt precursor, <em>${{esc(m.pre_id || m.hgnc)}}</em>)\\n    ${{esc(m.pre_ss || '')}}       (Turner-2004 MFE dot-bracket, 37 &deg;C)</div>
      <div class="metrics-grid">
        <div class="m-tile"><span class="m-lbl">Hairpin &Delta;G<sub>MFE</sub> / &Delta;G<sub>ens</sub></span><div class="m-val">${{fmt(m.pre_mfe,2)}} / ${{fmt(m.pre_ens,2)}}</div><div class="m-sub">kcal/mol &bull; Prob ${{m.pre_prob !== null ? fmt(m.pre_prob*100,1)+'%' : '—'}}</div></div>
        <div class="m-tile"><span class="m-lbl">Stem / Apical Loop / Diversity</span><div class="m-val">${{m.pre_bp||0}} bp / ${{m.pre_loop||0}} nt</div><div class="m-sub">Diversity ${{fmt(m.pre_div,2)}} bp &bull; UG:${{m.mot_ug?'Y':'N'}} CNNC:${{m.mot_cnnc?'Y':'N'}}</div></div>
        <div class="m-tile"><span class="m-lbl">3'-Tailing &amp; Trimming (GSE72655)</span><div class="m-val">U:${{fmt(m.tail_u,1)}}% A:${{fmt(m.tail_a,1)}}%</div><div class="m-sub">Trimmed: ${{fmt(m.tail_trim,1)}}% &bull; Non-templ: ${{fmt(m.tail_nt,1)}}%</div></div>
        <div class="m-tile"><span class="m-lbl">4sU / 5-EU Quiescent / Dividing</span><div class="m-val">${{fmt(m.hl_4su,1)}} / ${{fmt(m.hl_g0,1)}} / ${{fmt(m.hl_div,1)}} h</div><div class="m-sub">ESC: ${{fmt(m.hl_esc,1)}} h &bull; Cyrano-KO: ${{fmt(m.hl_cyr,1)}} h</div></div>
        <div class="m-tile"><span class="m-lbl">ZSWIM8-KD log2FC (MDA / 8-BC / Fib)</span><div class="m-val">${{fmt(m.tdmd_mda,2)}} / ${{fmt(m.tdmd_bc,2)}} / ${{fmt(m.tdmd_fib,2)}}</div><div class="m-sub">Acceleration: ${{fmt(m.tdmd_mult,2)}}x</div></div>
      </div>

      <h3 style="font-size:14.5px;margin:16px 0 8px;">Endogenous Human AGO2-Chimeric TDMD Trigger Peaks (TNBC SUM159 CLASH / ZSWIM8-KD, GSE263552)</h3>
      ${{tdPeaks.length === 0
        ? `<div class="meta-note" style="margin-bottom:14px;">No ZSWIM8-enriched chimeric trigger peaks detected in SUM159 for ${{esc(m.id)}}.</div>`
        : `<div class="table-wrap" style="margin-bottom:16px;"><table><thead><tr><th>Trigger Gene</th><th>Region</th><th>GRCh38 Coordinate</th><th>Chimeric Reads (CTRL &rarr; ZSWIM8-KD)</th><th>log2FC</th><th>-log10(p)</th></tr></thead><tbody>` +
          tdPeaks.map(p => `<tr><td><strong><em>${{esc(p.gene)}}</em></strong></td><td>${{esc(p.feat)}}</td><td><code>${{esc(p.chrom)}}:${{p.st ? p.st.toLocaleString() : ''}}</code></td><td>${{fmt(p.ctrl,1)}} &rarr; <strong>${{fmt(p.z8kd,1)}}</strong></td><td><strong>${{fmt(p.lfc,2)}}</strong></td><td>${{fmt(p.nlp,2)}}</td></tr>`).join('') +
          `</tbody></table></div>`}}

      <h3 style="font-size:14.5px;margin:14px 0 8px;">9-Lineage Target mRNA Half-Lives &amp; 4-Lineage Primary Human SILAC Protein Half-Lives</h3>
      <div class="table-wrap"><table>
        <thead><tr><th>Target</th><th>Consensus &rarr; +miR</th><th>MCF-7 Breast 4sU</th><th>HeLa / K562 / HEK293</th><th>A549 / HepG2 / H1-ESC</th><th>Primary B / NK / Hep / Mono SILAC</th></tr></thead>
        <tbody>${{topTgts.map(t => {{
          const g = GENES[t.sym] || {{}};
          return `<tr><td><strong><em>${{esc(t.sym)}}</em></strong></td><td>${{fmt(t.tm0,2)}} &rarr; <strong>${{fmt(t.tm1,2)}} h</strong></td><td><strong>${{fmt(g.tm_mcf7,2,' h')}}</strong></td><td>${{fmt(g.tm_hela,1)}} / ${{fmt(g.tm_k562,1)}} / ${{fmt(g.tm_hek,1)}} h</td><td>${{fmt(g.tm_a549,1)}} / ${{fmt(g.tm_hepg2,1)}} / ${{fmt(g.tm_esc,1)}} h</td><td>${{fmt(g.tp_bc,1)}} / ${{fmt(g.tp_nk,1)}} / ${{fmt(g.tp_hep,1)}} / ${{fmt(g.tp_mono,1)}} h</td></tr>`;
        }}).join('')}}</tbody>
      </table></div>
    `;
  }}

  // ============================================================================
  // TAB 5: 32 TCGA CANCERS, 20 ORGANS & ENCODE/REMAP CHIP-SEQ REGULOME
  // ============================================================================
  function renderTcgaAndRegTab(m, shard) {{
    const tcga = (shard.tcga && shard.tcga[m.id]) || [];
    const orgs = (shard.organs && shard.organs[m.id]) || [];
    const regs = (shard.regulome && shard.regulome[m.hgnc]) || [];

    document.getElementById('tcgaContentCard').innerHTML = `
      <div class="card-head"><h2>32 TCGA PanCanAtlas Cancer Cohorts, 20 Normal Human Solid Organs &amp; ChIP-seq Feedback Regulome</h2></div>
      ${{orgs.length ? `<div style="margin-bottom:12px;"><strong>20 Non-Diseased Human Organs (median log2 RPM):</strong> ` + orgs.slice(0,14).map(o => `<span class="tag" style="margin:2px;">${{esc(o.org)}}: ${{fmt(o.med,2)}}</span>`).join('') + `</div>` : ''}}
      ${{tcga.length === 0
        ? `<div class="meta-note" style="margin-bottom:16px;">${{esc(m.id)}} is below the 743-miRNA TCGA PanCanAtlas matrix threshold (MDA-MB-231=${{fmt(m.mda_tpm,1)}} TPM).</div>`
        : `<div class="table-wrap" style="margin-bottom:18px;"><table><thead><tr><th>TCGA Cohort</th><th>Tumor / Normal N</th><th>Tumor log2RPM</th><th>log2FC (T vs N)</th><th>FDR q</th><th>HM450 CpG &rho;</th><th>GISTIC CNA &rho;</th><th>Stage IV-I</th><th>Cox OS HR (FDR q)</th></tr></thead><tbody>` +
          tcga.map(c => `<tr><td><strong>${{esc(c.ct)}}</strong></td><td>${{c.nt}} / ${{c.nn}}</td><td>${{fmt(c.med_t,2)}}</td><td style="color:${{c.fc>0.5?'var(--crimson)':(c.fc<-0.5?'var(--accent)':'inherit')}};font-weight:600;">${{fmt(c.fc,2)}}</td><td>${{fmt(c.fc_q,4)}}</td><td>${{fmt(c.cpg_r,2)}}</td><td>${{fmt(c.cna_r,2)}}</td><td>${{fmt(c.st41,2)}}</td><td style="color:${{c.hr>1&&c.hr_q<0.05?'var(--crimson)':(c.hr<1&&c.hr_q<0.05?'var(--emerald)':'inherit')}}">${{c.hr ? fmt(c.hr,2)+' (q='+fmt(c.hr_q,4)+')' : '—'}}</td></tr>`).join('') +
          `</tbody></table></div>`}}

      <h3 style="font-size:14.5px;margin:14px 0 8px;">Upstream ENCODE / ReMap 2022 ChIP-seq Regulators &amp; Direct Chromatin Feedback Circuits (<em>${{esc(m.hgnc)}}</em>)</h3>
      ${{regs.length === 0
        ? `<div class="meta-note">No ChIP-seq peaks mapped within [-10 kb, +4 kb] of <em>${{esc(m.hgnc)}}</em>.</div>`
        : `<div class="table-wrap"><table><thead><tr><th>Upstream TF</th><th>Circuit Class</th><th>JASPAR 2024</th><th>ENCODE / ReMap Peaks</th><th>Min TSS Distance</th><th>TCGA &rho;(TF, miR)</th><th>TF Protein t<sub>1/2</sub> &amp; Chronos</th></tr></thead><tbody>` +
          regs.map(r => {{
            const g = GENES[r.tf] || {{}};
            return `<tr><td><strong>${{esc(r.tf)}}</strong></td><td>${{r.fb ? (r.fb_str ? '<span class="tag tag-purple">TIER-1 FEEDBACK</span>' : '<span class="tag tag-blue">CHROMATIN FEEDBACK</span>') : '<span class="tag">Upstream ChIP</span>'}}</td><td><code>${{esc(r.jaspar||'—')}}</code></td><td>${{r.enc}} / ${{r.rem}} (${{r.bio}} cell types)</td><td>${{r.dist !== null ? r.dist.toLocaleString()+' bp' : '—'}}</td><td>${{fmt(r.rho,3)}}</td><td class="meta-note">t<sub>1/2</sub>=${{g.tp0?fmt(g.tp0,1)+'h':'—'}} &bull; Chronos=${{fmt(g.chr_pan,2)}}</td></tr>`;
          }}).join('') + `</tbody></table></div>`}}
    `;
  }}

  // ============================================================================
  // TAB 6: CLIENT-SIDE DYNAMIC EXPERIMENTAL LAB BENCH (RT-qPCR, SMALL-RNA, ORA)
  // ============================================================================
  const SAMPLE_QPCR = `gene\tddCt_24h\tlog2FC_mRNA_24h\tprotein_pct_38h\tassay_note
TGFBR1\t0.88\t-0.88\t56.4\tDirect hsa-miR-130a-3p target (canonical 3'-UTR MRE + 0.14 nM ALK5 kinase)
TGFBR2\t0.79\t-0.79\t61.2\tDirect hsa-miR-130a-3p target (TGF-beta receptor II)
SMAD4\t0.84\t-0.84\t58.9\tDirect Tier-1 reporter-validated hsa-miR-130a-3p target
PTEN\t0.74\t-0.74\t64.5\tDirect Tier-1 reporter-validated hsa-miR-130a-3p target
ESR1\t0.92\t-0.92\t52.0\tDirect Tier-1 reporter-validated hsa-miR-130a-3p target
YAP1\t0.68\t-0.68\t68.1\tDirect Hippo co-activator target
MET\t0.71\t-0.71\t66.8\tDirect receptor tyrosine kinase target
SMAD3\t0.22\t-0.22\t78.4\tDownstream R-SMAD signaling partner coupled via TGFBR1/2 kinase attenuation
VIM\t0.31\t-0.31\t74.2\tDownstream mesenchymal intermediate filament readout`;

  const SAMPLE_SMALLRNA = `mirna_id\trpm
hsa-miR-21-5p\t48250.4
hsa-miR-21-3p\t612.8
hsa-miR-130a-3p\t1840.2
hsa-miR-130a-5p\t74.5
hsa-let-7a-5p\t19420.0
hsa-let-7a-3p\t215.3
hsa-miR-155-5p\t3120.6
hsa-miR-155-3p\t92.1
hsa-miR-7-5p\t145.0
hsa-miR-7-1-3p\t88.4
hsa-miR-29b-3p\t920.5
hsa-miR-29b-1-5p\t112.0
hsa-miR-30c-5p\t2410.8
hsa-miR-30c-1-3p\t164.2
hsa-miR-221-3p\t6840.0
hsa-miR-221-5p\t310.4
hsa-miR-451a\t410.2
hsa-miR-144-5p\t95.6`;

  const SAMPLE_ORA = `TGFBR1\\nTGFBR2\\nSMAD4\\nPTEN\\nESR1\\nBMPR2\\nRUNX3\\nPPARG\\nYAP1\\nMET\\nMEOX2\\nHOXA5\\nVGLL4\\nDICER1\\nZEB1`;

  function loadSampleForBench() {{
    document.getElementById('benchQpcrControls').style.display = benchMode === 'qpcr' ? 'flex' : 'none';
    document.getElementById('benchTextarea').value = benchMode === 'qpcr' ? SAMPLE_QPCR : (benchMode === 'smallrna' ? SAMPLE_SMALLRNA : SAMPLE_ORA.replace(/\\\\n/g, '\\n'));
    runDynamicBench();
  }}

  document.getElementById('benchModeGroup').addEventListener('click', e => {{
    const b = e.target.closest('.seg-btn');
    if (!b) return;
    document.querySelectorAll('#benchModeGroup .seg-btn').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    benchMode = b.dataset.bmode;
    loadSampleForBench();
  }});
  document.getElementById('btnLoadSampleBench').addEventListener('click', loadSampleForBench);
  document.getElementById('btnRunBench').addEventListener('click', runDynamicBench);
  document.getElementById('benchFileInput').addEventListener('change', e => {{
    const f = e.target.files && e.target.files[0];
    if (!f) return;
    const rdr = new FileReader();
    rdr.onload = () => {{ document.getElementById('benchTextarea').value = String(rdr.result || ''); runDynamicBench(); }};
    rdr.readAsText(f);
  }});

  // Exact Lanczos log-gamma for browser hypergeometric ORA
  function lgamma(z) {{
    const g = 7;
    const p = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313,
               -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
    if (z < 0.5) return Math.log(Math.PI) - Math.log(Math.sin(Math.PI * z)) - lgamma(1 - z);
    z -= 1;
    let x = p[0];
    for (let i = 1; i < g + 2; i++) x += p[i] / (z + i);
    const t = z + g + 0.5;
    return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
  }}
  const logChoose = (n, k) => (k < 0 || k > n) ? -Infinity : lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1);
  function hypergeomSF(k, N, K, n) {{
    if (k <= 0) return 1.0;
    const mk = Math.min(K, n);
    if (k > mk) return 0.0;
    const den = logChoose(N, n);
    const terms = [];
    for (let x = k; x <= mk; x++) terms.push(logChoose(K, x) + logChoose(N - K, n - x) - den);
    const mx = Math.max(...terms);
    return Math.min(1.0, Math.max(0.0, Math.exp(mx) * terms.reduce((a, b) => a + Math.exp(b - mx), 0)));
  }}

  function parseDelimitedText(txt) {{
    const lines = txt.trim().split(/\\r?\\n/).filter(Boolean);
    if (lines.length < 2) return [];
    const delim = lines[0].includes('\\t') ? '\\t' : ',';
    const hdr = lines[0].split(delim).map(s => s.trim());
    return lines.slice(1).map(ln => {{
      const vals = ln.split(delim);
      const obj = {{}};
      hdr.forEach((h, i) => {{ obj[h] = (vals[i] || '').trim(); }});
      return obj;
    }});
  }}

  async function runDynamicBench() {{
    const txt = document.getElementById('benchTextarea').value.trim();
    const outEl = document.getElementById('benchOutput');
    if (!txt) {{ outEl.innerHTML = '<div class="meta-note">Paste or upload experimental records above.</div>'; return; }}

    if (benchMode === 'qpcr') {{
      const mirQuery = document.getElementById('benchMirInput').value.trim();
      const m = INDEX.mirnas.find(x => x.id.toLowerCase() === mirQuery.toLowerCase()) || curMir;
      const ctx = document.getElementById('benchCtxSel').value;
      const dose = document.getElementById('benchDoseSel').value;
      const allT = await ensureFullTargets(m.id, m.shard);
      const tMap = {{}};
      allT.forEach(t => {{ tMap[t.sym.toUpperCase()] = t; }});

      const rows = parseDelimitedText(txt);
      let sq = 0, nSq = 0;
      const resRows = rows.map(r => {{
        const sym = (r.gene || r.symbol || r.Gene || r.target || '').toUpperCase();
        const g = GENES[sym] || {{}};
        const t = tMap[sym];
        const isVal = !!t;
        const tUse = t || {{ sym, kd: 220, tm0: g.tm0 || 4.5, tp0: g.tp0 || 20.0, alpha: 0.12, beta: 0.03 }};
        const sim = integrateRK4(m, tUse, g, ctx, dose, 'wt', 0.5, 150);
        const idxAt = h => Math.min(sim.ts.length - 1, Math.round(h / 0.05));
        const predM24 = sim.mArr[idxAt(24)], predP38 = sim.isProt ? sim.pArr[idxAt(38)] : null, predP72 = sim.isProt ? sim.pArr[idxAt(72)] : null;

        let obsL2 = null;
        if (r.log2FC_mRNA_24h !== undefined && r.log2FC_mRNA_24h !== '') obsL2 = parseFloat(r.log2FC_mRNA_24h);
        else if (r.ddCt_24h !== undefined && r.ddCt_24h !== '') obsL2 = -parseFloat(r.ddCt_24h);
        const obsM24 = (obsL2 !== null && !Number.isNaN(obsL2)) ? 100.0 * Math.pow(2, obsL2) : null;
        const obsP38 = (r.protein_pct_38h !== undefined && r.protein_pct_38h !== '') ? parseFloat(r.protein_pct_38h) : null;
        const resid = obsM24 !== null ? (predM24 - obsM24) : null;
        if (resid !== null) {{ sq += resid * resid; nSq++; }}

        let diag = 'Direct AGO2-RISC MRE repression concordant';
        if (isVal && (sim.tp0 || 0) >= 24) diag = `Slow-turnover protein (t1/2=${{fmt(sim.tp0,1)}}h): assay WB/IFA at 48–72h`;
        else if (!isVal && obsM24 !== null && obsM24 < 82) diag = 'Indirect downstream signaling/transcriptional readout (no direct MRE)';
        return {{ sym, isVal, kd: isVal ? sim.kd : null, obsM24, predM24, resid, obsP38, predP38, predP72, g, diag }};
      }});
      const rmse = nSq ? Math.sqrt(sq / nSq).toFixed(1) : '—';
      outEl.innerHTML = `
        <div class="table-guide">
          <span><strong>Coupled RK4 Concordance (${{esc(m.id)}}, ${{esc(ctx)}}, ${{esc(dose)}}):</strong> Profiled <strong>${{resRows.length}}</strong> experimental genes &bull; 24 h mRNA RMSE = <strong>${{rmse}}%</strong></span>
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>Gene</th><th>Target Class</th><th>AGO2 K<sub>d</sub></th><th>Obs 24h mRNA</th><th>RK4 Pred 24h mRNA (&Delta;)</th><th>Obs 38h Prot</th><th>RK4 Pred 38h / 72h Prot</th><th>MDA-MB-231 Chronos</th><th>ChEMBL Lead</th><th>Kinetic Diagnosis</th></tr></thead>
          <tbody>${{resRows.map(r => `<tr>
            <td><strong><em>${{esc(r.sym)}}</em></strong></td>
            <td>${{r.isVal ? '<span class="tag tag-blue">Direct Validated</span>' : '<span class="tag tag-amber">Downstream / Indirect</span>'}}</td>
            <td>${{r.kd ? fmt(r.kd,1)+' pM' : '—'}}</td>
            <td><strong>${{r.obsM24 !== null ? r.obsM24.toFixed(1)+'%' : '—'}}</strong></td>
            <td>${{r.predM24.toFixed(1)}}% (${{r.resid !== null ? (r.resid>=0?'+':'')+r.resid.toFixed(1)+'%' : '—'}})</td>
            <td>${{r.obsP38 !== null ? r.obsP38.toFixed(1)+'%' : '—'}}</td>
            <td>${{r.predP38 !== null ? r.predP38.toFixed(1)+'% / '+r.predP72.toFixed(1)+'%' : 'ncRNA'}}</td>
            <td style="color:${{(r.g.chr_mda??0)<=-0.5?'var(--crimson)':'inherit'}};font-weight:600;">${{fmt(r.g.chr_mda,2)}}</td>
            <td>${{r.g.ic50 !== undefined ? r.g.ic50+' nM ('+esc(r.g.lig||'')+')' : '—'}}</td>
            <td class="meta-note">${{esc(r.diag)}}</td>
          </tr>`).join('')}}</tbody>
        </table></div>
      `;
    }} else if (benchMode === 'smallrna') {{
      const rows = parseDelimitedText(txt);
      const rpm = {{}};
      rows.forEach(r => {{
        const id = (r.mirna_id || r.mature_mirna_id || r.miRNA || '').toLowerCase();
        const v = parseFloat(r.rpm || r.RPM || r.tpm || r.TPM || '0');
        if (id && !Number.isNaN(v)) rpm[id] = v;
      }});
      const stems = {{}};
      Object.entries(rpm).forEach(([k, v]) => {{
        const mt = k.match(/^(hsa-(?:mir|let-7)[a-z0-9-]+)-(5p|3p)$/i);
        if (mt) {{ stems[mt[1]] = stems[mt[1]] || {{}}; stems[mt[1]][mt[2].toLowerCase()] = v; }}
      }});
      const dups = [];
      let s5 = 0, stot = 0;
      Object.entries(stems).forEach(([st, a]) => {{
        if (a['5p'] !== undefined && a['3p'] !== undefined && (a['5p'] + a['3p']) >= 10) {{
          s5 += a['5p']; stot += (a['5p'] + a['3p']);
          dups.push({{ st, r5: a['5p'], r3: a['3p'], l2: Math.log2((a['5p']+1)/(a['3p']+1)) }});
        }}
      }});
      const m451 = rpm['hsa-mir-451a'], m144 = rpm['hsa-mir-144-5p'];
      const agoCtrl = (m451 !== undefined && m144 !== undefined) ? Math.log2((m451+1)/(m144+1)).toFixed(2) : '—';
      outEl.innerHTML = `
        <div class="metrics-grid">
          <div class="m-tile"><span class="m-lbl">Detected Mature Strands</span><div class="m-val">${{Object.keys(rpm).length}}</div></div>
          <div class="m-tile"><span class="m-lbl">Expressed 5p:3p Duplexes</span><div class="m-val">${{dups.length}}</div></div>
          <div class="m-tile"><span class="m-lbl">Global 5p Arm Fraction</span><div class="m-val">${{stot > 0 ? ((s5/stot)*100).toFixed(1)+'%' : '—'}}</div></div>
          <div class="m-tile"><span class="m-lbl">AGO2-Slicer log2(miR-451a/144)</span><div class="m-val">${{agoCtrl}}</div></div>
        </div>
        <div class="table-wrap"><table><thead><tr><th>Canonical Hairpin</th><th>5p Arm RPM</th><th>3p Arm RPM</th><th>Within-Duplex log2((5p+1)/(3p+1))</th></tr></thead><tbody>` +
        dups.map(d => `<tr><td><strong>${{esc(d.st)}}</strong></td><td>${{d.r5.toFixed(1)}}</td><td>${{d.r3.toFixed(1)}}</td><td><strong>${{d.l2.toFixed(3)}}</strong></td></tr>`).join('') +
        `</tbody></table></div>`;
    }} else {{
      const sets = await ensureGmt();
      const qGenes = Array.from(new Set(txt.split(/[\\s,;]+/).map(s => s.trim().toUpperCase()).filter(Boolean)));
      const hits = [];
      sets.forEach(gs => {{
        const sSet = new Set(gs.genes.map(x => x.toUpperCase()));
        const ov = qGenes.filter(x => sSet.has(x));
        if (ov.length > 0) {{
          const K = sSet.size, n = qGenes.length, k = ov.length, N = 19888;
          const p = hypergeomSF(k, N, K, n);
          const fe = k / Math.max(1e-9, (n * K) / N);
          hits.push({{ id: gs.id, desc: gs.desc, k, K, fe, p, ov }});
        }}
      }});
      hits.sort((a, b) => a.p - b.p || b.fe - a.fe);
      const mTests = Math.max(1, sets.length);
      let prevQ = 1.0;
      for (let i = hits.length - 1; i >= 0; i--) {{
        prevQ = Math.min(prevQ, (hits[i].p * mTests) / (i + 1));
        hits[i].fdr = prevQ;
      }}
      const top = hits.slice(0, 18);
      const maxNlp = Math.max(2, ...top.map(h => -Math.log10(Math.max(h.fdr, 1e-20))));
      outEl.innerHTML = `
        <div class="table-guide"><span>Exact Log-Gamma Hypergeometric ORA across <strong>${{sets.length}}</strong> HumanMiRNomeAtlas .GMT sets (${{qGenes.length}} query genes, universe N = 19,888)</span></div>
        <div style="margin-bottom:12px;">${{top.slice(0, 8).map(h => {{
          const w = Math.min(100, (-Math.log10(Math.max(h.fdr, 1e-20)) / maxNlp) * 100);
          return `<div class="enrichr-row"><div class="enrichr-fill" style="width:${{w.toFixed(1)}}%"></div><span class="enrichr-lbl"><strong>${{esc(h.id.replace('HumanMiRNomeAtlas_',''))}}</strong> (k=${{h.k}}/${{h.K}}, ${{h.fe.toFixed(1)}}x)</span><span class="enrichr-val">FDR = ${{h.fdr.toExponential(2)}}</span></div>`;
        }}).join('')}}</div>
        <div class="table-wrap"><table><thead><tr><th>Gene Set (.GMT)</th><th>Overlap</th><th>Fold Enr</th><th>Exact p-value</th><th>BH-FDR q</th><th>Overlapping Human Genes</th></tr></thead><tbody>` +
        top.map(h => `<tr><td><strong>${{esc(h.id)}}</strong><br><span class="meta-note">${{esc(h.desc)}}</span></td><td>${{h.k}} / ${{h.K}}</td><td>${{h.fe.toFixed(2)}}x</td><td>${{h.p.toExponential(2)}}</td><td><strong>${{h.fdr.toExponential(2)}}</strong></td><td class="meta-note">${{esc(h.ov.join(', '))}}</td></tr>`).join('') +
        `</tbody></table></div>`;
    }}
  }}

  renderDirList();
  await renderDossier();
}})();
</script>
</body>
</html>
"""
    (DOCS_DIR / "index.html").write_text(html_out, encoding="utf-8")
    print("[OK] Built docs/index.html, docs/manifest.webmanifest, and docs/.nojekyll.")


if __name__ == "__main__":
    main()
