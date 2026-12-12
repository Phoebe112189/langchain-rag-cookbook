#!/usr/bin/env python3
"""
Analyze router_trace.jsonl and generate summary metrics.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze router trace JSONL")
    parser.add_argument(
        "--trace",
        default="artifacts/router_trace.jsonl",
        help="Path to router_trace.jsonl",
    )
    parser.add_argument(
        "--output",
        default="test_outputs/router_trace_summary.json",
        help="Output summary JSON path",
    )
    args = parser.parse_args()

    trace_path = Path(args.trace)
    if not trace_path.exists():
        print(f"ERROR: trace file not found: {trace_path}")
        return 1

    rows: List[Dict] = []
    with trace_path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))

    total = len(rows)
    if total == 0:
        print("Trace empty.")
        return 0

    primary_dist = Counter([r.get("primary_path") for r in rows])
    route_dist = Counter([r.get("route_target") for r in rows])
    retry_dist = Counter(["retry" if r.get("should_retry") else "ok" for r in rows])
    canary_dist = Counter([r.get("canary_bucket") for r in rows])

    low_conf = [r for r in rows if (r.get("confidence") or 0) < 0.55]
    low_conf_rate = len(low_conf) / total

    top_entities = Counter()
    for r in rows:
        for e in r.get("entities", []) or []:
            if e:
                top_entities[e] += 1

    per_primary_conf = defaultdict(list)
    for r in rows:
        per_primary_conf[r.get("primary_path")].append(float(r.get("confidence") or 0))
    per_primary_avg_conf = {
        k: round(sum(v) / max(len(v), 1), 4) for k, v in per_primary_conf.items()
    }

    summary = {
        "total": total,
        "primary_distribution": dict(primary_dist),
        "route_target_distribution": dict(route_dist),
        "retry_distribution": dict(retry_dist),
        "canary_distribution": dict(canary_dist),
        "low_conf_rate": round(low_conf_rate, 4),
        "low_conf_count": len(low_conf),
        "top_entities": top_entities.most_common(20),
        "avg_confidence_by_primary": per_primary_avg_conf,
        "trace_path": str(trace_path),
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Summary saved: {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
