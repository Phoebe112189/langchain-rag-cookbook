#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Dict, Optional


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_AWS = Path("/Users/phoebewong/.local/bin/aws")
DEFAULT_REGION = "ap-southeast-1"
DEFAULT_S3_BUCKET = "rag-eval-624734879556-ap-southeast-1"
DEFAULT_JOB_QUEUE = "rag-eval-jq"
DEFAULT_JOB_DEF = "evaluation-batch-jobdefs-batch-jobdef-trading"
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


def _read_json(path: Path) -> Dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: Dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _run(cmd: list[str], *, cwd: Optional[Path] = None, env: Optional[Dict[str, str]] = None) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=str(cwd or PROJECT_ROOT), env=env, text=True, capture_output=True, check=True)


def _sanitize(s: str) -> str:
    x = re.sub(r"[^a-zA-Z0-9._-]+", "-", s.strip())
    x = re.sub(r"-{2,}", "-", x).strip("-")
    return x or "na"


def _market_context(market: str) -> str:
    m = market.lower().strip()
    if m in {"a", "a_stock", "ashare", "china"}:
        return "A_STOCKS"
    if m in {"us", "us_stocks"}:
        return "US_STOCKS"
    return "TRADING_DESK"


def _aws_bin(value: Optional[str]) -> str:
    if value:
        return value
    if DEFAULT_AWS.exists():
        return str(DEFAULT_AWS)
    return "aws"


def _submit_job(
    *,
    aws_bin: str,
    run_id: str,
    market: str,
    bundle_key: str,
    s3_bucket: str,
    region: str,
    job_queue: str,
    job_definition: str,
    batch_size: int,
) -> str:
    submit_script = PROJECT_ROOT / "scripts" / "deploy" / "submit_ragas_score_job.sh"
    cmd = [
        "bash",
        str(submit_script),
        "--run-id",
        run_id,
        "--bundle-key",
        bundle_key,
        "--market",
        market,
        "--job-queue",
        job_queue,
        "--job-definition",
        job_definition,
        "--s3-bucket",
        s3_bucket,
        "--region",
        region,
        "--batch-size",
        str(batch_size),
    ]
    env = os.environ.copy()
    env["PATH"] = f"{Path(aws_bin).parent}:{env.get('PATH', '')}"
    cp = _run(cmd, cwd=PROJECT_ROOT, env=env)
    out = cp.stdout
    m = re.search(r'"jobId"\s*:\s*"([^"]+)"', out)
    if not m:
        raise RuntimeError(f"failed to parse jobId from submit output:\n{out}\n{cp.stderr}")
    return m.group(1)


def _poll_job(*, aws_bin: str, region: str, job_id: str, interval_sec: int, timeout_sec: int) -> Dict:
    t0 = time.time()
    while True:
        cp = _run(
            [
                aws_bin,
                "batch",
                "describe-jobs",
                "--region",
                region,
                "--jobs",
                job_id,
                "--output",
                "json",
            ]
        )
        payload = json.loads(cp.stdout)
        jobs = payload.get("jobs") or []
        if not jobs:
            raise RuntimeError(f"job not found: {job_id}")
        job = jobs[0]
        status = job.get("status")
        ts = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{ts}] {status}")
        if status in {"SUCCEEDED", "FAILED"}:
            return job
        if (time.time() - t0) > timeout_sec:
            raise TimeoutError(f"job polling timeout: {job_id}")
        time.sleep(interval_sec)


def _find_latest_summary() -> Optional[Path]:
    base = PROJECT_ROOT / "evaluation_results" / "aws"
    if not base.exists():
        return None
    candidates = sorted(base.glob("*/final_summary.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    return candidates[0] if candidates else None


def _safe_float(v):
    if v is None:
        return None
    try:
        return float(v)
    except Exception:
        return None


def _compare(old_path: Path, new_path: Path) -> str:
    old = _read_json(old_path)
    new = _read_json(new_path)
    old_avg = old.get("summary", {}).get("average_scores", {})
    new_avg = new.get("summary", {}).get("average_scores", {})

    lines = []
    lines.append("# Continuous Regression Report\n")
    lines.append(f"- old_run_id: `{old.get('run_id')}`")
    lines.append(f"- new_run_id: `{new.get('run_id')}`")
    lines.append(f"- old_path: `{old_path}`")
    lines.append(f"- new_path: `{new_path}`\n")
    lines.append("| metric | old | new | delta |")
    lines.append("|---|---:|---:|---:|")
    for m in CORE_METRICS:
        ov = _safe_float(old_avg.get(m))
        nv = _safe_float(new_avg.get(m))
        dv = None if ov is None or nv is None else (nv - ov)
        ovs = "N/A" if ov is None else f"{ov:.6f}"
        nvs = "N/A" if nv is None else f"{nv:.6f}"
        dvs = "N/A" if dv is None else f"{dv:+.6f}"
        lines.append(f"| {m} | {ovs} | {nvs} | {dvs} |")
    lines.append("")
    return "\n".join(lines)


def _upload_bundle(*, aws_bin: str, region: str, local_path: Path, s3_bucket: str, bundle_key: str) -> None:
    _run([aws_bin, "s3", "cp", str(local_path), f"s3://{s3_bucket}/{bundle_key}", "--region", region])


def _download_summary(*, aws_bin: str, region: str, s3_bucket: str, market_context: str, run_id: str, local_path: Path) -> None:
    key = f"ragas/results/{market_context}/{run_id}/eval_batches/{run_id}/final_summary.json"
    local_path.parent.mkdir(parents=True, exist_ok=True)
    _run([aws_bin, "s3", "cp", f"s3://{s3_bucket}/{key}", str(local_path), "--region", region])


def main() -> int:
    p = argparse.ArgumentParser(description="Continuous AWS regression run from trigger json")
    p.add_argument("--trigger", required=True, help="Trigger config json path")
    p.add_argument("--baseline-summary", default=None, help="Optional baseline final_summary.json path")
    p.add_argument("--poll-interval-sec", type=int, default=15)
    p.add_argument("--poll-timeout-sec", type=int, default=3600)
    p.add_argument("--dry-run", action="store_true", help="Print planned actions only")
    args = p.parse_args()

    trigger_path = Path(args.trigger).resolve()
    trigger = _read_json(trigger_path)

    market = str(trigger.get("market", "a"))
    market_ctx = _market_context(market)
    model_version = _sanitize(str(trigger.get("model_version", "unknown-model")))
    index_version = _sanitize(str(trigger.get("index_version", "unknown-index")))
    change_type = _sanitize(str(trigger.get("change_type", "manual")))

    ts = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    run_id = trigger.get("run_id") or f"reg_{change_type}_{model_version}_{index_version}_{ts}"
    run_id = _sanitize(str(run_id))

    region = str(trigger.get("region", DEFAULT_REGION))
    s3_bucket = str(trigger.get("s3_bucket", DEFAULT_S3_BUCKET))
    job_queue = str(trigger.get("job_queue", DEFAULT_JOB_QUEUE))
    job_definition = str(trigger.get("job_definition", DEFAULT_JOB_DEF))
    batch_size = int(trigger.get("batch_size", 5))
    aws_bin = _aws_bin(trigger.get("aws_cli"))

    bundle_local = Path(str(trigger.get("bundle_local_path", "eval/china_equities_theme_golden_set_5_v1.json")))
    if not bundle_local.is_absolute():
        bundle_local = (PROJECT_ROOT / bundle_local).resolve()
    if not bundle_local.exists():
        raise FileNotFoundError(f"bundle_local_path not found: {bundle_local}")

    bundle_key = trigger.get("bundle_s3_key")
    if not bundle_key:
        bundle_key = f"ragas/bundles/{market_ctx}/{bundle_local.name}"

    out_root = PROJECT_ROOT / "evaluation_results" / "regression_runs" / run_id
    out_root.mkdir(parents=True, exist_ok=True)

    if args.dry_run:
        preview = {
            "run_id": run_id,
            "market": market,
            "market_context": market_ctx,
            "bundle_local_path": str(bundle_local),
            "bundle_s3_key": bundle_key,
            "region": region,
            "s3_bucket": s3_bucket,
            "job_queue": job_queue,
            "job_definition": job_definition,
            "batch_size": batch_size,
            "output_root": str(out_root),
        }
        print(json.dumps(preview, ensure_ascii=False, indent=2))
        return 0

    # 1) Upload bundle
    _upload_bundle(aws_bin=aws_bin, region=region, local_path=bundle_local, s3_bucket=s3_bucket, bundle_key=bundle_key)

    # 2) Submit job + poll
    job_id = _submit_job(
        aws_bin=aws_bin,
        run_id=run_id,
        market=market,
        bundle_key=bundle_key,
        s3_bucket=s3_bucket,
        region=region,
        job_queue=job_queue,
        job_definition=job_definition,
        batch_size=batch_size,
    )
    job = _poll_job(
        aws_bin=aws_bin,
        region=region,
        job_id=job_id,
        interval_sec=args.poll_interval_sec,
        timeout_sec=args.poll_timeout_sec,
    )

    # 3) Download summary
    summary_local = out_root / "final_summary.json"
    _download_summary(
        aws_bin=aws_bin,
        region=region,
        s3_bucket=s3_bucket,
        market_context=market_ctx,
        run_id=run_id,
        local_path=summary_local,
    )

    # 4) Compare report
    baseline = Path(args.baseline_summary).resolve() if args.baseline_summary else None
    if baseline is None:
        # Choose latest aws summary excluding this run output.
        latest = _find_latest_summary()
        if latest is not None and latest.resolve() != summary_local.resolve():
            baseline = latest.resolve()
    report_path = out_root / "regression_report.md"
    if baseline and baseline.exists():
        report_md = _compare(baseline, summary_local)
    else:
        report_md = (
            "# Continuous Regression Report\n\n"
            "No baseline summary provided/found. Generated current run summary only.\n"
        )
    report_path.write_text(report_md + "\n", encoding="utf-8")

    manifest = {
        "run_id": run_id,
        "job_id": job_id,
        "job_status": job.get("status"),
        "market": market,
        "market_context": market_ctx,
        "model_version": model_version,
        "index_version": index_version,
        "change_type": change_type,
        "bundle_local_path": str(bundle_local),
        "bundle_s3_key": bundle_key,
        "summary_local_path": str(summary_local),
        "baseline_summary_path": str(baseline) if baseline else None,
        "report_path": str(report_path),
        "region": region,
        "s3_bucket": s3_bucket,
        "job_queue": job_queue,
        "job_definition": job_definition,
        "generated_at": dt.datetime.now().isoformat(),
    }
    _write_json(out_root / "run_manifest.json", manifest)

    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    if job.get("status") != "SUCCEEDED":
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
