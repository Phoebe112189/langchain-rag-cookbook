from __future__ import annotations

import json
import math
import os
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from dotenv import load_dotenv

try:
    from financial_metrics import (
        compute_composite_score,
        compute_financial_scores,
    )
    FINANCIAL_METRICS_AVAILABLE = True
except ImportError:
    FINANCIAL_METRICS_AVAILABLE = False
    compute_financial_scores = None  # type: ignore[assignment]
    compute_composite_score = None  # type: ignore[assignment]

PROJECT_ROOT = Path(__file__).resolve().parents[2]
for env_path in (PROJECT_ROOT / ".env", PROJECT_ROOT.parent / ".env"):
    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=True)
load_dotenv(override=True)

RAGAS_AVAILABLE = True
try:
    import ragas
    from datasets import Dataset
    from ragas import evaluate
except ImportError as exc:
    RAGAS_AVAILABLE = False
    _RAGAS_IMPORT_ERROR = exc
else:
    _RAGAS_IMPORT_ERROR = None

RAGAS_HAS_WRAPPER = False
LangchainLLMWrapper = None
LangchainEmbeddingsWrapper = None

if RAGAS_AVAILABLE:
    try:
        from ragas.metrics import Faithfulness, ContextRecall, AnswerRelevancy
        try:
            from ragas.metrics import ContextPrecision
        except Exception:
            ContextPrecision = None
        try:
            from ragas.metrics import ContextEntityRecall
        except Exception:
            ContextEntityRecall = None
        try:
            from ragas.llms import LangchainLLMWrapper as _LLMWrapper
            from ragas.embeddings import LangchainEmbeddingsWrapper as _EmbWrapper
            LangchainLLMWrapper = _LLMWrapper
            LangchainEmbeddingsWrapper = _EmbWrapper
            RAGAS_HAS_WRAPPER = True
        except Exception:
            pass
    except ImportError as exc:
        RAGAS_AVAILABLE = False
        _RAGAS_IMPORT_ERROR = exc

try:
    from rag.llm_factory import build_primary_llm
except Exception as exc:  # pragma: no cover - import fallback
    build_primary_llm = None
    _LLM_IMPORT_ERROR = exc
else:
    _LLM_IMPORT_ERROR = None


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def load_json_file(path: Path) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json_file(path: Path, payload: Any) -> None:
    ensure_dir(path.parent)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def safe_float(value: Any, default: Optional[float] = 0.0) -> Optional[float]:
    if value is None:
        return default
    try:
        v = float(value)
        if math.isnan(v) or math.isinf(v):
            return default
        return v
    except Exception:
        return default


def safe_avg(values: Sequence[Any]) -> float:
    clean: List[float] = []
    for v in values:
        if v is None:
            continue
        try:
            fv = float(v)
            if not (math.isnan(fv) or math.isinf(fv)):
                clean.append(fv)
        except Exception:
            continue
    return sum(clean) / len(clean) if clean else 0.0


def ensure_context_list(ctx: Any) -> List[str]:
    if isinstance(ctx, list) and ctx:
        return [str(x) for x in ctx]
    if ctx is None:
        return [""]
    return [str(ctx)]


def _normalize_item(item: Dict[str, Any]) -> Dict[str, Any]:
    normalized = dict(item)
    if "ground_truth_en" not in normalized and normalized.get("ground_truth"):
        normalized["ground_truth_en"] = normalized.get("ground_truth")
    if "ground_truth_mode" not in normalized:
        normalized["ground_truth_mode"] = "bundle"
    if "contexts" in normalized:
        normalized["contexts"] = [str(c) for c in ensure_context_list(normalized["contexts"])]
    if "context_metadata" in normalized and normalized["context_metadata"] is None:
        normalized["context_metadata"] = []
    return normalized


def load_eval_bundle(bundle_path: Path) -> List[Dict[str, Any]]:
    if not bundle_path.exists():
        raise FileNotFoundError(f"bundle not found: {bundle_path}")
    if bundle_path.suffix.lower() == ".jsonl":
        items: List[Dict[str, Any]] = []
        with open(bundle_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                if isinstance(obj, dict):
                    items.append(_normalize_item(obj))
        return items

    payload = load_json_file(bundle_path)
    if isinstance(payload, list):
        return [_normalize_item(item) for item in payload if isinstance(item, dict)]
    if isinstance(payload, dict):
        if "detailed_results" in payload and isinstance(payload["detailed_results"], list):
            return [_normalize_item(item) for item in payload["detailed_results"] if isinstance(item, dict)]
        if "items" in payload and isinstance(payload["items"], list):
            return [_normalize_item(item) for item in payload["items"] if isinstance(item, dict)]
    raise ValueError(f"unsupported bundle shape: {bundle_path}")


def strip_for_bundle(item: Dict[str, Any], keep_scores: bool = False) -> Dict[str, Any]:
    allowed = {
        "id",
        "question",
        "question_en",
        "answer",
        "ground_truth",
        "ground_truth_en",
        "ground_truth_mode",
        "contexts",
        "context_metadata",
        "contexts_n",
        "context_dates",
        "context_sources_topk",
        "semantic_intent",
        "doc_type",
        "ticker",
        "evidence_gate_triggered",
        "serialized_context_has_source",
        "serialized_context_has_time",
        "serialized_context_has_number",
        "failure_reason_auto",
        "eval_context_text",
        "legacy_answer",
        "aligned_answer",
        "answer",
    }
    out = {k: v for k, v in item.items() if k in allowed}
    if keep_scores:
        for k in ("faithfulness", "context_recall", "context_precision", "context_entities_recall", "answer_relevancy", "entity_match"):
            if k in item:
                out[k] = item[k]
    out = _normalize_item(out)
    return out


def export_bundle(payload: Dict[str, Any], *, keep_scores: bool = False) -> Dict[str, Any]:
    items: List[Dict[str, Any]]
    if isinstance(payload, dict) and "detailed_results" in payload:
        items = [strip_for_bundle(x, keep_scores=keep_scores) for x in payload["detailed_results"] if isinstance(x, dict)]
    elif isinstance(payload, dict) and "items" in payload:
        items = [strip_for_bundle(x, keep_scores=keep_scores) for x in payload["items"] if isinstance(x, dict)]
    elif isinstance(payload, list):
        items = [strip_for_bundle(x, keep_scores=keep_scores) for x in payload if isinstance(x, dict)]
    else:
        raise ValueError("unsupported payload shape")

    return {
        "bundle_version": "1.0",
        "generated_at": datetime.now().isoformat(),
        "item_count": len(items),
        "items": items,
    }


def build_eval_llm(temperature: float = 0.1, request_timeout_s: Optional[float] = None):
    if build_primary_llm is None:
        raise RuntimeError(f"build_primary_llm unavailable: {_LLM_IMPORT_ERROR}")
    return build_primary_llm(
        temperature=temperature,
        request_timeout_s=request_timeout_s,
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
    )


def build_eval_embeddings():
    provider = os.getenv("WINDOWS_EVAL_EMBED_PROVIDER", "nvidia").strip().lower()
    if provider not in {"nvidia", "api"}:
        raise RuntimeError(
            f"WINDOWS_EVAL_EMBED_PROVIDER must be nvidia/api, got: {provider}"
        )
    api_key = os.getenv("NVIDIA_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("NVIDIA_API_KEY is required for NVIDIA embedding backend")
    try:
        from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

        return NVIDIAEmbeddings(
            model=os.getenv("WINDOWS_EVAL_NVIDIA_MODEL", "nvidia/nv-embedqa-e5-v5"),
            api_key=api_key,
            truncate="END",
        )
    except Exception as exc:
        raise RuntimeError(f"nvidia embedding init failed: {exc}") from exc


def build_metrics_list():
    if not RAGAS_AVAILABLE:
        return []
    metrics = [Faithfulness(), ContextRecall()]
    if ContextPrecision is not None:
        metrics.append(ContextPrecision())
    if ContextEntityRecall is not None:
        metrics.append(ContextEntityRecall())
    try:
        metrics.append(AnswerRelevancy(strictness=1))
    except TypeError:
        metrics.append(AnswerRelevancy())
    return metrics


def build_dataset(items: List[Dict[str, Any]]) -> Dataset:
    if not items:
        raise ValueError("empty bundle")
    return Dataset.from_dict(
        {
            "user_input": [str(x.get("question", "")) for x in items],
            "response": [str(x.get("answer", "")) for x in items],
            "retrieved_contexts": [ensure_context_list(x.get("contexts")) for x in items],
            "reference": [str(x.get("ground_truth_en") or x.get("ground_truth") or "") for x in items],
        }
    )


def normalize_ragas_record(rec: Dict[str, Any]) -> Dict[str, Any]:
    normalized = {}
    for key, val in rec.items():
        canonical = str(key).lower().replace(" ", "_")
        normalized[canonical] = val
    return normalized


def compute_entity_match(question: str, contexts: List[str], context_metadata: List[Dict[str, Any]]) -> float:
    q = (question or "").upper()
    if not q:
        return 1.0

    ticker = None
    for token in re.findall(r"\b[A-Z]{2,5}\b", q):
        if token not in {"THE", "AND", "FOR", "WITH", "FROM", "THIS", "THAT"}:
            ticker = token
            break
    if not ticker:
        return 1.0

    text = " ".join(contexts or []).upper()
    if ticker in {"SNDK"}:
        return 1.0 if ("SNDK" in text or "WDC" in text) else 0.0
    return 1.0 if ticker in text else 0.0


def compute_ragas_metrics(items: List[Dict[str, Any]], *, max_retries: int = 2, retry_base_delay_sec: float = 2.0, timeout_sec: int = 240, max_workers: int = 1, weight_profile: str = "finance_v1") -> List[Dict[str, Any]]:
    if not RAGAS_AVAILABLE:
        scored = []
        for item in items:
            entity = compute_entity_match(item.get("question", ""), item.get("contexts", []), item.get("context_metadata", []))
            ragas_fallback: Dict[str, Any] = {
                "faithfulness": 0.5,
                "context_recall": 0.5,
                "context_precision": None,
                "context_entities_recall": None,
                "answer_relevancy": 0.5,
                "entity_match": entity,
            }
            fin_scores_fb: Dict[str, Any] = {}
            if FINANCIAL_METRICS_AVAILABLE and compute_financial_scores is not None:
                fin_scores_fb = compute_financial_scores(item, str(item.get("answer", "")))
            all_fb = {**ragas_fallback, **fin_scores_fb}
            composite_fb = 0.0
            if FINANCIAL_METRICS_AVAILABLE and compute_composite_score is not None:
                composite_fb = compute_composite_score(all_fb, profile=weight_profile)
            scored.append({**item, **all_fb, "composite_score": composite_fb})
        return scored

    dataset = build_dataset(items)
    _llm = build_eval_llm(temperature=0.1, request_timeout_s=None)
    _emb = build_eval_embeddings()
    if RAGAS_HAS_WRAPPER and LangchainLLMWrapper and LangchainEmbeddingsWrapper:
        _llm = LangchainLLMWrapper(_llm)
        _emb = LangchainEmbeddingsWrapper(_emb)

    metrics = build_metrics_list()
    if not metrics:
        raise RuntimeError("RAGAS metrics unavailable")

    kwargs = {
        "dataset": dataset,
        "metrics": metrics,
        "llm": _llm,
        "embeddings": _emb,
    }
    try:
        from ragas.run_config import RunConfig
        kwargs["run_config"] = RunConfig(
            timeout=timeout_sec,
            max_retries=max_retries,
            max_wait=timeout_sec,
            max_workers=max_workers,
        )
    except Exception:
        pass

    last_error = None
    raw_records: List[Dict[str, Any]] = []
    for attempt in range(1, max_retries + 1):
        try:
            result = evaluate(**kwargs)
            raw_records = result.to_pandas().to_dict("records")
            break
        except Exception as exc:
            last_error = exc
            if attempt < max_retries:
                time.sleep(retry_base_delay_sec * (2 ** (attempt - 1)))

    if not raw_records:
        raise RuntimeError(f"RAGAS evaluation failed after {max_retries} retries: {last_error}")

    scored: List[Dict[str, Any]] = []
    for item, rec in zip(items, raw_records):
        ragas_result = normalize_ragas_record(rec)
        ragas_scores: Dict[str, Any] = {
            "faithfulness": safe_float(ragas_result.get("faithfulness"), 0.0),
            "context_recall": safe_float(ragas_result.get("context_recall"), 0.0),
            "context_precision": safe_float(ragas_result.get("context_precision"), None),
            "context_entities_recall": safe_float(
                ragas_result.get("context_entity_recall", ragas_result.get("context_entities_recall")),
                None,
            ),
            "answer_relevancy": safe_float(ragas_result.get("answer_relevancy"), 0.0),
            "entity_match": compute_entity_match(item.get("question", ""), item.get("contexts", []), item.get("context_metadata", [])),
        }
        fin_scores: Dict[str, Any] = {}
        if FINANCIAL_METRICS_AVAILABLE and compute_financial_scores is not None:
            fin_scores = compute_financial_scores(item, str(item.get("answer", "")))
        all_scores = {**ragas_scores, **fin_scores}
        composite = 0.0
        if FINANCIAL_METRICS_AVAILABLE and compute_composite_score is not None:
            composite = compute_composite_score(all_scores, profile=weight_profile)
        scored.append({**item, **all_scores, "composite_score": composite})
    return scored


_SCORE_KEYS_RAGAS = [
    "faithfulness",
    "context_recall",
    "context_precision",
    "context_entities_recall",
    "answer_relevancy",
    "entity_match",
]
_SCORE_KEYS_FINANCIAL = [
    "numeric_accuracy",
    "ticker_entity_match",
    "evidence_coverage",
    "risk_factor_coverage",
    "investment_logic_alignment",
]
_ALL_METRIC_KEYS = _SCORE_KEYS_RAGAS + _SCORE_KEYS_FINANCIAL + ["composite_score"]


def compute_summary(results: List[Dict[str, Any]], batch_timeout_rates: Optional[Dict[str, float]] = None) -> Dict[str, Any]:
    total_scores: Dict[str, List[float]] = {k: [] for k in _ALL_METRIC_KEYS}
    timeout_count = 0
    for r in results:
        for key in total_scores:
            val = r.get(key)
            if val is not None:
                total_scores[key].append(float(val))
        if r.get("ragas_eval_fallback") == "ragas_timeout_fallback":
            timeout_count += 1

    avg_scores: Dict[str, Optional[float]] = {}
    for metric, scores in total_scores.items():
        avg_scores[metric] = safe_avg(scores) if scores else None

    # Composite-based failed cases (all items below threshold with failure diagnosis)
    LOW_COMPOSITE_THRESHOLD = 0.5
    low_score_items: List[Dict[str, Any]] = []
    for r in results:
        composite = r.get("composite_score")
        if composite is None:
            # Legacy fallback: use simple average of RAGAS keys
            vals = [r.get(k) for k in _SCORE_KEYS_RAGAS if r.get(k) is not None]
            composite = sum(vals) / len(vals) if vals else 0.0
        if composite < LOW_COMPOSITE_THRESHOLD:
            all_scores_dict = {k: r.get(k) for k in _ALL_METRIC_KEYS}
            # Diagnose which metric pulled the score down most (below 0.5)
            failure_reasons = [
                k for k in _ALL_METRIC_KEYS
                if k != "composite_score"
                and all_scores_dict.get(k) is not None
                and float(all_scores_dict[k]) < 0.5
            ]
            low_score_items.append({
                "question": r.get("question", ""),
                "bucket": r.get("bucket", "unknown"),
                "composite_score": composite,
                "scores": all_scores_dict,
                "failure_reasons": failure_reasons,
            })
    low_score_items.sort(key=lambda x: x["composite_score"])

    # Per-metric top-3 worst questions
    metric_failure_reasons: Dict[str, List[Dict[str, Any]]] = {}
    for metric in _ALL_METRIC_KEYS:
        if metric == "composite_score":
            continue
        metric_sorted = [
            {"question": r.get("question", ""), "score": r.get(metric)}
            for r in results
            if r.get(metric) is not None
        ]
        metric_sorted.sort(key=lambda x: float(x["score"]))
        metric_failure_reasons[metric] = metric_sorted[:3]

    # Bucket-level averages (v2 bundles have a "bucket" field)
    bucket_scores: Dict[str, Dict[str, Optional[float]]] = {}
    bucket_groups: Dict[str, List[Dict[str, Any]]] = {}
    for r in results:
        bucket = r.get("bucket") or "default"
        bucket_groups.setdefault(bucket, []).append(r)
    for bucket, items_b in bucket_groups.items():
        bucket_avgs: Dict[str, List[float]] = {k: [] for k in _ALL_METRIC_KEYS}
        for r in items_b:
            for k in bucket_avgs:
                val = r.get(k)
                if val is not None:
                    bucket_avgs[k].append(float(val))
        bucket_scores[bucket] = {k: (safe_avg(v) if v else None) for k, v in bucket_avgs.items()}

    summary = {
        "total_tests": len(results),
        "average_scores": avg_scores,
        "timeout_count": timeout_count,
        "timeout_rate": (timeout_count / len(results)) if results else 0.0,
        "top_3_failed_cases": low_score_items[:3],
        "low_score_items": low_score_items,
        "metric_failure_reasons": metric_failure_reasons,
        "bucket_scores": bucket_scores,
    }
    if batch_timeout_rates is not None:
        summary["batch_timeout_rates"] = batch_timeout_rates
    return summary


def _score_cell(val: Any) -> str:
    """Format a score value with an emoji indicator for markdown tables."""
    if val is None:
        return "—"
    try:
        f = float(val)
        indicator = "🟢" if f >= 0.7 else ("🟡" if f >= 0.45 else "🔴")
        return f"{indicator} {f:.3f}"
    except Exception:
        return str(val)


def write_markdown_report(path: Path, results: List[Dict[str, Any]], summary: Dict[str, Any], run_id: str) -> None:
    lines: List[str] = []
    lines.append("# A-Stock RAG Eval Report\n\n")
    lines.append(f"- run_id: `{run_id}`\n")
    lines.append(f"- generated_at: `{datetime.now().isoformat()}`\n")
    lines.append(f"- total_tests: `{summary.get('total_tests', 0)}`\n")
    lines.append(f"- timeout_rate: `{summary.get('timeout_rate', 0.0):.4f}`\n\n")

    # --- Overall average scores ---
    lines.append("## Average Scores\n\n")
    lines.append("| metric | score |\n|---|---|\n")
    for metric, val in (summary.get("average_scores") or {}).items():
        lines.append(f"| {metric} | {_score_cell(val)} |\n")

    # --- Bucket heatmap ---
    bucket_scores: Dict[str, Any] = summary.get("bucket_scores") or {}
    if bucket_scores and set(bucket_scores.keys()) - {"default"}:
        lines.append("\n## Bucket-Level Heatmap\n\n")
        all_metrics = sorted({
            m for scores in bucket_scores.values() for m in scores
            if m != "composite_score"
        })
        buckets = sorted(bucket_scores.keys())
        header = "| bucket | composite_score | " + " | ".join(all_metrics) + " |"
        sep = "|---|---| " + " | ".join(["---"] * len(all_metrics)) + " |"
        lines.append(header + "\n")
        lines.append(sep + "\n")
        for bucket in buckets:
            scores_b = bucket_scores[bucket]
            row_vals = [_score_cell(scores_b.get(m)) for m in all_metrics]
            composite_cell = _score_cell(scores_b.get("composite_score"))
            lines.append(f"| {bucket} | {composite_cell} | " + " | ".join(row_vals) + " |\n")

    # --- Low-score items ---
    low_items: List[Dict[str, Any]] = summary.get("low_score_items") or []
    lines.append(f"\n## Low-Score Items (composite < 0.5) — {len(low_items)} found\n\n")
    if low_items:
        for idx, case in enumerate(low_items, 1):
            q = (case.get("question") or "")[:120]
            bucket = case.get("bucket", "—")
            composite = case.get("composite_score", 0.0)
            reasons = ", ".join(case.get("failure_reasons") or []) or "—"
            lines.append(f"**{idx}. [{bucket}]** {q}  \n")
            lines.append(f"   composite={composite:.3f} | failed_metrics: `{reasons}`\n\n")
    else:
        lines.append("_None._\n")

    # --- Per-metric top-3 failures ---
    lines.append("\n## Per-Metric Top-3 Worst Questions\n\n")
    for metric, cases in (summary.get("metric_failure_reasons") or {}).items():
        if not cases:
            continue
        lines.append(f"### {metric}\n\n")
        for c in cases[:3]:
            q = (c.get("question") or "")[:100]
            score_str = _score_cell(c.get("score"))
            lines.append(f"- {score_str} — {q}\n")
        lines.append("\n")

    ensure_dir(path.parent)
    path.write_text("".join(lines), encoding="utf-8")
