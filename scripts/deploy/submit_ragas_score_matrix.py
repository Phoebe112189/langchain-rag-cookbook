#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Dict, List


PROJECT_TO_MARKET: Dict[str, str] = {
    "A_STOCKS": "a",
    "TRADING_DESK": "trading",
    "US_STOCKS": "us",
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Submit RAGAS score jobs for multiple market bundles.")
    p.add_argument("--manifest", required=True, help="Bundle manifest JSON path")
    p.add_argument("--run-id-prefix", required=True, help="Prefix for per-market run ids")
    p.add_argument("--job-queue", required=True, help="AWS Batch queue name")
    p.add_argument("--s3-bucket", required=True, help="S3 bucket")
    p.add_argument("--region", default="ap-southeast-1")
    p.add_argument("--job-definition", default=None, help="Optional override for all markets")
    p.add_argument("--batch-size", type=int, default=5)
    p.add_argument("--skip-bootstrap", action="store_true", help="Skip secret/job-definition bootstrap step")
    p.add_argument("--bootstrap-region", default=None, help="Region for bootstrap script (defaults to --region)")
    p.add_argument("--bootstrap-dotenv", default=".env", help="Dotenv path for DEEPSEEK_API_KEY")
    p.add_argument("--dry-run", action="store_true")
    return p.parse_args()


def load_manifest(path: Path) -> List[Dict[str, str]]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    bundles = payload.get("bundles")
    if not isinstance(bundles, list) or not bundles:
        raise ValueError("manifest must contain non-empty 'bundles'")
    norm: List[Dict[str, str]] = []
    for i, item in enumerate(bundles, start=1):
        if not isinstance(item, dict):
            continue
        project = str(item.get("project") or "").strip().upper()
        key = str(item.get("s3_key") or "").strip()
        if not project or not key:
            raise ValueError(f"bundle[{i}] requires project and s3_key")
        norm.append({"project": project, "s3_key": key})
    return norm


def main() -> int:
    args = parse_args()
    manifest = load_manifest(Path(args.manifest).resolve())
    script = Path(__file__).resolve().parent / "submit_ragas_score_job.sh"
    bootstrap_script = Path(__file__).resolve().parent / "bootstrap_batch_deepseek_secret.py"
    if not script.exists():
        raise FileNotFoundError(f"submit script not found: {script}")
    if not args.skip_bootstrap:
        if not bootstrap_script.exists():
            raise FileNotFoundError(f"bootstrap script not found: {bootstrap_script}")
        bootstrap_region = args.bootstrap_region or args.region
        bootstrap_cmd = [
            "python3",
            str(bootstrap_script),
            "--region",
            bootstrap_region,
            "--dotenv",
            args.bootstrap_dotenv,
        ]
        print(f"bootstrap: {' '.join(bootstrap_cmd)}")
        subprocess.run(bootstrap_cmd, check=True)

    for item in manifest:
        project = item["project"]
        market = PROJECT_TO_MARKET.get(project)
        if not market:
            print(f"skip unsupported project mapping: {project}")
            continue
        run_id = f"{args.run_id_prefix}_{market}"
        cmd = [
            str(script),
            "--run-id",
            run_id,
            "--bundle-key",
            item["s3_key"],
            "--market",
            market,
            "--job-queue",
            args.job_queue,
            "--s3-bucket",
            args.s3_bucket,
            "--region",
            args.region,
            "--batch-size",
            str(args.batch_size),
        ]
        if args.job_definition:
            cmd.extend(["--job-definition", args.job_definition])
        if args.dry_run:
            cmd.append("--dry-run")
        print(f"submit: project={project}, market={market}, run_id={run_id}")
        subprocess.run(cmd, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
