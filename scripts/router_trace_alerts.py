#!/usr/bin/env python3
"""
Alert on router trace summary thresholds.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Check router trace summary thresholds")
    parser.add_argument(
        "--summary",
        default="test_outputs/router_trace_summary.json",
        help="Path to router trace summary JSON",
    )
    parser.add_argument(
        "--output",
        default="test_outputs/router_trace_alerts.json",
        help="Alert output JSON path",
    )
    parser.add_argument("--max-low-conf-rate", type=float, default=0.2)
    parser.add_argument("--max-retry-rate", type=float, default=0.2)
    parser.add_argument("--min-primary-total", type=int, default=10)
    args = parser.parse_args()

    summary_path = Path(args.summary)
    if not summary_path.exists():
        print(f"ERROR: summary not found: {summary_path}")
        return 1

    data = json.loads(summary_path.read_text(encoding="utf-8"))
    total = int(data.get("total", 0))
    low_conf_rate = float(data.get("low_conf_rate", 0))
    retry_dist = data.get("retry_distribution", {}) or {}
    retry_rate = 0.0
    if total > 0:
        retry_rate = float(retry_dist.get("retry", 0)) / total

    alerts = []
    if total < args.min_primary_total:
        alerts.append({"type": "sample_too_small", "value": total, "threshold": args.min_primary_total})
    if low_conf_rate > args.max_low_conf_rate:
        alerts.append({"type": "low_conf_rate_high", "value": low_conf_rate, "threshold": args.max_low_conf_rate})
    if retry_rate > args.max_retry_rate:
        alerts.append({"type": "retry_rate_high", "value": retry_rate, "threshold": args.max_retry_rate})

    out = {
        "total": total,
        "low_conf_rate": low_conf_rate,
        "retry_rate": round(retry_rate, 4),
        "alerts": alerts,
        "pass": len(alerts) == 0,
        "summary_path": str(summary_path),
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Alerts saved: {out_path}")
    if alerts:
        print(f"ALERTS: {alerts}")
        return 1
    print("No alerts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
