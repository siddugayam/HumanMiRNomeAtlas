"""
humanmirnomeatlas — Dynamic Python Package for the Pan-Human miRNome Biochemical Atlas & Coupled RK4 Virtual Cell.

Zero external runtime dependencies (Python >= 3.9 standard library).
Operates seamlessly offline against local repository shards (`docs/data/`) or remotely over HTTPS
against the CORS-open REST Web Service (`https://siddugayam.github.io/HumanMiRNomeAtlas/`).
"""
import gzip
import hashlib
import json
import pathlib
import urllib.request
from typing import Any, Dict, List, Optional

__version__ = "3.0.0"

DEFAULT_REMOTE_BASE = "https://siddugayam.github.io/HumanMiRNomeAtlas"


def shard_of(mirna_id: str, n_shards: int = 64) -> str:
    """Deterministic 64-way MD5 shard identifier (`00`..`63`) for any mature human miRNA ID."""
    h = int(hashlib.md5(mirna_id.encode("utf-8")).hexdigest()[:8], 16)
    return f"{h % n_shards:02d}"


class AtlasClient:
    """Unified local-first / HTTPS-fallback client for HumanMiRNomeAtlas v3.0."""

    def __init__(self, repo_root: Optional[pathlib.Path] = None, remote_base: str = DEFAULT_REMOTE_BASE):
        if repo_root is None:
            cand = pathlib.Path(__file__).resolve().parent.parent
            if (cand / "docs" / "data" / "index_mirnas.json").exists():
                repo_root = cand
        self.repo_root = repo_root
        self.remote_base = remote_base.rstrip("/")
        self._index_cache: Optional[Dict[str, Any]] = None
        self._genes_cache: Optional[Dict[str, Any]] = None
        self._shard_cache: Dict[str, Dict[str, Any]] = {}
        self._full_shard_cache: Dict[str, Dict[str, List[Dict[str, Any]]]] = {}

    def _read_json(self, rel_docs_path: str) -> Any:
        if self.repo_root is not None:
            local_p = self.repo_root / "docs" / rel_docs_path
            if local_p.exists():
                if local_p.name.endswith(".gz"):
                    with gzip.open(local_p, "rt", encoding="utf-8") as gz:
                        return json.load(gz)
                return json.loads(local_p.read_text(encoding="utf-8"))
        url = f"{self.remote_base}/{rel_docs_path.lstrip('/')}"
        req = urllib.request.Request(url, headers={"User-Agent": f"humanmirnomeatlas/{__version__}"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
        if rel_docs_path.endswith(".gz"):
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))

    def _read_text(self, rel_docs_path: str) -> str:
        if self.repo_root is not None:
            local_p = self.repo_root / "docs" / rel_docs_path
            if local_p.exists():
                return local_p.read_text(encoding="utf-8")
        url = f"{self.remote_base}/{rel_docs_path.lstrip('/')}"
        req = urllib.request.Request(url, headers={"User-Agent": f"humanmirnomeatlas/{__version__}"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8")

    def get_index(self) -> Dict[str, Any]:
        if self._index_cache is None:
            self._index_cache = self._read_json("data/index_mirnas.json")
        return self._index_cache

    def get_genes_biochem(self) -> Dict[str, Any]:
        if self._genes_cache is None:
            self._genes_cache = self._read_json("data/genes_biochem.json")
        return self._genes_cache

    def get_mirna(self, query: str) -> Optional[Dict[str, Any]]:
        q = query.strip().lower()
        mirnas = self.get_index()["mirnas"]
        for m in mirnas:
            if m["id"].lower() == q or (m.get("acc") or "").lower() == q or (m.get("hgnc") or "").lower() == q:
                return m
        for m in mirnas:
            if q in m["id"].lower():
                return m
        return None

    def get_shard(self, sid: str) -> Dict[str, Any]:
        if sid not in self._shard_cache:
            self._shard_cache[sid] = self._read_json(f"data/shards/shard_{sid}.json")
        return self._shard_cache[sid]

    def get_uncapped_targets(self, mirna_id: str) -> List[Dict[str, Any]]:
        """Return 100% of all validated human targets for `mirna_id` from gzipped full-targetome shards."""
        sid = shard_of(mirna_id)
        if sid not in self._full_shard_cache:
            raw_shard = self._read_json(f"data/full_targets/full_{sid}.json.gz")
            cols = raw_shard["cols"]
            expanded: Dict[str, List[Dict[str, Any]]] = {}
            for mid, rows in raw_shard["targets"].items():
                expanded[mid] = [dict(zip(cols, r)) for r in rows]
            self._full_shard_cache[sid] = expanded
        return self._full_shard_cache[sid].get(mirna_id, [])

    def get_targets(self, mirna_id: str, uncapped: bool = False) -> List[Dict[str, Any]]:
        if uncapped:
            return self.get_uncapped_targets(mirna_id)
        sid = shard_of(mirna_id)
        sh = self.get_shard(sid)
        return (sh.get("targets") or {}).get(mirna_id, [])

    def get_gmt_sets(self) -> List[Dict[str, Any]]:
        txt = self._read_text("api/v3/HumanMiRNomeAtlas_gene_sets.gmt")
        sets = []
        for ln in txt.splitlines():
            parts = ln.strip().split("\t")
            if len(parts) >= 3:
                sets.append({"id": parts[0], "description": parts[1], "genes": parts[2:]})
        return sets
