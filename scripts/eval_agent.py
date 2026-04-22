#!/usr/bin/env python3
"""
Unified RAG evaluation agent (CLI).

Modes:
- lite: no LLM/RAGAS evaluation; focuses on structure, routing, graph checks, telemetry, data quality (best-effort)
- full: runs lite + auto_eval_system (RAGAS/LLM) when env/deps are available

Outputs:
- evaluation_results/eval_agent_<timestamp>.json
- evaluation_results/eval_agent_<timestamp>.md
- evaluation_results/rag_eval_inventory.md (updated each run)
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import importlib.util
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR_DEFAULT = PROJECT_ROOT / "evaluation_results"

# Timeouts (seconds)
TIMEOUT_ROUTING = 120
TIMEOUT_NVDA_SCOPE = 300
TIMEOUT_GRAPH = 300
TIMEOUT_AUTO_EVAL = 1800
TIMEOUT_DATA_QUALITY = 300
TIMEOUT_DEFAULT = 600

# -----------------------------------------------------------------------------
# Utility helpers
# -----------------------------------------------------------------------------


def now_ts() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def run_cmd(
    cmd: List[str],
    cwd: Optional[Path] = None,
    env: Optional[Dict[str, str]] = None,
    timeout_sec: int = TIMEOUT_DEFAULT,
) -> Dict[str, Any]:
    """Run a command and capture output with timeout."""
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd) if cwd else None,
            env=env,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout_sec,
        )
        return {
            "cmd": " ".join(cmd),
            "returncode": proc.returncode,
            "stdout": proc.stdout[-20000:],
            "stderr": proc.stderr[-20000:],
            "timeout_sec": timeout_sec,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "cmd": " ".join(cmd),
            "returncode": -2,
            "stdout": (exc.stdout or "")[-20000:],
            "stderr": f"command timed out after {timeout_sec}s",
            "timeout_sec": timeout_sec,
        }
    except Exception as exc:
        return {
            "cmd": " ".join(cmd),
            "returncode": -1,
            "stdout": "",
            "stderr": f"command failed: {exc}",
            "timeout_sec": timeout_sec,
        }


def read_json_if_exists(path: Path) -> Optional[Dict[str, Any]]:
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"[eval_agent] Failed to parse JSON: {path} ({exc})", file=sys.stderr)
        return None


def safe_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def load_module_from_path(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# -----------------------------------------------------------------------------
# Standard module result envelope
# -----------------------------------------------------------------------------


def make_module_result(
    *,
    status: str,
    duration_sec: float,
    error: Optional[str] = None,
    reason: Optional[str] = None,
    report_json: Optional[str] = None,
    report_md: Optional[str] = None,
    summary: Optional[Dict[str, Any]] = None,
    raw: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return {
        "status": status,
        "duration_sec": round(duration_sec, 3),
        "error": error,
        "reason": reason,
        "report_json": report_json,
        "report_md": report_md,
        "summary": summary or {},
        "raw": raw or {},
    }


# -----------------------------------------------------------------------------
# Inventory / mapping report
# -----------------------------------------------------------------------------


def generate_inventory_report(path: Path) -> None:
    """Write rag_eval_inventory.md."""
    content = """# RAG Evaluation Inventory

## Current Evaluations by Pipeline Stage

| Stage | Existing Script/Test | Metrics / Signals | Output Location | Coverage | Gaps |
|---|---|---|---|---|---|
| Data quality & metadata integrity | `scripts/rag_quality_check.py` | record count, vector dim, metadata coverage, chunk length stats, noise ratio, recall probes | console summary | data integrity + chunk/noise | no standardized JSON output; no historical trending |
| Data quality (NVDA scope) | `scripts/nvda_scope_backfill_eval.py` | metadata coverage for NVDA scope, embedding profile coverage | `artifacts/nvda_scope_backfill_eval.json/.md` | NVDA scope only | not general; requires DB; no cross-scope view |
| Routing decision | `scripts/evaluate_query_router.py` | primary path accuracy, entity recall | `test_outputs/query_router_eval_report.json` | routing logic (offline) | no real telemetry alignment |
| Retrieval & fusion unit tests | `tests/test_parent_child_retrieval_v2.py`, `tests/test_graph_feature_injector_v2.py` | parent/summary/child boosts, graph boost | test outputs | unit-level | no end-to-end relevance scores |
| Graph 2-hop retrieval | `scripts/evaluate_nvda_2hop.py` | graph hit counts, 2-hop rel/target hit, evidence coverage | `artifacts/nvda_2hop_eval_report.json/.md` | NVDA graph path | no answer quality evaluation |
| End-to-end RAGAS eval | `scripts/auto_eval_system.py` | Faithfulness, Context Recall, Answer Relevancy, Entity Match | `evaluation_results/` | vector retrieval + generation | requires LLM/API; limited to doc subset |
| Online telemetry | `config/rag_telemetry.jsonl` | latency, token usage, cost, retrieval stats | jsonl log | runtime observability | no offline aggregation or SLAs |

## RAGAS Metric Alignment (What We Have vs. What We Need)

| RAGAS Metric | Current Coverage | Existing Source | Notes |
|---|---|---|---|
| Faithfulness | Covered | `scripts/auto_eval_system.py` | Direct metric via RAGAS |
| Context Recall | Covered | `scripts/auto_eval_system.py` | Direct metric via RAGAS |
| Context Precision | Missing | — | Needs eval of retrieved context specificity |
| Response Relevancy | Covered (Answer Relevancy) | `scripts/auto_eval_system.py` | RAGAS Answer Relevancy |
| Context Entities Recall | Partial | `scripts/auto_eval_system.py` (entity_match) | Custom entity match is narrower |
| Noise Sensitivity | Missing | — | Could be added via perturbation tests |

## Unified Agent Modules (Recommended)

| Module | Scope | Reused Assets | Output |
|---|---|---|---|
| `data_quality` | metadata coverage, chunk/noise stats | `scripts/rag_quality_check.py`, `scripts/nvda_scope_backfill_eval.py` | summary + raw logs |
| `routing` | path decision accuracy, entity recall | `scripts/evaluate_query_router.py` | JSON report + summary |
| `retrieval` | retrieval relevance & context quality | `scripts/auto_eval_system.py` (retrieval outputs) | per-question outputs + summary |
| `generation` | faithfulness & answer relevance | `scripts/auto_eval_system.py` (RAGAS) | per-question RAGAS metrics |
| `graph` | multi-hop path hit & evidence | `scripts/evaluate_nvda_2hop.py` | JSON/MD report |
| `telemetry` | latency, token, cost, cache hit | `config/rag_telemetry.jsonl` | aggregated stats |

## Graph RAG Advanced Evaluation Candidates

| Method | Focus | Fit for Graph RAG | Suggested Use |
|---|---|---|---|
| ARES | context relevance + faithfulness + answer relevance | High | LLM judge on graph evidence + answer |
| TruLens RAG Triad | context relevance, groundedness, answer relevance | High | triad scoring for graph outputs |
| open-rag-eval / TREC-RAG | retrieval-focused benchmark | Medium | large-scale retrieval comparison |
| UAEval4RAG | unanswerable detection | High | graph coverage gaps / refusal |
| RGB benchmark | robustness & refusal | High | stress graph retrieval and reasoning |
| QAFactEval | factual consistency | Medium | answer-vs-evidence alignment |
| LettuceDetect | hallucination detection | Medium | detect unsupported claims |

## Graph-Specific Metrics to Add

| Metric | Description |
|---|---|
| Path hit rate (2-hop/3-hop) | whether expected target path appears |
| Relation type hit rate | whether expected relation types appear |
| Evidence coverage | % of graph edges with `source_file` or evidence |
| Node/edge attribution | whether cited entities/relations are supported by graph evidence |
"""
    safe_write_text(path, content)


# -----------------------------------------------------------------------------
# Telemetry aggregation
# -----------------------------------------------------------------------------


def _percentile(values: List[float], p: float) -> float:
    if not values:
        return 0.0
    values_sorted = sorted(values)
    k = (len(values_sorted) - 1) * p
    f = int(k)
    c = min(f + 1, len(values_sorted) - 1)
    if f == c:
        return float(values_sorted[int(k)])
    d0 = values_sorted[f] * (c - k)
    d1 = values_sorted[c] * (k - f)
    return float(d0 + d1)


def _aggregate_latency(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    total_ms = [
        r.get("latency_ms", {}).get("total_ms")
        for r in records
        if isinstance(r.get("latency_ms", {}).get("total_ms"), (int, float))
    ]
    if not total_ms:
        return {"count": 0}
    return {
        "count": len(total_ms),
        "avg_ms": round(sum(total_ms) / len(total_ms), 2),
        "p95_ms": round(_percentile(total_ms, 0.95), 2),
        "p99_ms": round(_percentile(total_ms, 0.99), 2),
    }


def compute_telemetry(path: Path, limit: int = 5000) -> Dict[str, Any]:
    if not path.exists():
        return {"status": "missing", "count": 0}

    records: List[Dict[str, Any]] = []
    try:
        with path.open("r", encoding="utf-8") as f:
            for i, line in enumerate(f):
                if i >= limit:
                    break
                line = line.strip()
                if not line:
                    continue
                try:
                    records.append(json.loads(line))
                except Exception:
                    continue
    except Exception as exc:
        return {"status": "error", "error": str(exc), "count": 0}

    count = len(records)
    if count == 0:
        return {"status": "empty", "count": 0}

    def avg(values: List[float]) -> float:
        return sum(values) / len(values) if values else 0.0

    total_ms = [r.get("latency_ms", {}).get("total_ms") for r in records if isinstance(r.get("latency_ms", {}).get("total_ms"), (int, float))]
    tokens = [r.get("token_usage", {}).get("total_tokens") for r in records if isinstance(r.get("token_usage", {}).get("total_tokens"), (int, float))]
    costs = [r.get("cost", {}).get("estimated_total_usd") for r in records if isinstance(r.get("cost", {}).get("estimated_total_usd"), (int, float))]
    cache_hits = [r.get("cache_hit") for r in records if isinstance(r.get("cache_hit"), bool)]

    # Windowed stats
    now_ms = int(time.time() * 1000)
    windows = {
        "last_1h": 3600 * 1000,
        "last_24h": 24 * 3600 * 1000,
    }
    window_stats: Dict[str, Any] = {}
    for name, ms in windows.items():
        subset = [r for r in records if isinstance(r.get("timestamp_ms"), (int, float)) and (now_ms - r.get("timestamp_ms")) <= ms]
        window_stats[name] = _aggregate_latency(subset)

    # Strategy buckets
    strategy_buckets: Dict[str, List[Dict[str, Any]]] = {}
    for r in records:
        strategy = r.get("strategy") or r.get("primary_path") or "unknown"
        strategy_buckets.setdefault(str(strategy), []).append(r)

    per_strategy = {k: _aggregate_latency(v) for k, v in strategy_buckets.items()}

    return {
        "status": "ok",
        "count": count,
        "avg_total_ms": round(avg(total_ms), 2),
        "avg_total_tokens": round(avg(tokens), 2),
        "avg_total_cost_usd": round(avg(costs), 6),
        "cache_hit_rate": round(sum(1 for x in cache_hits if x) / len(cache_hits), 4) if cache_hits else 0.0,
        "windowed_latency": window_stats,
        "per_strategy": per_strategy,
    }


# -----------------------------------------------------------------------------
# Data quality (best-effort)
# -----------------------------------------------------------------------------


def run_data_quality(output_dir: Path, timestamp: str) -> Dict[str, Any]:
    t0 = time.monotonic()
    out_json = output_dir / f"rag_quality_check_{timestamp}.json"
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "scripts" / "rag_quality_check.py"),
        "--output-json",
        str(out_json),
    ]
    raw = run_cmd(cmd, cwd=PROJECT_ROOT, timeout_sec=TIMEOUT_DATA_QUALITY)
    payload = read_json_if_exists(out_json)
    duration = time.monotonic() - t0

    status = "ok" if raw["returncode"] == 0 else ("timeout" if raw["returncode"] == -2 else "error")
    return make_module_result(
        status=status,
        duration_sec=duration,
        error=raw.get("stderr") if status != "ok" else None,
        report_json=str(out_json),
        summary=payload or {},
        raw=raw,
    )


def run_nvda_scope_eval(output_dir: Path, timestamp: str) -> Dict[str, Any]:
    t0 = time.monotonic()
    out_json = output_dir / f"nvda_scope_backfill_eval_{timestamp}.json"
    out_md = output_dir / f"nvda_scope_backfill_eval_{timestamp}.md"
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "scripts" / "nvda_scope_backfill_eval.py"),
        "--no-backfill",
        "--dry-run",
        "--output-json",
        str(out_json),
        "--output-md",
        str(out_md),
    ]
    raw = run_cmd(cmd, cwd=PROJECT_ROOT, timeout_sec=TIMEOUT_NVDA_SCOPE)
    payload = read_json_if_exists(out_json)
    duration = time.monotonic() - t0
    status = "ok" if raw["returncode"] == 0 else ("timeout" if raw["returncode"] == -2 else "error")

    return make_module_result(
        status=status,
        duration_sec=duration,
        error=raw.get("stderr") if status != "ok" else None,
        report_json=str(out_json),
        report_md=str(out_md),
        summary=(payload or {}).get("metrics") or {},
        raw=raw,
    )


# -----------------------------------------------------------------------------
# Routing eval
# -----------------------------------------------------------------------------


def run_routing_eval(output_dir: Path, timestamp: str) -> Dict[str, Any]:
    t0 = time.monotonic()
    out_json = output_dir / f"query_router_eval_{timestamp}.json"
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "scripts" / "evaluate_query_router.py"),
        "--output",
        str(out_json),
    ]
    raw = run_cmd(cmd, cwd=PROJECT_ROOT, timeout_sec=TIMEOUT_ROUTING)
    payload = read_json_if_exists(out_json)
    duration = time.monotonic() - t0
    status = "ok" if raw["returncode"] == 0 else ("timeout" if raw["returncode"] == -2 else "error")

    summary = {}
    if payload:
        summary = {
            "primary_accuracy": payload.get("primary_accuracy"),
            "entity_recall": payload.get("entity_recall"),
        }

    return make_module_result(
        status=status,
        duration_sec=duration,
        error=raw.get("stderr") if status != "ok" else None,
        report_json=str(out_json),
        summary=summary,
        raw=raw,
    )


# -----------------------------------------------------------------------------
# Graph eval
# -----------------------------------------------------------------------------


def run_graph_eval(output_dir: Path, timestamp: str) -> Dict[str, Any]:
    t0 = time.monotonic()
    out_json = output_dir / f"nvda_2hop_eval_{timestamp}.json"
    out_md = output_dir / f"nvda_2hop_eval_{timestamp}.md"
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "scripts" / "evaluate_nvda_2hop.py"),
        "--report-json",
        str(out_json),
        "--report-md",
        str(out_md),
    ]
    raw = run_cmd(cmd, cwd=PROJECT_ROOT, timeout_sec=TIMEOUT_GRAPH)
    payload = read_json_if_exists(out_json)
    duration = time.monotonic() - t0
    status = "ok" if raw["returncode"] == 0 else ("timeout" if raw["returncode"] == -2 else "error")

    return make_module_result(
        status=status,
        duration_sec=duration,
        error=raw.get("stderr") if status != "ok" else None,
        report_json=str(out_json),
        report_md=str(out_md),
        summary=(payload or {}).get("summary") or {},
        raw=raw,
    )


# -----------------------------------------------------------------------------
# Full RAGAS/LLM eval
# -----------------------------------------------------------------------------


def run_auto_eval(output_dir: Path) -> Dict[str, Any]:
    t0 = time.monotonic()
    cmd = [
        sys.executable,
        str(PROJECT_ROOT / "scripts" / "auto_eval_system.py"),
        "--output-dir",
        str(output_dir),
    ]
    raw = run_cmd(cmd, cwd=PROJECT_ROOT, timeout_sec=TIMEOUT_AUTO_EVAL)

    # auto_eval_system writes to PROJECT_ROOT/evaluation_results by default;
    # when output-dir flag is supported, it should respect output_dir.
    report_root = output_dir
    reports = sorted(report_root.glob("evaluation_results_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not reports:
        fallback_root = PROJECT_ROOT / "evaluation_results"
        reports = sorted(fallback_root.glob("evaluation_results_*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    latest = reports[0] if reports else None
    payload = read_json_if_exists(latest) if latest else None

    duration = time.monotonic() - t0
    status = "ok" if raw["returncode"] == 0 else ("timeout" if raw["returncode"] == -2 else "error")

    return make_module_result(
        status=status,
        duration_sec=duration,
        error=raw.get("stderr") if status != "ok" else None,
        report_json=str(latest) if latest else None,
        summary=(payload or {}).get("summary") or {},
        raw=raw,
    )


# -----------------------------------------------------------------------------
# Env preflight
# -----------------------------------------------------------------------------


def validate_env(mode: str, graph: str) -> Dict[str, List[str]]:
    missing: Dict[str, List[str]] = {}

    def _req(module: str, keys: List[str]) -> None:
        miss = [k for k in keys if not os.getenv(k)]
        if miss:
            missing[module] = miss

    _req("data_quality", ["DATABASE_URL", "NVIDIA_API_KEY"])
    _req("nvda_scope", ["DATABASE_URL"])

    if graph == "on":
        _req("graph", ["NEO4J_PASSWORD"])

    if mode == "full":
        _req("generation", ["DATABASE_URL", "NVIDIA_API_KEY", "DEEPSEEK_API_KEY"])

    return missing


# -----------------------------------------------------------------------------
# Report writing
# -----------------------------------------------------------------------------


def build_markdown_report(report: Dict[str, Any]) -> str:
    meta = report.get("meta", {})
    modules = report.get("modules", {})
    lines = [
        "# Unified RAG Evaluation Report",
        "",
        f"- Generated at (ISO): {meta.get('timestamp_iso')}",
        f"- Generated at (Filename): {meta.get('timestamp')}",
        f"- Mode: {meta.get('mode')}",
        f"- Graph eval: {meta.get('graph')}",
        f"- Total duration (sec): {meta.get('total_duration_sec')}",
        "",
        "## Timing Summary",
    ]

    for name, payload in modules.items():
        lines.append(f"- {name}: {payload.get('duration_sec')} sec ({payload.get('status')})")

    lines.append("")
    lines.append("## Summary")

    summary = report.get("summary", {})
    for k, v in summary.items():
        lines.append(f"- {k}: {v}")

    lines.append("")
    lines.append("## Module Results")

    for name, payload in modules.items():
        lines.append("")
        lines.append(f"### {name}")
        for key in ["status", "duration_sec", "reason", "error", "report_json", "report_md"]:
            val = payload.get(key)
            if val:
                lines.append(f"- {key}: `{val}`")
        if payload.get("summary"):
            lines.append(f"- summary: `{json.dumps(payload['summary'], ensure_ascii=False)}`")
        if payload.get("raw"):
            lines.append(f"- raw: `{json.dumps(payload['raw'], ensure_ascii=False)}`")

    return "\n".join(lines) + "\n"


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Unified RAG evaluation agent")
    p.add_argument("--mode", choices=["lite", "full"], default="lite")
    p.add_argument("--graph", choices=["on", "off"], default="on")
    p.add_argument("--output-dir", default=str(OUTPUT_DIR_DEFAULT))
    return p.parse_args()


def main() -> int:
    args = parse_args()
    timestamp = now_ts()
    timestamp_iso = now_iso()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    t0_total = time.monotonic()

    # Always refresh inventory
    inventory_path = output_dir / "rag_eval_inventory.md"
    generate_inventory_report(inventory_path)

    modules: Dict[str, Any] = {}

    # Preflight
    missing = validate_env(args.mode, args.graph)

    # telemetry
    t0 = time.monotonic()
    tele_stats = compute_telemetry(PROJECT_ROOT / "config" / "rag_telemetry.jsonl")
    tele_status = tele_stats.get("status")
    if tele_status in {"missing", "empty"}:
        tele_status = "degraded"
    modules["telemetry"] = make_module_result(
        status=tele_status,
        duration_sec=time.monotonic() - t0,
        reason=tele_stats.get("status") if tele_stats.get("status") in {"missing", "empty"} else None,
        summary=tele_stats,
    )

    # data quality
    if "data_quality" in missing:
        modules["data_quality"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason=f"missing env: {', '.join(missing['data_quality'])}",
        )
    else:
        modules["data_quality"] = run_data_quality(output_dir, timestamp)

    # nvda scope eval
    if "nvda_scope" in missing:
        modules["nvda_scope"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason=f"missing env: {', '.join(missing['nvda_scope'])}",
        )
    else:
        modules["nvda_scope"] = run_nvda_scope_eval(output_dir, timestamp)

    # routing
    modules["routing"] = run_routing_eval(output_dir, timestamp)

    # graph eval (optional)
    if args.graph == "off":
        modules["graph"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason="graph eval disabled",
        )
    elif "graph" in missing:
        modules["graph"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason=f"missing env: {', '.join(missing['graph'])}",
        )
    else:
        modules["graph"] = run_graph_eval(output_dir, timestamp)

    # full eval (RAGAS/LLM)
    if args.mode == "full":
        if "generation" in missing:
            modules["generation"] = make_module_result(
                status="skipped",
                duration_sec=0.0,
                reason=f"missing env: {', '.join(missing['generation'])}",
            )
        else:
            modules["generation"] = run_auto_eval(output_dir)
        modules["retrieval"] = make_module_result(
            status="degraded",
            duration_sec=0.0,
            reason="retrieval metrics are included in auto_eval_system output",
        )
    else:
        modules["generation"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason="lite mode disables LLM/RAGAS evaluation",
        )
        modules["retrieval"] = make_module_result(
            status="skipped",
            duration_sec=0.0,
            reason="lite mode avoids auto_eval_system (LLM dependency)",
        )

    total_duration = time.monotonic() - t0_total

    # summary (keep backward compatibility)
    summary = {
        "inventory": str(inventory_path),
        "mode": args.mode,
        "graph": args.graph,
        "modules": {k: v.get("status") for k, v in modules.items()},
    }

    report = {
        "meta": {
            "timestamp": timestamp,
            "timestamp_iso": timestamp_iso,
            "mode": args.mode,
            "graph": args.graph,
            "output_dir": str(output_dir),
            "total_duration_sec": round(total_duration, 3),
        },
        "summary": summary,
        "modules": modules,
    }

    report_json = output_dir / f"eval_agent_{timestamp}.json"
    report_md = output_dir / f"eval_agent_{timestamp}.md"
    safe_write_text(report_json, json.dumps(report, ensure_ascii=False, indent=2))
    safe_write_text(report_md, build_markdown_report(report))

    print(f"Inventory: {inventory_path}")
    print(f"Report JSON: {report_json}")
    print(f"Report MD: {report_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
