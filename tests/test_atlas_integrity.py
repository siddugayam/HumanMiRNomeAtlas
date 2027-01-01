#!/usr/bin/env python3
"""
Automated Clean-Room Integrity, SHA-256 Checksum, Path-Hygiene, Biochemical Unit,
Uncapped Targetome, CLI & Coupled RK4 ODE Unit Test Suite for HumanMiRNomeAtlas (v3.0.0).
Runs using only the Python >= 3.9 standard library (`python3 -m unittest discover -s tests -v`).
"""
import csv
import gzip
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from humanmirnomeatlas import AtlasClient
from humanmirnomeatlas.profiler import profile_qpcr_rows, run_hypergeometric_ora
from humanmirnomeatlas.virtual_cell import simulate_coupled_rk4


class TestHumanMiRNomeAtlasIntegrity(unittest.TestCase):
    def test_01_snapshot_manifest_sha256_all_files(self):
        manifest_path = REPO_ROOT / "data" / "snapshot_manifest.json"
        self.assertTrue(manifest_path.exists(), "Missing data/snapshot_manifest.json")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(manifest.get("files", [])), 10)
        for item in manifest["files"]:
            fp = REPO_ROOT / item["path"]
            self.assertTrue(fp.exists(), f"Missing tracked file: {item['path']}")
            digest = hashlib.sha256(fp.read_bytes()).hexdigest()
            self.assertEqual(digest, item["sha256"], f"SHA-256 mismatch for {item['path']}")

    def test_02_core_mirnome_dimensions_and_physical_units(self):
        client = AtlasClient(repo_root=REPO_ROOT)
        idx = client.get_index()
        mirnas = idx["mirnas"]
        self.assertEqual(len(mirnas), 2789)

        m130 = client.get_mirna("hsa-miR-130a-3p")
        self.assertIsNotNone(m130)
        self.assertEqual(m130["seed"], "AGUGCAA")
        self.assertLess(m130["pre_mfe"], -15.0)
        self.assertGreater(m130["hl"], 1.0)

        genes = client.get_genes_biochem()
        self.assertGreaterEqual(len(genes), 18000)
        tgfbr1 = genes.get("TGFBR1")
        self.assertIsNotNone(tgfbr1)
        # Verify physical-hour mRNA half-life (> 0.3 h and < 50 h) and sub-100 nM ChEMBL potency
        self.assertGreater(tgfbr1["tm0"], 0.3)
        self.assertLess(tgfbr1["tm0"], 50.0)
        self.assertLessEqual(tgfbr1["ic50"], 10.0)
        self.assertIsNotNone(tgfbr1.get("chr_pan"))

    def test_03_uncapped_targetome_shards_and_tgfbr1_ranking(self):
        client = AtlasClient(repo_root=REPO_ROOT)
        top_tgts = client.get_targets("hsa-miR-130a-3p", uncapped=False)
        top_syms = {t["sym"] for t in top_tgts}
        self.assertIn("TGFBR1", top_syms, "TGFBR1 must be present in hsa-miR-130a-3p primary ranked targets")
        self.assertIn("SMAD4", top_syms)
        self.assertIn("PTEN", top_syms)

        uncapped_tgts = client.get_targets("hsa-miR-130a-3p", uncapped=True)
        self.assertEqual(len(uncapped_tgts), 5506)

    def test_04_coupled_rk4_virtual_cell_and_wetlab_benchmarks(self):
        client = AtlasClient(repo_root=REPO_ROOT)
        m155 = client.get_mirna("hsa-miR-155-5p")
        self.assertIsNotNone(m155)
        tgts = client.get_targets("hsa-miR-155-5p", uncapped=False)
        self.assertGreater(len(tgts), 20)
        # Verify GSE140217 empirical HeLa transfection fold-change is attached on hsa-miR-155-5p targets
        emp_annotated = [t for t in tgts if t.get("emp_fc") is not None]
        self.assertGreaterEqual(len(emp_annotated), 5)

        genes = client.get_genes_biochem()
        t0 = emp_annotated[0]
        sim = simulate_coupled_rk4(m155, t0, genes.get(t0["sym"], {}), context="hela", mode="mimic2p5")
        self.assertLess(sim["snapshots"]["24h"]["mRNA_pct"], 100.0)
        self.assertIsNotNone(sim["empirical_wetlab_benchmark"]["gse140217_hela_mrna_remaining_pct"])

    def test_05_dynamic_profiler_and_cli_entrypoints(self):
        client = AtlasClient(repo_root=REPO_ROOT)
        sample_tsv = REPO_ROOT / "docs" / "examples" / "sample_mdamb231_qpcr_ifa.tsv"
        with open(sample_tsv, encoding="utf-8") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        prof = profile_qpcr_rows(rows, "hsa-miR-130a-3p", client, context="breast", mode="mimic2p5")
        self.assertEqual(prof["genes_profiled"], len(rows))
        self.assertIsNotNone(prof["rmse_24h_mrna_pct"])

        ora_hits = run_hypergeometric_ora(["TGFBR1", "TGFBR2", "SMAD4", "PTEN", "ESR1", "YAP1", "MET"], client.get_gmt_sets())
        self.assertGreater(len(ora_hits), 0)
        self.assertLess(ora_hits[0]["p_value"], 0.05)

        p = subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "query_mirna.py"), "hsa-miR-130a-3p", "--target", "TGFBR1", "--json"], capture_output=True, text=True, check=True)
        payload = json.loads(p.stdout)
        self.assertEqual(payload["mirna"]["id"], "hsa-miR-130a-3p")
        self.assertEqual(payload["target_symbol"], "TGFBR1")

    def test_06_no_hardcoded_paths_or_workstation_identifiers(self):
        # Construct forbidden tokens dynamically so this test file itself stays clean
        forbidden_hosts = "|".join(["a40" + "00", "rt" + "x", "bee" + "rus", "nvi" + "dia"])
        hw_pat = re.compile(rf"\b({forbidden_hosts})\b", re.I)
        path_pat = re.compile(r"(?<![A-Za-z0-9_.])/(?:Users|home)/[A-Za-z0-9_.-]+")

        text_exts = {".py", ".R", ".md", ".html", ".json", ".cff", ".yml", ".yaml", ".toml", ".gmt", ".tsv"}
        for p in REPO_ROOT.rglob("*"):
            if ".git" in p.parts or "__pycache__" in p.parts or "vendor" in p.parts or not p.is_file():
                continue
            self.assertIsNone(hw_pat.search(p.name), f"Workstation identifier in filename: {p}")
            if p.suffix in text_exts and p.stat().st_size < 15_000_000:
                txt = p.read_text(encoding="utf-8", errors="ignore")
                self.assertIsNone(path_pat.search(txt), f"Local filesystem path leaked in {p.relative_to(REPO_ROOT)}")
                self.assertIsNone(hw_pat.search(txt), f"Workstation hostname leaked in {p.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    unittest.main()
