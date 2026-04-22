#!/usr/bin/env python3
"""
Generate testset candidate list for trading-desk / weekly-daily reports.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import List


KEYWORDS = [
    "交易台",
    "外资交易台",
    "周报",
    "日报",
    "早间简报",
    "日终摘要",
    "昨夜美股",
    "TMTB",
    "Morning Wrap",
    "EOD WRAP",
    "TMT Breakout",
    "Cross-Asset Spotlight",
    "Signals, Flows & Key Data",
    "每周资金流向",
    "美股周报",
]


def _is_ascii_keyword(s: str) -> bool:
    try:
        s.encode("ascii")
        return True
    except UnicodeEncodeError:
        return False


def _match_keywords(filename: str) -> List[str]:
    matched: List[str] = []
    for kw in KEYWORDS:
        if _is_ascii_keyword(kw):
            if kw.lower() in filename.lower():
                matched.append(kw)
        else:
            if kw in filename:
                matched.append(kw)
    return matched


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate testset candidates list (Markdown only).")
    parser.add_argument(
        "--sources",
        nargs="+",
        default=[
            "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报",
            "/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/一体化Markdown",
        ],
        help="Source directories to scan",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output jsonl path (default: output/testset_candidates_tradingdesk_weekly_YYYYMMDD.jsonl)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sources = [Path(s) for s in args.sources]
    today = datetime.now().strftime("%Y%m%d")
    output_path = Path(args.output) if args.output else Path("output") / f"testset_candidates_tradingdesk_weekly_{today}.jsonl"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    seen = set()
    rows = []
    total_scanned = 0

    for src in sources:
        if not src.exists():
            continue
        for path in sorted(src.rglob("*.md")):
            total_scanned += 1
            filename = path.name
            matched = _match_keywords(filename)
            if not matched:
                continue
            p = str(path)
            if p in seen:
                continue
            seen.add(p)
            rows.append(
                {
                    "path": p,
                    "source_dir": str(src),
                    "filename": filename,
                    "matched_keywords": matched,
                }
            )

    with output_path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print("=== Testset Candidates ===")
    print(f"Sources: {', '.join(str(s) for s in sources)}")
    print(f"Scanned markdown files: {total_scanned}")
    print(f"Matched candidates: {len(rows)}")
    print(f"Output: {output_path}")


if __name__ == "__main__":
    main()
