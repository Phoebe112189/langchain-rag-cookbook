#!/usr/bin/env python3
"""
Lightweight dataset utilities for train/valid/test splits and normalization.
No heavy compute. Pure preprocessing helpers.
"""
from __future__ import annotations

import json
import random
import re
import unicodedata
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence, Tuple


_WS_RE = re.compile(r"\s+")


def normalize_text(text: str) -> str:
    """Normalize whitespace and fullwidth chars, preserve semantics."""
    if text is None:
        return ""
    text = unicodedata.normalize("NFKC", text)
    text = text.strip()
    text = _WS_RE.sub(" ", text)
    return text


def dedupe_preserve_order(items: Sequence[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        out.append(item)
    return out


def split_indices(n: int, ratios: Tuple[float, float, float], seed: int) -> Tuple[List[int], List[int], List[int]]:
    if n <= 0:
        return [], [], []
    train_r, valid_r, test_r = ratios
    if abs(train_r + valid_r + test_r - 1.0) > 1e-6:
        raise ValueError("ratios must sum to 1.0")
    idx = list(range(n))
    random.Random(seed).shuffle(idx)
    n_train = int(n * train_r)
    n_valid = int(n * valid_r)
    train_idx = idx[:n_train]
    valid_idx = idx[n_train:n_train + n_valid]
    test_idx = idx[n_train + n_valid:]
    return train_idx, valid_idx, test_idx


def write_jsonl(path: Path, rows: Iterable[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_txt(path: Path, lines: Iterable[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.rstrip() + "\n")


def read_json_or_jsonl(path: Path) -> List[Dict[str, Any]]:
    if path.suffix.lower() == ".jsonl":
        rows: List[Dict[str, Any]] = []
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                rows.append(json.loads(line))
        return rows
    return json.loads(path.read_text(encoding="utf-8"))


def save_stats(path: Path, stats: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
