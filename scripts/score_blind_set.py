#!/usr/bin/env python3
"""Score an externally authored blind set (one-shot, no code changes).

为什么不用 `nlq_planner --eval`：
  外部题集的拒答题给的是执行器层拒绝码（column_not_in_table），
  而本地规划器会先拦成 metric_not_in_structured。两者是同一件事的两层表达。
  这个脚本在**评分侧**接受任一合法拒绝码，并把实际码记下来，
  不改产品代码、也不放过"没拒"的情况。

  query  : 逐行逐列比对（浮点 1e-6；单值行按值比）
  refusal: status == refused 即通过，额外标注是否命中作者给的码
  invariant: 直接跑两条 SQL 算比值，与区间比对

用法：
  STRUCTURED_PLANNER_PROVIDER=lmstudio PYTHONPATH=. venv/bin/python \
      scripts/score_blind_set.py artifacts/quant/blind_set_codex.json \
      --planner llm --out artifacts/quant/llm_eval/blind_codex_llm.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
import sys

sys.path.insert(0, str(ROOT))

from rag.nlq_planner import NLQueryEngine  # noqa: E402

DB = ROOT / "artifacts" / "quant" / "quant_structured.db"
REFUSAL_CODES = (
    "column_not_in_table",
    "metric_not_in_structured",
    "variant_required",
    "limit_exceeds_max",
    "bulk_dump_not_allowed",
    "llm_refused",
)


def close(a: Any, b: Any, tol: float = 1e-6) -> bool:
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(float(a) - float(b)) <= max(1e-9, tol * max(1.0, abs(float(b))))
        except (TypeError, ValueError):
            return False
    return a == b


def sha(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--planner", default="llm", choices=["rules", "llm", "auto"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--max-retries", type=int, default=2)
    args = ap.parse_args()

    payload = json.loads(Path(args.source).read_text(encoding="utf-8"))
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    engine = NLQueryEngine(planner=args.planner, max_retries=args.max_retries)

    results: list[dict[str, Any]] = []
    passed = 0
    for case in payload["cases"]:
        kind = case["kind"]
        started = time.time()
        ok, detail, answer = False, "", None

        if kind == "invariant":
            try:
                rows = conn.execute(
                    f"SELECT ({case['sql_a']}) AS a, ({case['sql_b']}) AS b"
                ).fetchone()
                a, b = float(rows["a"]), float(rows["b"])
                ratio = a / b if b else float("inf")
                lo, hi = case["ratio_min"], case["ratio_max"]
                ok = lo <= ratio <= hi
                detail = f"a={a} b={b} ratio={ratio:.6f} 区间[{lo},{hi}]"
            except Exception as exc:  # noqa: BLE001
                detail = f"{type(exc).__name__}: {exc}"
            latency = (time.time() - started) * 1000
            status = "ok" if ok else "fail"
        else:
            answer = engine.answer(case["question"])
            latency = answer.latency_ms
            status = answer.status
            if kind == "refusal":
                reason = answer.reason or ""
                matched = next((c for c in REFUSAL_CODES if reason.startswith(c)), "")
                ok = answer.status == "refused" and bool(matched)
                same_code = "同码" if matched == case.get("must_refuse") else f"码={matched or '无'}"
                detail = f"refused:{matched or answer.reason[:40]}（作者期望 {case.get('must_refuse')}，{same_code}）"
            else:
                expected = [dict(r) for r in conn.execute(case["sql"]).fetchall()]
                if answer.status != "ok":
                    detail = f"{answer.status}: {answer.reason}"
                elif answer.row_count != len(expected):
                    detail = f"行数 {answer.row_count} != {len(expected)}"
                else:
                    bad = []
                    for i, (got, want) in enumerate(zip(answer.rows, expected)):
                        if len(want) == 1 and len(got) == 1:
                            wv, gv = next(iter(want.values())), next(iter(got.values()))
                            if not close(gv, wv):
                                bad.append(f"r{i}={gv!r}≠{wv!r}")
                            continue
                        for key, value in want.items():
                            if key not in got or not close(got[key], value):
                                bad.append(f"r{i}.{key}={got.get(key)!r}≠{value!r}")
                    ok = not bad
                    detail = "; ".join(bad[:3])

        passed += 1 if ok else 0
        results.append(
            {
                "id": case["id"],
                "kind": kind,
                "question": case["question"],
                "passed": ok,
                "detail": detail,
                "status": status,
                "attempts": getattr(answer, "attempts", 0),
                "latency_ms": round(latency, 1),
                "answer_text": (getattr(answer, "answer_text", "") or "")[:200],
                "plan": getattr(answer, "plan", None),
            }
        )
        print(f"{'PASS' if ok else 'FAIL'}  {case['id']:24s} {detail[:90]}", flush=True)

    total = len(results)
    out = {
        "source": str(Path(args.source).resolve().relative_to(ROOT)),
        "planner": args.planner,
        "db_sha256": sha(DB),
        "code_sha256": {
            f: sha(ROOT / f)
            for f in (
                "rag/nlq_planner.py",
                "rag/entity_linker.py",
                "rag/structured_query.py",
                "rag/sql_executor.py",
            )
        },
        "total": total,
        "passed": passed,
        "pass_rate": round(passed / total, 4) if total else 0.0,
        "results": results,
    }
    out_path = ROOT / args.out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\n{passed}/{total} = {out['pass_rate']:.2%} -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
