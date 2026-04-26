#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple


CORE_METRICS = [
    "composite_score",
    "faithfulness",
    "context_recall",
    "context_precision",
    "context_entities_recall",
    "answer_relevancy",
    "numeric_accuracy",
    "ticker_entity_match",
    "evidence_coverage",
    "risk_factor_coverage",
    "investment_logic_alignment",
]


def _load_summary(path: Path) -> Dict:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if "summary" not in payload or "average_scores" not in payload["summary"]:
        raise ValueError(f"invalid summary json: {path}")
    return payload


def _safe_float(v):
    if v is None:
        return None
    try:
        return float(v)
    except Exception:
        return None


def compare(old_path: Path, new_path: Path) -> Tuple[Dict, List[Dict]]:
    old = _load_summary(old_path)
    new = _load_summary(new_path)
    old_avg = old["summary"]["average_scores"]
    new_avg = new["summary"]["average_scores"]

    rows: List[Dict] = []
    for m in CORE_METRICS:
        ov = _safe_float(old_avg.get(m))
        nv = _safe_float(new_avg.get(m))
        delta = None if ov is None or nv is None else nv - ov
        rows.append({"metric": m, "old": ov, "new": nv, "delta": delta})

    header = {
        "old_run_id": old.get("run_id"),
        "new_run_id": new.get("run_id"),
        "old_path": str(old_path),
        "new_path": str(new_path),
    }
    return header, rows


def _fmt(v) -> str:
    if v is None:
        return "N/A"
    return f"{v:.6f}"


def _to_markdown(header: Dict, rows: List[Dict]) -> str:
    lines = []
    lines.append("# Eval Regression Comparison\n")
    lines.append(f"- old_run_id: `{header['old_run_id']}`")
    lines.append(f"- new_run_id: `{header['new_run_id']}`")
    lines.append(f"- old_path: `{header['old_path']}`")
    lines.append(f"- new_path: `{header['new_path']}`\n")
    lines.append("| metric | old | new | delta |")
    lines.append("|---|---:|---:|---:|")
    for r in rows:
        lines.append(f"| {r['metric']} | {_fmt(r['old'])} | {_fmt(r['new'])} | {_fmt(r['delta'])} |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    p = argparse.ArgumentParser(description="Compare two final_summary.json files")
    p.add_argument("--old", required=True, help="Older summary path")
    p.add_argument("--new", required=True, help="Newer summary path")
    p.add_argument("--output-md", default=None, help="Optional markdown output path")
    args = p.parse_args()

    old_path = Path(args.old).resolve()
    new_path = Path(args.new).resolve()
    header, rows = compare(old_path, new_path)
    md = _to_markdown(header, rows)
    print(md)

    if args.output_md:
        out = Path(args.output_md).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

