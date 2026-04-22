#!/usr/bin/env python3
"""
Evaluate report metadata extraction quality on fixed/random test cohorts.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Tuple

from extract_report_metadata import (
    build_matchers,
    extract_metadata_for_folder,
    load_folder_list,
    load_master_ticker_aliases,
    pick_random_folders,
)


REQUIRED_FIELDS = [
    "title",
    "source",
    "observation_time",
    "content_hash",
    "language",
    "knowledge_depth",
    "doc_type",
]


def field_present(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return value.strip() != ""
    if isinstance(value, list):
        return len(value) > 0
    return True


def evaluate_rows(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    ok_rows = [r for r in rows if r.get("status") == "ok"]
    err_rows = [r for r in rows if r.get("status") != "ok"]

    if not ok_rows:
        return {
            "total": len(rows),
            "ok": 0,
            "error": len(err_rows),
            "avg_quality_score": 0.0,
            "required_completeness": 0.0,
            "date_parse_rate": 0.0,
            "page_consistency_rate": None,
            "page_consistency_known": 0,
            "ticker_coverage_rate": 0.0,
            "fact_layer_coverage_rate": 0.0,
            "avg_fact_count": 0.0,
            "avg_fact_confidence": 0.0,
            "analyst_coverage_rate": 0.0,
            "report_id_coverage_rate": 0.0,
            "avg_metadata_validation_score": 0.0,
            "depth_distribution": {},
        }

    required_hits = 0
    required_total = len(ok_rows) * len(REQUIRED_FIELDS)
    date_hits = 0
    source_hits = 0
    page_known = 0
    page_consistent = 0
    ticker_hits = 0
    quality_sum = 0.0
    fact_layer_hits = 0
    fact_count_sum = 0
    fact_conf_sum = 0.0
    observation_count_sum = 0
    analyst_hits = 0
    report_id_hits = 0
    metadata_val_sum = 0.0
    depth_dist: Dict[str, int] = {}
    doc_type_dist: Dict[str, int] = {}
    quality_action_dist: Dict[str, int] = {}

    for r in ok_rows:
        for f in REQUIRED_FIELDS:
            required_hits += 1 if field_present(r.get(f)) else 0

        if field_present(r.get("publish_date_iso")):
            date_hits += 1

        if field_present(r.get("source")):
            source_hits += 1

        if r.get("page_count_consistent") is not None:
            page_known += 1
            if r.get("page_count_consistent") is True:
                page_consistent += 1

        if field_present(r.get("tickers")):
            ticker_hits += 1

        quality_sum += float(r.get("quality_score", 0))

        kd = str(r.get("knowledge_depth", "UNKNOWN"))
        depth_dist[kd] = depth_dist.get(kd, 0) + 1

        dt = str(r.get("doc_type", "UNKNOWN"))
        doc_type_dist[dt] = doc_type_dist.get(dt, 0) + 1

        qa = str(r.get("quality_action", "unknown"))
        quality_action_dist[qa] = quality_action_dist.get(qa, 0) + 1

        facts = r.get("facts_v2")
        if isinstance(facts, list) and len(facts) > 0:
            fact_layer_hits += 1
            fact_count_sum += len(facts)
            fs = r.get("fact_stats", {})
            if isinstance(fs, dict):
                fact_conf_sum += float(fs.get("avg_fact_confidence", 0) or 0)
                observation_count_sum += int(fs.get("observation_count", 0) or 0)

        analyst_names = r.get("analyst_names") if isinstance(r.get("analyst_names"), list) else []
        analyst_emails = r.get("analyst_emails") if isinstance(r.get("analyst_emails"), list) else []
        if analyst_names or analyst_emails:
            analyst_hits += 1
        if field_present(r.get("report_id")):
            report_id_hits += 1
        mv = r.get("metadata_validation", {})
        if isinstance(mv, dict):
            metadata_val_sum += float(mv.get("score", 0) or 0)

    return {
        "total": len(rows),
        "ok": len(ok_rows),
        "error": len(err_rows),
        "avg_quality_score": round(quality_sum / len(ok_rows), 4),
        "required_completeness": round(required_hits / max(required_total, 1), 4),
        "date_parse_rate": round(date_hits / len(ok_rows), 4),
        "source_detection_rate": round(source_hits / len(ok_rows), 4),
        "page_consistency_rate": (
            round(page_consistent / page_known, 4) if page_known > 0 else None
        ),
        "page_consistency_known": page_known,
        "ticker_coverage_rate": round(ticker_hits / len(ok_rows), 4),
        "fact_layer_coverage_rate": round(fact_layer_hits / len(ok_rows), 4),
        "avg_fact_count": round(fact_count_sum / len(ok_rows), 4),
        "avg_fact_confidence": round(fact_conf_sum / max(fact_layer_hits, 1), 4),
        "avg_observation_count": round(observation_count_sum / len(ok_rows), 4),
        "analyst_coverage_rate": round(analyst_hits / len(ok_rows), 4),
        "report_id_coverage_rate": round(report_id_hits / len(ok_rows), 4),
        "avg_metadata_validation_score": round(metadata_val_sum / len(ok_rows), 4),
        "depth_distribution": depth_dist,
        "doc_type_distribution": doc_type_dist,
        "quality_action_distribution": quality_action_dist,
    }


def run_cohort(
    cohort_name: str,
    folders: List[Path],
    matchers,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    rows = []
    for folder in folders:
        try:
            rows.append(extract_metadata_for_folder(folder, matchers))
        except Exception as e:  # defensive
            rows.append(
                {
                    "source_folder": str(folder),
                    "status": "error",
                    "error": f"exception:{type(e).__name__}:{e}",
                }
            )

    summary = evaluate_rows(rows)
    summary["cohort"] = cohort_name
    summary["sample_size"] = len(folders)
    return summary, rows

def fmt_pct(v: Any) -> str:
    if v is None:
        return "N/A"
    return f"{float(v):.2%}"


def markdown_report(
    fixed_summary: Dict[str, Any],
    random_summary: Dict[str, Any],
    fixed_rows: List[Dict[str, Any]],
    random_rows: List[Dict[str, Any]],
    random_seed: int,
) -> str:
    lines = []
    lines.append("# Report Metadata Agent Evaluation")
    lines.append("")
    lines.append(f"- Generated at: {datetime.now().isoformat(timespec='seconds')}")
    lines.append(f"- Random seed: {random_seed}")
    lines.append("")
    lines.append("## Cohort Summary")
    lines.append("")
    lines.append("| Cohort | Sample | OK | Error | Avg Score | Required Completeness | Source Detect | Date Parse | Page Consistency | Ticker Coverage | Fact Layer Coverage | Analyst Coverage | ReportID Coverage | Avg Meta Valid | Avg Fact Count | Avg Fact Conf | Avg Obs Count |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")

    for s in [fixed_summary, random_summary]:
        lines.append(
            f"| {s['cohort']} | {s['sample_size']} | {s['ok']} | {s['error']} | {s['avg_quality_score']:.4f} | "
            f"{fmt_pct(s['required_completeness'])} | {fmt_pct(s.get('source_detection_rate'))} | {fmt_pct(s['date_parse_rate'])} | "
            f"{fmt_pct(s['page_consistency_rate'])} | {fmt_pct(s['ticker_coverage_rate'])} | {fmt_pct(s.get('fact_layer_coverage_rate'))} | "
            f"{fmt_pct(s.get('analyst_coverage_rate'))} | {fmt_pct(s.get('report_id_coverage_rate'))} | "
            f"{s.get('avg_metadata_validation_score', 0):.4f} | {s.get('avg_fact_count', 0):.2f} | "
            f"{s.get('avg_fact_confidence', 0):.4f} | {s.get('avg_observation_count', 0):.2f} |"
        )

    def add_doc_section(title: str, rows: List[Dict[str, Any]]) -> None:
        lines.append("")
        lines.append(f"## {title} Details")
        lines.append("")
        lines.append("| Folder | Status | Source | Title | Date | Analysts | ReportID | MetaVal | Tickers | Facts | Obs | FactConf | Depth | Score | Action | Flags |")
        lines.append("|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---:|---|---|")
        for r in rows:
            folder = Path(r.get("source_folder", "")).name
            status = r.get("status", "error")
            if status != "ok":
                lines.append(f"| {folder} | {status} | - | - | - | 0 | - | 0 | 0 | 0 | 0 | 0 | - | 0 | - | {r.get('error','')} |")
                continue

            flags = ",".join(r.get("quality_flags", []))
            facts = r.get("facts_v2", [])
            fs = r.get("fact_stats", {})
            mv = r.get("metadata_validation", {})
            analyst_cnt = 0
            if isinstance(r.get("analyst_names"), list):
                analyst_cnt += len(r.get("analyst_names"))
            if isinstance(r.get("analyst_emails"), list):
                analyst_cnt += len(r.get("analyst_emails"))
            lines.append(
                f"| {folder} | ok | {r.get('source', '-')} | {str(r.get('title',''))[:48]} | "
                f"{r.get('publish_date_iso','')} | {analyst_cnt} | {r.get('report_id','')} | "
                f"{float(mv.get('score', 0) if isinstance(mv, dict) else 0):.2f} | "
                f"{len(r.get('tickers',[]))} | {len(facts) if isinstance(facts, list) else 0} | "
                f"{int(fs.get('observation_count', 0) if isinstance(fs, dict) else 0)} | "
                f"{float(fs.get('avg_fact_confidence', 0) if isinstance(fs, dict) else 0):.4f} | {r.get('knowledge_depth','')} | "
                f"{r.get('quality_score',0):.4f} | {r.get('quality_action','-')} | {flags} |"
            )

    add_doc_section("Fixed", fixed_rows)
    add_doc_section("Random", random_rows)

    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate report metadata extraction agent.")
    parser.add_argument(
        "--root",
        type=str,
        required=True,
        help="Root folder for random cohort sampling.",
    )
    parser.add_argument(
        "--fixed-file",
        type=str,
        required=True,
        help="Path list file for fixed cohort.",
    )
    parser.add_argument("--random-count", type=int, default=5, help="Random cohort sample size.")
    parser.add_argument("--seed", type=int, default=42, help="Random sample seed.")
    parser.add_argument(
        "--master-config",
        type=str,
        default=str(Path(__file__).resolve().parents[3] / "config" / "master_entities.json"),
        help="Path to master_entities.json",
    )
    parser.add_argument("--output-json", type=str, required=True, help="Output JSON path.")
    parser.add_argument("--output-md", type=str, required=True, help="Output markdown report path.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root)
    fixed_paths = load_folder_list(Path(args.fixed_file))
    random_paths = pick_random_folders(root, args.random_count, args.seed)

    alias_map = load_master_ticker_aliases(Path(args.master_config))
    matchers = build_matchers(alias_map)

    fixed_summary, fixed_rows = run_cohort("fixed", fixed_paths, matchers)
    random_summary, random_rows = run_cohort("random", random_paths, matchers)

    output = {
        "config": {
            "root": str(root),
            "fixed_file": args.fixed_file,
            "random_count": args.random_count,
            "seed": args.seed,
        },
        "summary": {
            "fixed": fixed_summary,
            "random": random_summary,
        },
        "details": {
            "fixed": fixed_rows,
            "random": random_rows,
        },
    }

    json_path = Path(args.output_json)
    md_path = Path(args.output_md)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.parent.mkdir(parents=True, exist_ok=True)

    json_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")
    md_text = markdown_report(
        fixed_summary=fixed_summary,
        random_summary=random_summary,
        fixed_rows=fixed_rows,
        random_rows=random_rows,
        random_seed=args.seed,
    )
    md_path.write_text(md_text, encoding="utf-8")

    print(f"Saved JSON: {json_path}")
    print(f"Saved MD: {md_path}")
    print(
        f"Fixed avg score={fixed_summary['avg_quality_score']}, "
        f"Random avg score={random_summary['avg_quality_score']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
