#!/usr/bin/env python3
"""
Complete annotation pipeline:
  template -> (multi-query fill) -> QA gating -> auto audit sample -> writeback -> group-safe split -> training-ready outputs

Default input is NVDA scope template JSONL.
No training is performed.

v2: Multi-template heuristic engine + LLM diversity constraints.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import random
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.dataset_utils import (
    normalize_text,
    read_json_or_jsonl,
    save_stats,
    split_indices,
    write_jsonl,
    write_txt,
)

VALID_INTENTS = {
    "single_stock",
    "macro",
    "event",
    "compare",
    "vague",
    "compound",
    "doc_parse",
}
VALID_PRIMARY = {"graph", "vector", "fts5", "hybrid"}

# ---------------------------------------------------------------------------
# Multi-template heuristic engine
# Each template: (format_string, intent_label, expected_primary)
# {entity}, {focus}, and {topic} are substituted at fill time.
# {topic} is extracted from the document title to make queries passage-specific.
# ---------------------------------------------------------------------------
_QUERY_TEMPLATES: List[Tuple[str, str, str]] = [
    ("{entity} 在{topic}方面的 {focus} 表现如何？", "single_stock", "vector"),
    ("{topic}研报中关于 {entity} {focus} 的具体数据是什么？", "single_stock", "fts5"),
    ("分析师对 {entity} {focus} 在{topic}领域的前景怎么看？", "single_stock", "vector"),
    ("{focus} 将如何改变 {entity} 在{topic}中的市场地位？", "single_stock", "hybrid"),
    ("从{topic}角度看，{entity} 的 {focus} 增长逻辑是什么？", "single_stock", "hybrid"),
    ("{entity} 在{topic}的 {focus} 上有哪些竞争优势？", "single_stock", "vector"),
    ("{entity} 与竞争对手在{topic}的 {focus} 方面有何差异？", "compare", "hybrid"),
    ("{entity} 在{topic}的 {focus} 上相比 AMD 有什么优势？", "compare", "graph"),
    ("{topic}领域中，{entity} 和其他厂商在 {focus} 的市场份额对比？", "compare", "hybrid"),
    ("{focus} 对{topic}的整体影响是什么？", "macro", "vector"),
    ("{topic}趋势下，{entity} 的 {focus} 有哪些机遇和风险？", "macro", "fts5"),
    ("当前{topic}的宏观环境对 {focus} 需求意味着什么？", "macro", "vector"),
    ("{topic}中 {focus} 事件的前因后果和关联方有哪些？", "event", "graph"),
    ("{focus} 的最新进展及其对 {entity} 在{topic}中估值的影响？", "event", "vector"),
    ("{entity} 的 {focus} 如何通过{topic}影响其供应链？", "compound", "hybrid"),
    ("{focus} 如何同时影响 {entity} 在{topic}的收入和客户布局？", "compound", "graph"),
]

# Short topic phrases extracted from common title patterns
_TITLE_TOPIC_MAP = [
    ("数据中心", "数据中心"),
    ("AI supply chain", "AI供应链"),
    ("AI chip", "AI芯片"),
    ("Outlook", "半导体展望"),
    ("展望", "半导体展望"),
    ("H200", "H200产品线"),
    ("Vera Rubin", "Vera Rubin平台"),
    ("Power Comment", "电力需求"),
    ("电力", "电力需求"),
    ("OpenAI", "AI平台竞争"),
    ("capex", "资本支出"),
    ("资本支出", "资本支出"),
    ("supply chain", "供应链"),
    ("供应链", "供应链"),
    ("CoWoS", "先进封装"),
    ("TSMC", "晶圆代工"),
]


def _extract_topic(row: Dict[str, Any]) -> str:
    """Extract a short topic phrase from the title or passage to differentiate queries."""
    title = row.get("title", "")
    for pattern, topic in _TITLE_TOPIC_MAP:
        if pattern.lower() in title.lower():
            return topic
    # fallback: use first meaningful segment of title
    if title:
        # take the part before the first dash/underscore, truncate
        for sep in ["-", "_", "—", "：", ":"]:
            if sep in title:
                segment = title.split(sep)[0].strip()
                if len(segment) > 4:
                    return segment[:12]
    return "AI半导体"


def _select_templates(
    passage_fp: str,
    keywords: List[str],
    n: int,
) -> List[Tuple[str, str, str]]:
    """Deterministically select *n* distinct templates based on passage + keywords."""
    selected: List[Tuple[str, str, str]] = []
    used_indices: set = set()
    sources = keywords if keywords else ["核心驱动"]
    for i, kw in enumerate(sources):
        if len(selected) >= n:
            break
        h = int(hashlib.md5(f"{passage_fp}:{kw}:{i}".encode()).hexdigest(), 16)
        idx = h % len(_QUERY_TEMPLATES)
        # avoid same template twice
        attempts = 0
        while idx in used_indices and attempts < len(_QUERY_TEMPLATES):
            idx = (idx + 1) % len(_QUERY_TEMPLATES)
            attempts += 1
        used_indices.add(idx)
        selected.append(_QUERY_TEMPLATES[idx])
    # if we still need more, fill with remaining templates
    while len(selected) < n:
        for idx in range(len(_QUERY_TEMPLATES)):
            if idx not in used_indices:
                used_indices.add(idx)
                selected.append(_QUERY_TEMPLATES[idx])
                if len(selected) >= n:
                    break
        break  # no infinite loop
    return selected


def _heuristic_fill_multi(row: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate 2-3 diverse queries per seed row using template rotation + topic context."""
    passage = normalize_text(row.get("passage") or row.get("context_snippet") or "")
    keywords = row.get("keywords_matched") or []
    entities = row.get("expected_entities") or []
    entity = entities[0] if entities else "该公司"
    topic = _extract_topic(row)
    passage_fp = hashlib.sha1(passage.encode()).hexdigest()

    # if row already has a non-empty, non-template query, keep it as one output
    existing_query = normalize_text(row.get("query", ""))
    has_existing = bool(existing_query) and "相关研报中提到的" not in existing_query

    n_new = max(3, min(4, len(keywords) + 1))
    if has_existing:
        n_new = max(2, n_new - 1)

    templates = _select_templates(passage_fp, keywords, n_new)
    results: List[Dict[str, Any]] = []

    if has_existing:
        results.append({
            **row,
            "query": existing_query,
            "intent_label": row.get("intent_label") or "single_stock",
            "expected_primary": row.get("expected_primary") or "vector",
            "expected_entities": entities or [entity],
            "hard_cases": bool(row.get("hard_cases", False)),
        })

    for i, (tpl, intent, primary) in enumerate(templates):
        focus = keywords[i % len(keywords)] if keywords else "核心驱动"
        query = tpl.format(entity=entity, focus=focus, topic=topic)
        results.append({
            **row,
            "query": query,
            "intent_label": intent,
            "expected_primary": primary,
            "expected_entities": entities or [entity],
            "hard_cases": bool(row.get("hard_cases", False)),
        })

    return results


# ---------------------------------------------------------------------------
# LLM-based multi-query fill
# ---------------------------------------------------------------------------
def _init_llm(model: str, base_url: str):
    try:
        try:
            from langchain_core.messages import HumanMessage
        except ImportError:
            from langchain.schema import HumanMessage
    except Exception as exc:
        raise RuntimeError(f"langchain_openai not available: {exc}") from exc
    if not os.getenv("DEEPSEEK_API_KEY"):
        raise RuntimeError("DEEPSEEK_API_KEY is not set")

    from rag.llm_factory import build_primary_llm

    llm = build_primary_llm(
        temperature=0.7,
        json_mode_for_deepseek=True,
        deepseek_model=model,
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
        deepseek_base_url=base_url,
    )
    return llm, HumanMessage


def _llm_fill_multi(
    row: Dict[str, Any],
    llm,
    HumanMessage,
    allow_fallback: bool,
) -> List[Dict[str, Any]]:
    """Ask LLM to generate 2-3 diverse queries for one passage."""
    passage = normalize_text(row.get("passage") or row.get("context_snippet") or "")
    keywords = row.get("keywords_matched") or []
    entities = row.get("expected_entities") or []
    category = row.get("category", "uncategorized")
    prompt = (
        "你是一名 RAG 训练数据标注专家。请根据下方 passage 生成 2-3 条多样化的中文检索 query。\n\n"
        "严格要求：\n"
        "1. 每条 query 的句式必须不同（禁止以相同短语开头）\n"
        "2. 每条 query 覆盖不同的用户意图（从以下选择）\n"
        "3. 每条 query 对应不同的检索路由（从以下选择）\n"
        "4. 禁止使用「XX 相关研报中提到的 YY 有什么影响」这类模板化句式\n"
        "5. query 应该像真实用户会问的问题\n\n"
        f"可选 intent_label: {sorted(VALID_INTENTS)}\n"
        f"可选 expected_primary: {sorted(VALID_PRIMARY)}\n\n"
        f"Category: {category}\n"
        f"Entities: {entities}\n"
        f"Keywords: {keywords}\n"
        f"Passage:\n{passage[:1500]}\n\n"
        '返回 JSON: {{"queries": [{{"query": "...", "intent_label": "...", '
        '"expected_primary": "...", "hard_cases": false}}, ...]}}\n'
    )
    try:
        resp = llm.invoke([HumanMessage(content=prompt)])
        payload = json.loads(resp.content)
        items = payload.get("queries", [])
        if not items:
            raise ValueError("empty queries array")
        results: List[Dict[str, Any]] = []
        for item in items[:3]:
            q = normalize_text(item.get("query", ""))
            if not q:
                continue
            intent = item.get("intent_label", "single_stock")
            if intent not in VALID_INTENTS:
                intent = "single_stock"
            primary = item.get("expected_primary", "vector")
            if primary not in VALID_PRIMARY:
                primary = "vector"
            results.append({
                **row,
                "query": q,
                "intent_label": intent,
                "expected_primary": primary,
                "expected_entities": entities or row.get("expected_entities", []),
                "hard_cases": bool(item.get("hard_cases", row.get("hard_cases", False))),
            })
        if results:
            return results
        raise ValueError("no valid queries parsed")
    except Exception:
        if not allow_fallback:
            raise
        return _heuristic_fill_multi(row)


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------
def _fingerprint(row: Dict[str, Any]) -> str:
    passage = normalize_text(row.get("passage") or row.get("context_snippet") or "")
    return hashlib.sha1(passage.encode("utf-8")).hexdigest()


def _group_key(row: Dict[str, Any]) -> str:
    return (
        row.get("doc_path")
        or row.get("source_doc")
        or row.get("doc_id")
        or row.get("title")
        or _fingerprint(row)
    )


def _qa_flags(row: Dict[str, Any], min_query_len: int, min_passage_len: int) -> List[str]:
    flags: List[str] = []
    query = normalize_text(row.get("query", ""))
    passage = normalize_text(row.get("passage") or row.get("context_snippet") or "")
    intent = row.get("intent_label")
    primary = row.get("expected_primary")
    entities = row.get("expected_entities") or []

    if not query:
        flags.append("missing_query")
    if len(query) < min_query_len:
        flags.append("short_query")
    if not passage:
        flags.append("missing_passage")
    if len(passage) < min_passage_len:
        flags.append("short_passage")
    if intent not in VALID_INTENTS:
        flags.append("invalid_intent")
    if primary not in VALID_PRIMARY:
        flags.append("invalid_primary")
    if not entities:
        flags.append("missing_entities")
    # only check entity-in-query for single_stock intent
    if intent == "single_stock" and entities and entities[0] not in query:
        flags.append("query_missing_entity")
    return flags


def _build_fasttext_lines(rows: Iterable[Dict[str, Any]]) -> List[str]:
    lines: List[str] = []
    for row in rows:
        label = row.get("intent_label", "single_stock")
        query = normalize_text(row.get("query", ""))
        if not query:
            continue
        lines.append(f"__label__{label} {query}")
    return lines


def _build_router_rows(rows: Iterable[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for row in rows:
        out.append(
            {
                "query": normalize_text(row.get("query", "")),
                "expected_primary": row.get("expected_primary", "vector"),
                "expected_entities": row.get("expected_entities", []),
                "category": row.get("category", "uncategorized"),
                "hard_cases": bool(row.get("hard_cases", False)),
            }
        )
    return out


def _split_by_group(
    rows: List[Dict[str, Any]],
    ratios: Tuple[float, float, float],
    seed: int,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Dict[str, Any]]]:
    group_map: Dict[str, List[Dict[str, Any]]] = {}
    for row in rows:
        group = _group_key(row)
        group_map.setdefault(group, []).append(row)

    groups = list(group_map.items())
    train_idx, valid_idx, test_idx = split_indices(len(groups), ratios, seed)
    train_rows: List[Dict[str, Any]] = []
    valid_rows: List[Dict[str, Any]] = []
    test_rows: List[Dict[str, Any]] = []
    for i in train_idx:
        train_rows.extend(groups[i][1])
    for i in valid_idx:
        valid_rows.extend(groups[i][1])
    for i in test_idx:
        test_rows.extend(groups[i][1])
    return train_rows, valid_rows, test_rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Complete annotation pipeline (no training)")
    parser.add_argument(
        "--input",
        default=str(PROJECT_ROOT / "artifacts" / "nvda_scope_annotation_seed.jsonl"),
        help="Template JSON/JSONL input",
    )
    parser.add_argument(
        "--output-dir",
        default=str(PROJECT_ROOT / "artifacts" / "annotation_pipeline"),
        help="Output directory",
    )
    parser.add_argument("--use-llm", action="store_true", help="Use LLM to fill query/labels")
    parser.add_argument("--llm-model", default=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"))
    parser.add_argument("--llm-base-url", default=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"))
    parser.add_argument("--llm-max", type=int, default=0, help="Max rows to LLM fill (0=all)")
    parser.add_argument("--llm-fallback", action="store_true", help="Fallback to heuristic if LLM fails")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--split", default="0.8,0.1,0.1")
    parser.add_argument("--min-query-len", type=int, default=6)
    parser.add_argument("--min-passage-len", type=int, default=80)
    parser.add_argument("--audit-sample", type=int, default=0, help="Random sample size for auto audit")
    parser.add_argument("--audit-out", default="", help="Audit sample output path (jsonl)")
    parser.add_argument("--audit-seed", type=int, default=42)
    parser.add_argument("--write-back", action="store_true", help="Write back filled annotations")
    parser.add_argument("--write-back-path", default="", help="Writeback target path (jsonl). Default: <output-dir>/annotations_writeback.jsonl")
    args = parser.parse_args()

    rows = read_json_or_jsonl(Path(args.input))
    if not rows:
        print("No rows found.")
        return 1

    llm = None
    HumanMessage = None
    if args.use_llm:
        llm, HumanMessage = _init_llm(args.llm_model, args.llm_base_url)

    # --- Multi-query expansion ---
    filled: List[Dict[str, Any]] = []
    llm_count = 0
    for row in rows:
        if args.use_llm and (args.llm_max == 0 or llm_count < args.llm_max):
            expanded = _llm_fill_multi(row, llm, HumanMessage, allow_fallback=args.llm_fallback)  # type: ignore[arg-type]
            llm_count += 1
        else:
            expanded = _heuristic_fill_multi(row)
        for r in expanded:
            r["query"] = normalize_text(r.get("query", ""))
            r["passage"] = normalize_text(r.get("passage") or r.get("context_snippet") or "")
        filled.extend(expanded)

    # --- QA gating + passage dedupe + query dedupe ---
    qa_counts: Dict[str, int] = {}
    seen_fp = set()
    seen_queries: set = set()
    ready: List[Dict[str, Any]] = []
    needs_review: List[Dict[str, Any]] = []
    for row in filled:
        flags = _qa_flags(row, args.min_query_len, args.min_passage_len)
        for f in flags:
            qa_counts[f] = qa_counts.get(f, 0) + 1
        row["qa_flags"] = flags
        row["annotation_status"] = "needs_review" if flags else "auto_filled"

        # dedupe by (passage, query) pair
        q_norm = normalize_text(row.get("query", ""))
        fp = _fingerprint(row)
        pair_key = f"{fp}:{q_norm}"
        if pair_key in seen_fp:
            qa_counts["deduped"] = qa_counts.get("deduped", 0) + 1
            continue
        seen_fp.add(pair_key)

        # track query-level uniqueness (for stats, not filtering)
        seen_queries.add(q_norm)

        if flags:
            needs_review.append(row)
        else:
            ready.append(row)

    # Auto audit sample (random subset of ready)
    audit_rows: List[Dict[str, Any]] = []
    if args.audit_sample and ready:
        rng = random.Random(args.audit_seed)
        sample_n = min(args.audit_sample, len(ready))
        audit_rows = rng.sample(ready, sample_n)
        for r in audit_rows:
            r["audit_sample"] = True

    ratios = tuple(float(x) for x in args.split.split(","))
    train_rows, valid_rows, test_rows = _split_by_group(ready, ratios, args.seed)

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    split_dir = out_dir / "splits"
    split_dir.mkdir(parents=True, exist_ok=True)

    write_jsonl(out_dir / "annotations_ready.jsonl", ready)
    write_jsonl(out_dir / "annotations_needs_review.jsonl", needs_review)
    write_txt(out_dir / "intent_training_data.txt", _build_fasttext_lines(ready))
    write_jsonl(out_dir / "router_dataset.jsonl", _build_router_rows(ready))
    if audit_rows:
        audit_out = Path(args.audit_out) if args.audit_out else out_dir / "audit_sample.jsonl"
        write_jsonl(audit_out, audit_rows)
    write_jsonl(split_dir / "train.jsonl", train_rows)
    write_jsonl(split_dir / "valid.jsonl", valid_rows)
    write_jsonl(split_dir / "test.jsonl", test_rows)

    # Writeback (optional)
    if args.write_back:
        writeback_path = Path(args.write_back_path) if args.write_back_path else out_dir / "annotations_writeback.jsonl"
        if writeback_path.resolve() == Path(args.input).resolve():
            backup_path = Path(args.input).with_suffix(Path(args.input).suffix + ".bak")
            backup_path.write_text(Path(args.input).read_text(encoding="utf-8"), encoding="utf-8")
        write_jsonl(writeback_path, filled)

    # FastText lines
    write_txt(split_dir / "intent_train.txt", _build_fasttext_lines(train_rows))
    write_txt(split_dir / "intent_valid.txt", _build_fasttext_lines(valid_rows))
    write_txt(split_dir / "intent_test.txt", _build_fasttext_lines(test_rows))

    # Router dataset
    write_jsonl(split_dir / "router_train.jsonl", _build_router_rows(train_rows))
    write_jsonl(split_dir / "router_valid.jsonl", _build_router_rows(valid_rows))
    write_jsonl(split_dir / "router_test.jsonl", _build_router_rows(test_rows))

    # --- Diversity stats ---
    ready_queries = [normalize_text(r.get("query", "")) for r in ready]
    unique_queries = set(ready_queries)
    intent_dist = collections.Counter(r.get("intent_label") for r in ready)
    primary_dist = collections.Counter(r.get("expected_primary") for r in ready)

    stats = {
        "input": args.input,
        "output_dir": str(out_dir),
        "total_seed": len(rows),
        "filled_expanded": len(filled),
        "ready": len(ready),
        "needs_review": len(needs_review),
        "unique_queries": len(unique_queries),
        "unique_query_ratio": round(len(unique_queries) / max(len(ready), 1), 4),
        "intent_distribution": dict(intent_dist),
        "primary_distribution": dict(primary_dist),
        "train": len(train_rows),
        "valid": len(valid_rows),
        "test": len(test_rows),
        "split": args.split,
        "seed": args.seed,
        "audit_sample": len(audit_rows),
        "qa_flags": qa_counts,
    }
    save_stats(out_dir / "qa_report.json", stats)
    print(f"Pipeline done: {out_dir}")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
