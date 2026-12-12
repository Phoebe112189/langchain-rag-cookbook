#!/usr/bin/env python3
"""
Rule-layer extraction (schema + regex only):
- Basic metadata fields (reuse extract_report_metadata.py)
- High-precision candidate relations for later model comparison
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Set

from extract_report_metadata import (
    AMBIGUOUS_TICKERS,
    build_matchers,
    extract_metadata_for_folder,
    load_json,
    load_master_ticker_aliases,
    load_folder_list,
    pick_first_file,
    pick_random_folders,
    strip_html,
)


SENTENCE_SPLIT_RE = re.compile(r"[。！？!?;\n]+")
TICKER_TOKEN_RE = re.compile(r"\b([A-Z]{2,5})(?:\.[A-Z]{1,4})?\b")
MONEY_RE = re.compile(r"(?:\$|US\$|USD|RMB|CNY|HK\$|¥)\s?\d", flags=re.IGNORECASE)
PERCENT_RE = re.compile(r"\d+(?:\.\d+)?\s?%")
NUMBER_RE = re.compile(r"\b\d+(?:\.\d+)?(?:bn|b|m|k|x)?\b", flags=re.IGNORECASE)
MULTIPLE_RE = re.compile(r"\b\d+(?:\.\d+)?x\b", flags=re.IGNORECASE)
TARGET_PRICE_VALUE_RE = re.compile(
    r"(?:target price|price target|目标价)[^\n]{0,32}(?:\$|US\$|USD|RMB|CNY|HK\$|¥)?\s?\d",
    flags=re.IGNORECASE,
)

COMPARE_KEYWORDS = [
    "vs",
    "versus",
    "better than",
    "outperform",
    "underperform",
    "ahead of",
    "behind",
    "优于",
    "劣于",
    "超过",
    "落后",
    "相比",
    "对比",
]

COST_PERF_KEYWORDS = [
    "cost",
    "tco",
    "roi",
    "yield",
    "latency",
    "throughput",
    "efficiency",
    "成本",
    "效益",
    "良率",
    "延迟",
    "吞吐",
    "效率",
]

SUPPLY_KEYWORDS = ["supply", "supplies", "供应", "供货", "供给"]
MANUFACTURE_KEYWORDS = ["manufacture", "manufactures", "fab", "代工", "生产", "量产"]
USE_TECH_KEYWORDS = ["use", "uses", "adopt", "adopts", "采用", "搭载", "基于"]
COMPETE_KEYWORDS = ["compete", "competition", "rival", "竞争", "对手", "替代"]

FORECAST_VERBS = ["expect", "guide", "forecast", "预计", "预期", "指引", "上调", "下调", "raise estimates"]
RATING_WORDS = ["buy", "sell", "neutral", "overweight", "underweight", "增持", "买入", "卖出", "中性"]
TARGET_PRICE_WORDS = ["target price", "price target", "目标价"]

DISCLAIMER_KEYWORDS = [
    "important disclosures",
    "analyst certification",
    "investment ratings are",
    "research ratings distribution",
    "investment banking clients",
    "for important disclosures",
    "not an offer",
    "prospectus",
    "key investor information",
    "past performance",
    "this communication",
    "copyright",
    "disclaimer",
    "评级说明",
    "风险提示",
    "免责声明",
    "投资建议",
    "适当性",
]

# Use shared AMBIGUOUS_TICKERS from extract_report_metadata (imported above).
# Add rule-layer-specific additions here if needed:
_RULE_LAYER_EXTRA_AMBIGUOUS = {"ETR"}
_EFFECTIVE_AMBIGUOUS = AMBIGUOUS_TICKERS | _RULE_LAYER_EXTRA_AMBIGUOUS

METRIC_CONCEPTS = {
    "METRIC_REVENUE": ["revenue", "sales", "营收", "收入"],
    "METRIC_EPS": ["eps", "每股收益"],
    "METRIC_MARGIN": ["gross margin", "operating margin", "毛利率", "利润率"],
    "METRIC_PRICE_TARGET": ["target price", "price target", "目标价"],
}


class NodeType(str, Enum):
    COMPANY = "COMPANY"
    METRIC = "METRIC"
    SIGNAL = "SIGNAL"
    UNKNOWN = "UNKNOWN"


class RelationType(str, Enum):
    SUPPLIES = "SUPPLIES"
    MANUFACTURES = "MANUFACTURES"
    USES_TECHNOLOGY = "USES_TECHNOLOGY"
    COMPETES_WITH = "COMPETES_WITH"
    COST_BENEFIT = "COST_BENEFIT"
    FORECAST_METRIC = "FORECAST_METRIC"
    RATING_ACTION = "RATING_ACTION"


ALLOWED_RELATION_MATRIX: Dict[tuple[NodeType, NodeType], Set[RelationType]] = {
    (NodeType.COMPANY, NodeType.COMPANY): {
        RelationType.SUPPLIES,
        RelationType.MANUFACTURES,
        RelationType.USES_TECHNOLOGY,
        RelationType.COMPETES_WITH,
        RelationType.COST_BENEFIT,
    },
    (NodeType.COMPANY, NodeType.METRIC): {
        RelationType.FORECAST_METRIC,
    },
    (NodeType.COMPANY, NodeType.SIGNAL): {
        RelationType.RATING_ACTION,
    },
}


RELATION_MIN_CONFIDENCE: Dict[RelationType, float] = {
    RelationType.SUPPLIES: 0.86,
    RelationType.MANUFACTURES: 0.85,
    RelationType.USES_TECHNOLOGY: 0.85,
    RelationType.COMPETES_WITH: 0.84,
    RelationType.COST_BENEFIT: 0.88,
    RelationType.FORECAST_METRIC: 0.80,
    RelationType.RATING_ACTION: 0.90,
}


@dataclass
class Mention:
    ticker: str
    start: int
    end: int


def contains_any(text: str, keywords: List[str]) -> bool:
    low = text.lower()
    return any(k.lower() in low for k in keywords)


def has_numeric_anchor(text: str) -> bool:
    return bool(MONEY_RE.search(text) or PERCENT_RE.search(text) or NUMBER_RE.search(text))


def has_financial_value(text: str) -> bool:
    return bool(MONEY_RE.search(text) or PERCENT_RE.search(text) or MULTIPLE_RE.search(text))


def is_disclaimer_span(text: str) -> bool:
    low = text.lower()
    return any(k in low for k in DISCLAIMER_KEYWORDS)


def split_sentences(text: str) -> List[str]:
    chunks = [c.strip() for c in SENTENCE_SPLIT_RE.split(text) if c.strip()]
    out: List[str] = []
    for c in chunks:
        # Keep reasonably long spans only to reduce noise.
        # Relaxed from 30 to 15 to capture short list items like "NXPI: Buy, $260 PO"
        if len(c) < 15:
            continue
        # Remove HTML/table fragments; table logic is handled separately.
        low = c.lower()
        if "<table" in low or "<tr" in low or "<td" in low:
            continue
        if is_disclaimer_span(c):
            continue
        out.append(c)
    return out


def detect_mentions(sentence: str, ticker_universe: Set[str]) -> List[Mention]:
    found: List[Mention] = []
    for m in TICKER_TOKEN_RE.finditer(sentence):
        raw = m.group(1).upper()
        # Skip compounds like "MET-233i" (drug/product codes, not ticker mentions).
        if m.end(1) < len(sentence) and sentence[m.end(1)] == "-":
            continue
        if raw not in ticker_universe:
            continue
        if raw in _EFFECTIVE_AMBIGUOUS:
            continue
        found.append(Mention(ticker=raw, start=m.start(1), end=m.end(1)))
    # Deduplicate by (ticker, start, end)
    uniq = {(x.ticker, x.start, x.end): x for x in found}
    out = list(uniq.values())
    out.sort(key=lambda x: x.start)
    return out


def ordered_unique_tickers(mentions: List[Mention]) -> List[str]:
    seen = set()
    out = []
    for m in mentions:
        if m.ticker not in seen:
            seen.add(m.ticker)
            out.append(m.ticker)
    return out


def find_directional_pair(sentence: str, mentions: List[Mention], keywords: List[str]) -> Optional[tuple[str, str]]:
    low = sentence.lower()
    # First try: keyword in bridge between two tickers (high confidence)
    for i in range(len(mentions)):
        for j in range(i + 1, len(mentions)):
            left = mentions[i]
            right = mentions[j]
            if left.ticker == right.ticker:
                continue
            bridge = low[left.end:right.start]
            if any(k.lower() in bridge for k in keywords):
                return left.ticker, right.ticker
    # Fallback: keyword anywhere in sentence with ≥2 tickers (lower confidence but still useful)
    if len(mentions) >= 2 and any(k.lower() in low for k in keywords):
        tickers_seen = []
        for m in mentions:
            if m.ticker not in tickers_seen:
                tickers_seen.append(m.ticker)
            if len(tickers_seen) >= 2:
                return tickers_seen[0], tickers_seen[1]
    return None


def find_keyword_pairs(
    sentence: str,
    mentions: List[Mention],
    keywords: List[str],
    max_pairs: int = 2,
) -> List[tuple[str, str]]:
    pairs: List[tuple[str, str]] = []
    low = sentence.lower()
    for i in range(len(mentions) - 1):
        left = mentions[i]
        right = mentions[i + 1]
        if left.ticker == right.ticker:
            continue
        bridge = low[left.end:right.start]
        if len(bridge) > 40:
            continue
        if any(k.lower() in bridge for k in keywords):
            pairs.append((left.ticker, right.ticker))
            if len(pairs) >= max_pairs:
                break
    return pairs


def relation_entry(
    source: str,
    target: str,
    rel_type: str,
    evidence: str,
    confidence: float,
    pattern_id: str,
    observation_time: Optional[int],
    knowledge_depth: Optional[str],
    mapped_enum_type: Optional[str] = None,
) -> Dict[str, Any]:
    return {
        "source_eid_candidate": source,
        "target_eid_candidate": target,
        "relation_type_candidate": rel_type,
        "mapped_enum_type": mapped_enum_type,
        "evidence": evidence[:260],
        "confidence_rule": round(confidence, 2),
        "pattern_id": pattern_id,
        "observation_time": observation_time,
        "knowledge_depth": knowledge_depth,
        "extractor": "rule_schema_regex_hp_v3",
    }


def infer_node_type(node: str, ticker_universe: Set[str]) -> NodeType:
    v = (node or "").strip().upper()
    if not v:
        return NodeType.UNKNOWN
    if v in ticker_universe:
        return NodeType.COMPANY
    if v.startswith("METRIC_"):
        return NodeType.METRIC
    if v.endswith("_SIGNAL"):
        return NodeType.SIGNAL
    return NodeType.UNKNOWN


def validate_candidate_schema(c: Dict[str, Any], ticker_universe: Set[str]) -> Optional[str]:
    source = str(c.get("source_eid_candidate", "")).strip()
    target = str(c.get("target_eid_candidate", "")).strip()
    rel_raw = str(c.get("relation_type_candidate", "")).strip().upper()
    conf = float(c.get("confidence_rule", 0) or 0)
    evidence = str(c.get("evidence", "")).strip()

    if not source or not target or not rel_raw:
        return "missing_core_fields"
    if len(evidence) < 20:
        return "evidence_too_short"

    try:
        rel_type = RelationType(rel_raw)
    except ValueError:
        return "unknown_relation_type"

    src_type = infer_node_type(source, ticker_universe)
    tgt_type = infer_node_type(target, ticker_universe)
    if src_type == NodeType.UNKNOWN or tgt_type == NodeType.UNKNOWN:
        return "unknown_node_type"

    allowed = ALLOWED_RELATION_MATRIX.get((src_type, tgt_type), set())
    if rel_type not in allowed:
        return f"matrix_block:{src_type.value}->{tgt_type.value}"

    min_conf = RELATION_MIN_CONFIDENCE.get(rel_type, 0.0)
    if conf < min_conf:
        return f"low_confidence<{min_conf:.2f}"

    if src_type == NodeType.COMPANY and tgt_type == NodeType.COMPANY and source == target:
        return "self_loop_company_relation"

    if rel_type == RelationType.FORECAST_METRIC and not target.startswith("METRIC_"):
        return "invalid_metric_target"
    if rel_type == RelationType.RATING_ACTION and target != "RATING_SIGNAL":
        return "invalid_rating_target"

    return None


def apply_schema_guardrails(
    cands: List[Dict[str, Any]],
    ticker_universe: Set[str],
) -> tuple[List[Dict[str, Any]], Dict[str, Any]]:
    accepted: List[Dict[str, Any]] = []
    reject_reasons: Dict[str, int] = {}

    for c in cands:
        reason = validate_candidate_schema(c, ticker_universe)
        if reason:
            reject_reasons[reason] = reject_reasons.get(reason, 0) + 1
            continue
        accepted.append(c)

    stats = {
        "raw_candidate_count": len(cands),
        "accepted_candidate_count": len(accepted),
        "rejected_candidate_count": len(cands) - len(accepted),
        "reject_reasons": reject_reasons,
    }
    return accepted, stats


def generate_sentence_relation_candidates(
    sentence: str,
    mentions: List[Mention],
    observation_time: Optional[int],
    knowledge_depth: Optional[str],
) -> List[Dict[str, Any]]:
    if is_disclaimer_span(sentence):
        return []

    cands: List[Dict[str, Any]] = []
    tickers = ordered_unique_tickers(mentions)

    if len(tickers) >= 2:
        # Comparative / competition with numerical anchor only.
        if contains_any(sentence, COMPARE_KEYWORDS) and has_numeric_anchor(sentence):
            rel_type = "COST_BENEFIT" if contains_any(sentence, COST_PERF_KEYWORDS) else "COMPETES_WITH"
            mapped = rel_type if rel_type in {"COST_BENEFIT", "COMPETES_WITH"} else None
            conf = 0.91 if rel_type == "COST_BENEFIT" else 0.86
            compare_pairs = find_keyword_pairs(sentence, mentions, COMPARE_KEYWORDS, max_pairs=3)
            for a, b in compare_pairs:
                cands.append(
                    relation_entry(
                        source=a,
                        target=b,
                        rel_type=rel_type,
                        evidence=sentence,
                        confidence=conf,
                        pattern_id="sent_compare_pair",
                        observation_time=observation_time,
                        knowledge_depth=knowledge_depth,
                        mapped_enum_type=mapped,
                    )
                )

        # Supply chain (directional, strict ticker bridge).
        supply_pair = find_directional_pair(sentence, mentions, SUPPLY_KEYWORDS)
        if supply_pair:
            src, tgt = supply_pair
            cands.append(
                relation_entry(
                    source=src,
                    target=tgt,
                    rel_type="SUPPLIES",
                    evidence=sentence,
                    confidence=0.88,
                    pattern_id="sent_supply_directional_pair",
                    observation_time=observation_time,
                    knowledge_depth=knowledge_depth,
                    mapped_enum_type="SUPPLIES",
                )
            )

        # Manufacturing (directional, strict ticker bridge).
        mfg_pair = find_directional_pair(sentence, mentions, MANUFACTURE_KEYWORDS)
        if mfg_pair:
            src, tgt = mfg_pair
            cands.append(
                relation_entry(
                    source=src,
                    target=tgt,
                    rel_type="MANUFACTURES",
                    evidence=sentence,
                    confidence=0.87,
                    pattern_id="sent_mfg_directional_pair",
                    observation_time=observation_time,
                    knowledge_depth=knowledge_depth,
                    mapped_enum_type="MANUFACTURES",
                )
            )

        # Uses technology (directional, strict ticker bridge).
        tech_pair = find_directional_pair(sentence, mentions, USE_TECH_KEYWORDS)
        if tech_pair:
            src, tgt = tech_pair
            cands.append(
                relation_entry(
                    source=src,
                    target=tgt,
                    rel_type="USES_TECHNOLOGY",
                    evidence=sentence,
                    confidence=0.86,
                    pattern_id="sent_use_tech_directional_pair",
                    observation_time=observation_time,
                    knowledge_depth=knowledge_depth,
                    mapped_enum_type="USES_TECHNOLOGY",
                )
            )

        if contains_any(sentence, COMPETE_KEYWORDS) and has_numeric_anchor(sentence):
            compete_pairs = find_keyword_pairs(sentence, mentions, COMPETE_KEYWORDS, max_pairs=2)
            for a, b in compete_pairs:
                cands.append(
                    relation_entry(
                        source=a,
                        target=b,
                        rel_type="COMPETES_WITH",
                        evidence=sentence,
                        confidence=0.84,
                        pattern_id="sent_compete_pair",
                        observation_time=observation_time,
                        knowledge_depth=knowledge_depth,
                        mapped_enum_type="COMPETES_WITH",
                    )
                )

    # Forecast metric from single-ticker sentence only with numeric anchor.
    if len(tickers) >= 1 and contains_any(sentence, FORECAST_VERBS) and has_financial_value(sentence):
        source = tickers[0]
        metric_target = None
        for concept, kws in METRIC_CONCEPTS.items():
            if contains_any(sentence, kws):
                metric_target = concept
                break
        if metric_target:
            cands.append(
                relation_entry(
                    source=source,
                    target=metric_target,
                    rel_type="FORECAST_METRIC",
                    evidence=sentence,
                    confidence=0.82,
                    pattern_id="sent_forecast_metric",
                    observation_time=observation_time,
                    knowledge_depth=knowledge_depth,
                    mapped_enum_type="FORECAST_METRIC",
                )
            )

    # Keep sentence-level target price only when explicit target-price value appears.
    if len(tickers) >= 1 and TARGET_PRICE_VALUE_RE.search(sentence):
        source = tickers[0]
        cands.append(
            relation_entry(
                source=source,
                target="METRIC_PRICE_TARGET",
                rel_type="FORECAST_METRIC",
                evidence=sentence,
                confidence=0.87,
                pattern_id="sent_target_price_value",
                observation_time=observation_time,
                knowledge_depth=knowledge_depth,
                mapped_enum_type="FORECAST_METRIC",
            )
        )

    return cands


def extract_table_rows(table_html: str) -> List[str]:
    rows = re.findall(r"<tr.*?>.*?</tr>", table_html or "", flags=re.IGNORECASE | re.DOTALL)
    out = []
    for row in rows:
        txt = strip_html(row)
        txt = re.sub(r"\s+", " ", txt).strip()
        if len(txt) >= 20:
            out.append(txt)
    return out


def generate_table_relation_candidates(
    content_items: List[Dict[str, Any]],
    ticker_universe: Set[str],
    observation_time: Optional[int],
    knowledge_depth: Optional[str],
) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for item in content_items:
        if not isinstance(item, dict) or item.get("type") != "table":
            continue

        table_caption = " ".join(item.get("table_caption", []) or [])
        table_rows = extract_table_rows(item.get("table_body", ""))

        for row in table_rows:
            if is_disclaimer_span(row):
                continue
            mentions = detect_mentions(row, ticker_universe)
            tickers = ordered_unique_tickers(mentions)
            if not tickers:
                continue

            has_money = bool(MONEY_RE.search(row))
            has_pct = bool(PERCENT_RE.search(row))

            # Rating rows: require explicit rating term + ticker + price/percentage anchor.
            if contains_any(row, RATING_WORDS + ["rating"]) and (has_money or has_pct):
                out.append(
                    relation_entry(
                        source=tickers[0],
                        target="RATING_SIGNAL",
                        rel_type="RATING_ACTION",
                        evidence=f"{table_caption} | {row}",
                        confidence=0.92,
                        pattern_id="table_rating_row",
                        observation_time=observation_time,
                        knowledge_depth=knowledge_depth,
                        mapped_enum_type="RATING_ACTION",
                    )
                )

            # Target price rows: require target keyword + numeric money value.
            if contains_any(row, TARGET_PRICE_WORDS) and has_money:
                out.append(
                    relation_entry(
                        source=tickers[0],
                        target="METRIC_PRICE_TARGET",
                        rel_type="FORECAST_METRIC",
                        evidence=f"{table_caption} | {row}",
                        confidence=0.93,
                        pattern_id="table_target_price_row",
                        observation_time=observation_time,
                        knowledge_depth=knowledge_depth,
                        mapped_enum_type="FORECAST_METRIC",
                    )
                )

            if len(tickers) >= 2 and contains_any(row, COMPARE_KEYWORDS) and has_numeric_anchor(row):
                out.append(
                    relation_entry(
                        source=tickers[0],
                        target=tickers[1],
                        rel_type="COST_BENEFIT",
                        evidence=f"{table_caption} | {row}",
                        confidence=0.9,
                        pattern_id="table_compare_row",
                        observation_time=observation_time,
                        knowledge_depth=knowledge_depth,
                        mapped_enum_type="COST_BENEFIT",
                    )
                )

    return out


def dedup_candidates(cands: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen = set()
    out = []
    for c in cands:
        key = (
            c.get("source_eid_candidate"),
            c.get("target_eid_candidate"),
            c.get("relation_type_candidate"),
            c.get("pattern_id"),
            c.get("evidence", "")[:120],
        )
        if key in seen:
            continue
        seen.add(key)
        out.append(c)
    return out


def build_ticker_universe(alias_map: Dict[str, str]) -> Set[str]:
    tickers = {v.upper() for v in alias_map.values() if v and len(str(v)) >= 3}
    return {t for t in tickers if re.fullmatch(r"[A-Z]{3,5}", t or "")}


def compute_md_content_hash_for_folder(folder: Path) -> Optional[str]:
    md_path = pick_first_file(folder, "*.md")
    if not md_path:
        return None
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_state(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def save_state(path: Path, state: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def folder_slug(folder: Path) -> str:
    base = re.sub(r"[^A-Za-z0-9._-]+", "_", folder.name).strip("_")
    suffix = hashlib.md5(str(folder).encode("utf-8")).hexdigest()[:8]
    return f"{base[:80]}__{suffix}" if base else suffix


def write_rule_shard(processed_root: Path, folder: Path, row: Dict[str, Any]) -> Path:
    shard_dir = processed_root / "shards" / folder_slug(folder)
    shard_dir.mkdir(parents=True, exist_ok=True)
    shard_path = shard_dir / "rule_candidates.json"
    shard_path.write_text(json.dumps(row, ensure_ascii=False, indent=2), encoding="utf-8")
    return shard_path


def build_rule_latest(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    best_by_hash: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        if r.get("status") != "ok":
            continue
        ch = str(r.get("content_hash", "")).strip()
        if not ch:
            continue
        existing = best_by_hash.get(ch)
        if not existing:
            best_by_hash[ch] = r
            continue
        # Prefer higher rule candidate count, then higher average confidence.
        rl_new = r.get("rule_layer", {}) or {}
        rl_old = existing.get("rule_layer", {}) or {}
        cnt_new = int(rl_new.get("candidate_count", 0) or 0)
        cnt_old = int(rl_old.get("candidate_count", 0) or 0)
        if cnt_new > cnt_old:
            best_by_hash[ch] = r
            continue
        if cnt_new == cnt_old:
            avg_new = 0.0
            c_new = rl_new.get("candidates", []) or []
            if c_new:
                avg_new = sum(float(x.get("confidence_rule", 0) or 0) for x in c_new) / len(c_new)
            avg_old = 0.0
            c_old = rl_old.get("candidates", []) or []
            if c_old:
                avg_old = sum(float(x.get("confidence_rule", 0) or 0) for x in c_old) / len(c_old)
            if avg_new > avg_old:
                best_by_hash[ch] = r
    out = list(best_by_hash.values())
    out.sort(key=lambda x: str(x.get("source_folder", "")))
    return out


def extract_rule_candidates_for_folder(
    folder: Path,
    matchers,
    ticker_universe: Set[str],
    max_candidates: int,
) -> Dict[str, Any]:
    base = extract_metadata_for_folder(folder, matchers)
    if base.get("status") != "ok":
        return base

    content_path = Path(base["source_files"]["content_list"])
    md_path = Path(base["source_files"]["md"])
    content_items = load_json(content_path)
    md_text = md_path.read_text(encoding="utf-8", errors="ignore")

    observation_time = base.get("observation_time")
    knowledge_depth = base.get("knowledge_depth")

    sentence_candidates: List[Dict[str, Any]] = []
    for sent in split_sentences(md_text[:80000]):
        mentions = detect_mentions(sent, ticker_universe)
        if not mentions:
            continue
        sentence_candidates.extend(
            generate_sentence_relation_candidates(
                sentence=sent,
                mentions=mentions,
                observation_time=observation_time,
                knowledge_depth=knowledge_depth,
            )
        )

    table_candidates = generate_table_relation_candidates(
        content_items=content_items if isinstance(content_items, list) else [],
        ticker_universe=ticker_universe,
        observation_time=observation_time,
        knowledge_depth=knowledge_depth,
    )

    strict_tickers = sorted({m.ticker for m in detect_mentions((base.get("title") or "") + "\n" + md_text[:20000], ticker_universe)})

    raw_cands = dedup_candidates(sentence_candidates + table_candidates)
    filtered_cands, guardrail_stats = apply_schema_guardrails(raw_cands, ticker_universe)
    all_cands = sorted(filtered_cands, key=lambda x: x.get("confidence_rule", 0), reverse=True)[:max_candidates]

    rel_type_counts: Dict[str, int] = {}
    mapped_counts: Dict[str, int] = {}
    for c in all_cands:
        rt = c.get("relation_type_candidate")
        rel_type_counts[rt] = rel_type_counts.get(rt, 0) + 1
        mt = c.get("mapped_enum_type")
        if mt:
            mapped_counts[mt] = mapped_counts.get(mt, 0) + 1

    base["rule_layer"] = {
        "schema_version": "rule_schema_regex_hp_v3",
        "precision_mode": "high",
        "strict_tickers": strict_tickers,
        "candidate_count": len(all_cands),
        "relation_type_counts": rel_type_counts,
        "mapped_enum_counts": mapped_counts,
        "schema_guardrails": {
            "node_types": [x.value for x in NodeType],
            "relation_types": [x.value for x in RelationType],
            "allowed_matrix": {
                f"{src.value}->{tgt.value}": sorted(x.value for x in rels)
                for (src, tgt), rels in ALLOWED_RELATION_MATRIX.items()
            },
            "relation_min_confidence": {
                k.value: v for k, v in RELATION_MIN_CONFIDENCE.items()
            },
            "validation_stats": guardrail_stats,
        },
        "candidates": all_cands,
    }
    return base


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Rule-layer metadata + candidate relation extraction.")
    p.add_argument("--folders", nargs="*", default=[], help="Explicit report folders.")
    p.add_argument("--from-file", type=str, default="", help="Path list file (one folder per line).")
    p.add_argument("--random-root", type=str, default="", help="Random sample root directory.")
    p.add_argument("--random-count", type=int, default=0, help="Random sample count.")
    p.add_argument("--seed", type=int, default=42, help="Random seed.")
    p.add_argument("--max-candidates", type=int, default=80, help="Max candidates per document.")
    p.add_argument("--output", type=str, required=True, help="Output JSON path.")
    p.add_argument(
        "--processed-root",
        type=str,
        default=str(Path(__file__).resolve().parents[3] / "documents" / "processed_metadata"),
        help="Root directory for sharded artifacts, latest views, manifests, and ingestion state.",
    )
    p.add_argument("--run-id", type=str, default="", help="Optional run identifier; default is timestamp.")
    p.add_argument("--force", action="store_true", help="Force re-extract even if content_hash is already in state.")
    p.add_argument(
        "--master-config",
        type=str,
        default=str(Path(__file__).resolve().parents[3] / "config" / "master_entities.json"),
        help="Path to master_entities.json",
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    run_id = args.run_id.strip() or datetime.now().strftime("%Y%m%d_%H%M%S")
    processed_root = Path(args.processed_root)
    state_path = processed_root / "ingestion_state.json"
    state = load_state(state_path)
    rule_state = state.get("rule_candidates", {}) if isinstance(state.get("rule_candidates"), dict) else {}

    folder_paths: List[Path] = [Path(x) for x in args.folders]
    if args.from_file:
        folder_paths.extend(load_folder_list(Path(args.from_file)))
    if args.random_root and args.random_count > 0:
        folder_paths.extend(pick_random_folders(Path(args.random_root), args.random_count, args.seed))

    # de-duplicate while preserving order
    seen = set()
    unique_folders: List[Path] = []
    for p in folder_paths:
        key = str(p.resolve()) if p.exists() else str(p)
        if key not in seen:
            seen.add(key)
            unique_folders.append(p)

    alias_map = load_master_ticker_aliases(Path(args.master_config))
    matchers = build_matchers(alias_map)
    ticker_universe = build_ticker_universe(alias_map)

    changed_hashes: List[str] = []
    reused_hashes: List[str] = []
    error_rows: List[Dict[str, Any]] = []
    rows = []
    for folder in unique_folders:
        quick_hash = compute_md_content_hash_for_folder(folder)
        if quick_hash and (not args.force):
            prev = rule_state.get(quick_hash)
            if isinstance(prev, dict):
                shard_path = Path(str(prev.get("shard_path", "")))
                if shard_path.exists():
                    try:
                        reused_row = json.loads(shard_path.read_text(encoding="utf-8"))
                        rows.append(reused_row)
                        reused_hashes.append(quick_hash)
                        continue
                    except Exception:
                        pass
        try:
            row = extract_rule_candidates_for_folder(folder, matchers, ticker_universe, args.max_candidates)
            rows.append(row)
            if row.get("status") == "ok":
                shard_path = write_rule_shard(processed_root, folder, row)
                ch = str(row.get("content_hash", "")).strip()
                if ch:
                    rule_state[ch] = {
                        "doc_id": row.get("doc_id"),
                        "source_folder": row.get("source_folder"),
                        "shard_path": str(shard_path),
                        "last_run_id": run_id,
                        "last_processed_at": datetime.now().isoformat(timespec="seconds"),
                        "version": "rule_layer_v3_sharded",
                    }
                    changed_hashes.append(ch)
        except Exception as e:
            err = {
                "source_folder": str(folder),
                "status": "error",
                "error": f"exception:{type(e).__name__}:{e}",
            }
            rows.append(err)
            error_rows.append(err)

    # Rebuild latest view from current rows + known shards.
    all_rows = []
    seen_hash = set()
    for r in rows:
        if r.get("status") != "ok":
            continue
        ch = str(r.get("content_hash", "")).strip()
        if ch:
            seen_hash.add(ch)
        all_rows.append(r)

    for ch, meta in rule_state.items():
        if ch in seen_hash:
            continue
        sp = Path(str(meta.get("shard_path", "")))
        if not sp.exists():
            continue
        try:
            all_rows.append(json.loads(sp.read_text(encoding="utf-8")))
        except Exception:
            continue

    latest_rows = build_rule_latest(all_rows)
    latest_path = processed_root / "rule_candidates_latest.json"
    latest_tmp = latest_path.with_suffix(".json.tmp")
    latest_path.parent.mkdir(parents=True, exist_ok=True)
    latest_tmp.write_text(json.dumps(latest_rows, ensure_ascii=False, indent=2), encoding="utf-8")
    latest_tmp.replace(latest_path)

    snapshots_dir = processed_root / "snapshots"
    snapshots_dir.mkdir(parents=True, exist_ok=True)
    snapshot_path = snapshots_dir / f"{run_id}_rule_candidates.json"
    snapshot_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    manifests_dir = processed_root / "manifests"
    manifests_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "run_id": run_id,
        "pipeline": "rule_candidates",
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "force": bool(args.force),
        "input_folders": [str(x) for x in unique_folders],
        "processed_count": len(rows),
        "ok_count": sum(1 for x in rows if x.get("status") == "ok"),
        "error_count": sum(1 for x in rows if x.get("status") != "ok"),
        "changed_hashes": sorted(set(changed_hashes)),
        "reused_hashes": sorted(set(reused_hashes)),
        "latest_path": str(latest_path),
        "snapshot_path": str(snapshot_path),
        "errors": error_rows,
    }
    manifest_path = manifests_dir / f"run_{run_id}_rule_candidates.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    latest_state = load_state(state_path)
    if not isinstance(latest_state, dict):
        latest_state = {}
    latest_state["rule_candidates"] = rule_state
    save_state(state_path, latest_state)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    ok_rows = [x for x in rows if x.get("status") == "ok"]
    total_candidates = sum(x.get("rule_layer", {}).get("candidate_count", 0) for x in ok_rows)
    avg_candidates = (total_candidates / len(ok_rows)) if ok_rows else 0.0
    print(f"Saved: {out_path}")
    print(f"Saved latest: {latest_path}")
    print(f"Saved manifest: {manifest_path}")
    print(f"Changed hashes: {len(set(changed_hashes))}, Reused hashes: {len(set(reused_hashes))}")
    print(
        f"Processed={len(rows)}, OK={len(ok_rows)}, Errors={len(rows)-len(ok_rows)}, "
        f"TotalCandidates={total_candidates}, AvgCandidates={avg_candidates:.1f}"
    )
    return 0 if len(rows) == len(ok_rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
