#!/usr/bin/env python3
"""
Computes deterministic SHA-256 checksums for all primary tables in `data/` and key
web/API payloads in `docs/`, writing `data/snapshot_manifest.json`.
"""
import hashlib
import json
import pathlib

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> None:
    tracked = []
    for p in sorted((REPO_ROOT / "data").glob("*")):
        if p.is_file() and p.name != "snapshot_manifest.json":
            tracked.append(p)
    for rel in [
        "docs/data/manifest.json",
        "docs/data/index_mirnas.json",
        "docs/data/genes_biochem.json",
        "docs/api/v3/index.json",
        "docs/api/v3/transfection_and_riboseq_benchmarks.json",
        "docs/api/v3/depmap_and_pharmacogenomics.json",
        "docs/api/v3/tdmd_and_halflives.json",
        "docs/api/v3/HumanMiRNomeAtlas_gene_sets.gmt",
    ]:
        fp = REPO_ROOT / rel
        if fp.exists():
            tracked.append(fp)

    entries = []
    for fp in tracked:
        raw = fp.read_bytes()
        entries.append({
            "path": fp.relative_to(REPO_ROOT).as_posix(),
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        })

    out = {
        "resource": "HumanMiRNomeAtlas",
        "version": "3.0.0",
        "tracked_files_count": len(entries),
        "files": entries,
    }
    out_p = REPO_ROOT / "data" / "snapshot_manifest.json"
    out_p.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Wrote {out_p.relative_to(REPO_ROOT)} ({len(entries)} SHA-256-verified files).")


if __name__ == "__main__":
    main()
