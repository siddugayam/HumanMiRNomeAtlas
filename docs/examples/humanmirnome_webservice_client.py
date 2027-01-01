#!/usr/bin/env python3
"""
HumanMiRNomeAtlas (v3.0.0) — Modifiable Python Web-Services Client Template
===========================================================================
Demonstrates programmatic HTTPS access to the CORS-open HumanMiRNomeAtlas v3
REST JSON, Gzipped Uncapped Targetome, and .GMT Web Services (zero external
packages required; Python >= 3.9 standard library).

Usage:
    python3 humanmirnome_webservice_client.py
    python3 humanmirnome_webservice_client.py --mirna hsa-miR-155-5p --target SOCS1
"""
import argparse
import gzip
import hashlib
import json
import urllib.request

BASE_URL = "https://siddugayam.github.io/HumanMiRNomeAtlas"


def fetch_json(rel_path: str) -> dict:
    url = f"{BASE_URL}/{rel_path.lstrip('/')}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "HumanMiRNomeClient/3.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        raw = resp.read()
    if rel_path.endswith(".gz"):
        raw = gzip.decompress(raw)
    return json.loads(raw.decode("utf-8"))


def fetch_text(rel_path: str) -> str:
    url = f"{BASE_URL}/{rel_path.lstrip('/')}"
    with urllib.request.urlopen(url, timeout=25) as resp:
        return resp.read().decode("utf-8")


def shard_of(mirna_id: str) -> str:
    return f"{int(hashlib.md5(mirna_id.encode('utf-8')).hexdigest()[:8], 16) % 64:02d}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Query HumanMiRNomeAtlas v3 CORS Web Services")
    ap.add_argument("--mirna", default="hsa-miR-130a-3p", help="Mature human miRNA ID (default: hsa-miR-130a-3p)")
    ap.add_argument("--target", default="TGFBR1", help="Target HGNC symbol (default: TGFBR1)")
    args = ap.parse_args()

    api_idx = fetch_json("api/v3/index.json")
    print(f"[1] Connected to {api_idx['resource']} ({api_idx['version']}) — {api_idx['counts']['mature_mirnas']} mature miRNAs")

    idx = fetch_json("data/index_mirnas.json")
    m = next((x for x in idx["mirnas"] if x["id"].lower() == args.mirna.lower()), idx["mirnas"][0])
    sid = shard_of(m["id"])
    print(f"[2] {m['id']} ({m['hgnc']}, {m['chrom']}): Seed={m['seed']}, 8mer Kd={m['kd8']} pM, t1/2={m['hl']} h ({m['hl_tier']})")

    full_sh = fetch_json(f"data/full_targets/full_{sid}.json.gz")
    cols = full_sh["cols"]
    all_tgts = [dict(zip(cols, r)) for r in full_sh["targets"].get(m["id"], [])]
    hit = next((t for t in all_tgts if t["sym"].upper() == args.target.upper()), None)
    print(f"[3] Uncapped shard full_{sid}.json.gz returned all {len(all_tgts):,} validated targets for {m['id']}")
    if hit:
        print(f"    {args.target}: AGO2 Kd_eff={hit.get('kd')} pM, Dwell={hit.get('dwell')} s, mRNA t1/2 {hit.get('tm0')}->{hit.get('tm1')} h")

    gmt = [ln for ln in fetch_text("api/v3/HumanMiRNomeAtlas_gene_sets.gmt").splitlines() if ln.strip()]
    print(f"[4] Retrieved {len(gmt)} curated miRNA targetome, TDMD, and DepMap/ChEMBL gene sets (.GMT)")


if __name__ == "__main__":
    main()
