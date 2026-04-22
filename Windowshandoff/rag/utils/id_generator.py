#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import os
import re
import unicodedata
from pathlib import Path


DEFAULT_PROJECT_ROOT_MARKERS = ["documents/"]


def canonicalize_source_path(path: str, project_root: str | None = None) -> str:
    """Canonicalize a source path for stable doc_id_v2 generation.

    Rules:
    - Unicode normalize (NFKC)
    - Strip surrounding spaces
    - Convert backslashes to '/'
    - Collapse duplicate '/'
    - Remove project root prefix if provided
    - If path contains known marker (default 'documents/'), keep suffix from marker
    - Lowercase final canonical path
    """
    s = unicodedata.normalize("NFKC", str(path or "")).strip()
    s = s.replace("\\", "/")
    s = re.sub(r"/+", "/", s)

    if project_root:
        root = unicodedata.normalize("NFKC", project_root).strip().replace("\\", "/")
        root = re.sub(r"/+", "/", root).rstrip("/") + "/"
        low_s = s.lower()
        low_root = root.lower()
        if low_s.startswith(low_root):
            s = s[len(root) :]

    low = s.lower()
    for marker in DEFAULT_PROJECT_ROOT_MARKERS:
        m = marker.lower()
        idx = low.find(m)
        if idx >= 0:
            s = s[idx:]
            break

    s = s.strip("/")
    return s.lower()


def generate_doc_id_v2(source_path: str, project_root: str | None = None, length: int = 20) -> str:
    canonical = canonicalize_source_path(source_path, project_root=project_root)
    if not canonical:
        raise ValueError("empty canonical source path")
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:length]


def quick_test_vector() -> dict[str, str]:
    samples = [
        "documents/test.md",
        "DOCUMENTS/test.md",
        "documents\\test.md",
        "/Users/demo/langchain-rag-cookbook/documents/test.md",
    ]
    out: dict[str, str] = {}
    for s in samples:
        out[s] = generate_doc_id_v2(s)
    return out


if __name__ == "__main__":
    cwd = str(Path.cwd())
    tv = quick_test_vector()
    print("project_root=", cwd)
    for k, v in tv.items():
        print(f"{k} -> {v}")
