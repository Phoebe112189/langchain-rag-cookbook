"""结构化路由题集 runner。

先校验题集指纹，再逐条跑路由判定；不改题集、不改期望值。
用法：python eval/run_structured_route_probe.py
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag.query_router import structured_route_signal  # noqa: E402

PROBE = Path(
    os.getenv("STRUCTURED_ROUTE_PROBE")
    or Path(__file__).with_name("structured_route_probe_v2.json")
)
FINGERPRINT = PROBE.with_suffix(".sha256")


def main() -> int:
    expected_hash = FINGERPRINT.read_text(encoding="utf-8").strip()
    actual_hash = hashlib.sha256(PROBE.read_bytes()).hexdigest()
    print(f"题集指纹: {actual_hash}")
    if expected_hash and actual_hash != expected_hash:
        print(f"指纹不一致，拒绝运行。冻结值: {expected_hash}")
        return 2

    cases = json.loads(PROBE.read_text(encoding="utf-8"))["cases"]
    passed = 0
    failures = []
    for case in cases:
        signal = structured_route_signal(case["text"])
        actual = "structured" if signal.get("eligible") else "not_structured"
        ok = actual == case["expected"]
        want_reason = case.get("expected_reason") or ""
        reason_ok = (not want_reason) or signal.get("reason") == want_reason
        passed += 1 if (ok and reason_ok) else 0
        mark = "PASS" if (ok and reason_ok) else "FAIL"
        print(
            f"{mark} {case['id']} {case['text']} -> {actual}"
            f" ({signal.get('reason')}, cov={signal.get('coverage')}, mapped={signal.get('metrics')[:2]})"
        )
        if not (ok and reason_ok):
            failures.append(
                {
                    "id": case["id"],
                    "expected": case["expected"],
                    "expected_reason": want_reason,
                    "actual": actual,
                    "actual_reason": signal.get("reason"),
                }
            )

    print(f"\n{passed}/{len(cases)} 通过")
    if failures:
        print("失败明细:")
        print(json.dumps(failures, ensure_ascii=False, indent=2))
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
