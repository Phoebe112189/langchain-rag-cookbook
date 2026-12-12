#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Dict, List


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _run(cmd: List[str]) -> None:
    proc = subprocess.run(cmd, cwd=str(PROJECT_ROOT))
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="One-command facts_v2 graph pipeline: build -> apply -> validate")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path, help="metadata manifest with snapshot_path")
    source.add_argument("--snapshot", type=Path, help="metadata snapshot list JSON")
    parser.add_argument("--run-id", required=True, help="batch run id")
    parser.add_argument("--output-dir", type=Path, default=Path("test_outputs/graph_queue"), help="output directory for queue/audit/report")
    parser.add_argument("--sample-limit", type=int, default=20, help="first-stage sample apply limit")
    parser.add_argument("--skip-sample", action="store_true", help="skip sample apply stage")
    parser.add_argument("--max-low-confidence-ratio", type=float, default=0.2, help="quality gate threshold")
    parser.add_argument("--stop-on-error", action="store_true", help="pass stop-on-error to apply_graph_writes")
    return parser.parse_args()


def _paths(output_dir: Path, run_id: str) -> Dict[str, Path]:
    base = output_dir / run_id
    return {
        "queue": base.with_name(f"{run_id}_facts_v2_queue.jsonl"),
        "queue_summary": base.with_name(f"{run_id}_facts_v2_queue_summary.json"),
        "sample_audit": base.with_name(f"{run_id}_facts_v2_sample_audit.json"),
        "sample_deadletter": base.with_name(f"{run_id}_facts_v2_sample_deadletter.jsonl"),
        "full_audit": base.with_name(f"{run_id}_facts_v2_full_audit.json"),
        "full_deadletter": base.with_name(f"{run_id}_facts_v2_full_deadletter.jsonl"),
        "validation_report": base.with_name(f"{run_id}_facts_v2_validation_report.json"),
    }


def main() -> None:
    args = parse_args()
    out = _paths(args.output_dir, args.run_id)
    for path in out.values():
        path.parent.mkdir(parents=True, exist_ok=True)

    build_cmd = [
        sys.executable,
        "scripts/build_facts_v2_graph_queue.py",
        "--run-id",
        args.run_id,
        "--output",
        str(out["queue"]),
        "--summary-output",
        str(out["queue_summary"]),
    ]
    if args.manifest:
        build_cmd.extend(["--manifest", str(args.manifest)])
    else:
        build_cmd.extend(["--snapshot", str(args.snapshot)])
    _run(build_cmd)

    if not args.skip_sample:
        sample_cmd = [
            sys.executable,
            "scripts/apply_graph_writes.py",
            "--queue",
            str(out["queue"]),
            "--limit",
            str(args.sample_limit),
            "--audit-output",
            str(out["sample_audit"]),
            "--deadletter-output",
            str(out["sample_deadletter"]),
        ]
        if args.stop_on_error:
            sample_cmd.append("--stop-on-error")
        _run(sample_cmd)

    full_cmd = [
        sys.executable,
        "scripts/apply_graph_writes.py",
        "--queue",
        str(out["queue"]),
        "--audit-output",
        str(out["full_audit"]),
        "--deadletter-output",
        str(out["full_deadletter"]),
    ]
    if args.stop_on_error:
        full_cmd.append("--stop-on-error")
    _run(full_cmd)

    validate_cmd = [
        sys.executable,
        "scripts/validate_facts_v2_graph_quality.py",
        "--run-id",
        args.run_id,
        "--queue-summary",
        str(out["queue_summary"]),
        "--apply-audit",
        str(out["full_audit"]),
        "--deadletter",
        str(out["full_deadletter"]),
        "--max-low-confidence-ratio",
        str(args.max_low_confidence_ratio),
        "--output",
        str(out["validation_report"]),
    ]
    _run(validate_cmd)

    print(
        json.dumps(
            {
                "run_id": args.run_id,
                "queue": str(out["queue"]),
                "queue_summary": str(out["queue_summary"]),
                "sample_audit": None if args.skip_sample else str(out["sample_audit"]),
                "full_audit": str(out["full_audit"]),
                "full_deadletter": str(out["full_deadletter"]),
                "validation_report": str(out["validation_report"]),
                "commands": {
                    "build": " ".join(shlex.quote(x) for x in build_cmd),
                    "full_apply": " ".join(shlex.quote(x) for x in full_cmd),
                    "validate": " ".join(shlex.quote(x) for x in validate_cmd),
                },
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

