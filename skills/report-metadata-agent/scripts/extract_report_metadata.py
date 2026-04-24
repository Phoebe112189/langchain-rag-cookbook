#!/usr/bin/env python3
"""
Extract metadata from MinerU-converted research report folders.

Expected folder structure:
- *.md
- *+内容列表.json
- *+布局.json
- *_model.json
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import os
import random
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

try:
    from rag.utils.id_generator import canonicalize_source_path, generate_doc_id_v2
except Exception:
    canonicalize_source_path = None  # type: ignore
    generate_doc_id_v2 = None  # type: ignore

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    # Keep script runnable even if python-dotenv is not installed.
    pass

try:
    from logic_sentinel import apply_logic_sentinel
except Exception:
    apply_logic_sentinel = None  # type: ignore

try:
    from industry_primitives import annotate_fact_with_industry_context, load_primitive_registry, PrimitiveRegistry
except Exception:
    annotate_fact_with_industry_context = None  # type: ignore
    load_primitive_registry = None  # type: ignore
    PrimitiveRegistry = object  # type: ignore

try:
    from graph_context import build_graph_context_block, compute_graph_consistency, load_rule_candidates_for_doc
except Exception:
    build_graph_context_block = None  # type: ignore
    compute_graph_consistency = None  # type: ignore
    load_rule_candidates_for_doc = None  # type: ignore


MONTH_MAP = {
    "jan": 1,
    "january": 1,
    "feb": 2,
    "february": 2,
    "mar": 3,
    "march": 3,
    "apr": 4,
    "april": 4,
    "may": 5,
    "jun": 6,
    "june": 6,
    "jul": 7,
    "july": 7,
    "aug": 8,
    "august": 8,
    "sep": 9,
    "sept": 9,
    "september": 9,
    "oct": 10,
    "october": 10,
    "nov": 11,
    "november": 11,
    "dec": 12,
    "december": 12,
}

TZ_OFFSET_HOURS = {
    "UTC": 0,
    "GMT": 0,
    "ET": -5,
    "EST": -5,
    "EDT": -4,
    # CST is ambiguous: US Central (-6) vs China Standard (+8).
    # We resolve dynamically based on detected source region.
    # Default: do NOT include here; resolve in parse_date_tokens via source_region.
}

# ---------------------------------------------------------------------------
# P0: Source institution detection
# ---------------------------------------------------------------------------
# Canonical mapping: regex pattern -> (source_code, source_full_name, default_tz)
SOURCE_PATTERNS: List[Tuple[re.Pattern, str, str, str]] = [
    (re.compile(r"J\.?\s*P\.?\s*Morgan", re.IGNORECASE), "JPM", "J.P. Morgan", "ET"),
    (re.compile(r"JPMorgan", re.IGNORECASE), "JPM", "J.P. Morgan", "ET"),
    (re.compile(r"Goldman\s*Sachs", re.IGNORECASE), "GS", "Goldman Sachs", "ET"),
    (re.compile(r"BofA|Bank\s*of\s*America|Merrill\s*Lynch", re.IGNORECASE), "BOFA", "BofA Securities", "ET"),
    (re.compile(r"Morgan\s*Stanley", re.IGNORECASE), "MS", "Morgan Stanley", "ET"),
    (re.compile(r"Citi(?:group|bank)?(?:\s|')", re.IGNORECASE), "CITI", "Citi", "ET"),
    (re.compile(r"CITI'S\s+TAKE", re.IGNORECASE), "CITI", "Citi", "ET"),
    (re.compile(r"UBS(?:\s|$)", re.IGNORECASE), "UBS", "UBS", "UTC"),
    (re.compile(r"Barclays", re.IGNORECASE), "BARC", "Barclays", "GMT"),
    (re.compile(r"Deutsche\s*Bank", re.IGNORECASE), "DB", "Deutsche Bank", "UTC"),
    (re.compile(r"HSBC", re.IGNORECASE), "HSBC", "HSBC", "GMT"),
    (re.compile(r"Credit\s*Suisse", re.IGNORECASE), "CS", "Credit Suisse", "UTC"),
    (re.compile(r"Nomura|野村", re.IGNORECASE), "NOMURA", "Nomura", "UTC"),
    (re.compile(r"CLSA", re.IGNORECASE), "CLSA", "CLSA", "UTC"),
    (re.compile(r"Bernstein", re.IGNORECASE), "BERNSTEIN", "Bernstein", "ET"),
    (re.compile(r"Jefferies", re.IGNORECASE), "JEFF", "Jefferies", "ET"),
    (re.compile(r"Macquarie", re.IGNORECASE), "MQG", "Macquarie", "UTC"),
    (re.compile(r"Raymond\s*James", re.IGNORECASE), "RJF", "Raymond James", "ET"),
    (re.compile(r"Evercore", re.IGNORECASE), "EVR", "Evercore ISI", "ET"),
    (re.compile(r"ZeroHedge", re.IGNORECASE), "ZEROHEDGE", "ZeroHedge", "ET"),
]

# Region keywords in layout headers to help resolve CST ambiguity
ASIA_REGION_KEYWORDS = [
    "asia", "china", "greater china", "hong kong", "japan", "korea", "taiwan",
    "亚洲", "中国", "大中华", "香港", "日本", "韩国", "台湾",
]
US_REGION_KEYWORDS = [
    "north america", "united states", "americas", "us ",
    "北美", "美国", "美洲",
]

# ---------------------------------------------------------------------------
# P0: Ambiguous ticker filter (shared between metadata + rule layer)
# ---------------------------------------------------------------------------
AMBIGUOUS_TICKERS: Set[str] = {
    # Common English words that collide with US tickers
    "ALL",   # Allstate — but "all" is extremely common
    "ARE",   # Alexandria Real Estate
    "ARM",   # Arm Holdings — but "arm" is common in tech context
    "CAN",   # Canaan — but "can" is common
    "COST",  # Costco — but "cost" is a financial keyword
    "DAY",   # Dayforce
    "FAST",  # Fastenal
    "GEN",   # Gen Digital
    "HAS",   # Hasbro
    "HON",   # Honeywell — but "Hon Hai" is extremely common in Asia tech
    "IT",    # Gartner
    "KEY",   # KeyCorp
    "LOW",   # Lowe's
    "MET",   # MetLife — but "met" is common past tense
    "NOW",   # ServiceNow — but "now" is common
    "ON",    # ON Semiconductor — but "on" is a preposition
    "PEAK",  # Healthpeak
    "TEAM",  # Atlassian
    "TECH",  # Bio-Techne
    "TGT",   # Target — but often appears in "target price" context
    "WELL",  # WELL Health — but "well" is common
}

CAUSAL_KEYWORDS = [
    "cost",
    "benefit",
    "roi",
    "tco",
    "yield",
    "capacity",
    "shortage",
    "performance",
    "latency",
    "better",
    "worse",
    "vs",
    "成本",
    "效益",
    "良率",
    "产能",
    "短缺",
    "性能",
    "延迟",
    "优于",
    "劣于",
]

DYNAMIC_KEYWORDS = [
    "forecast",
    "guidance",
    "target price",
    "price target",
    "expect",
    "estimate",
    "consensus",
    "qoq",
    "yoy",
    "preview",
    "预计",
    "预期",
    "目标价",
    "上调",
    "下调",
    "一致预期",
    "环比",
    "同比",
]

STATIC_KEYWORDS = [
    "architecture",
    "methodology",
    "definition",
    "roadmap",
    "framework",
    "overview",
    "tutorial",
    "架构",
    "原理",
    "路线图",
    "定义",
    "框架",
    "概述",
]

# ---------------------------------------------------------------------------
# P2: Expanded doc_type taxonomy with keyword scoring
# ---------------------------------------------------------------------------
DOC_TYPE_RULES: List[Tuple[str, List[str], float]] = [
    # (doc_type, keywords, weight_per_hit)
    ("Earnings Preview", ["earnings preview", "财报前瞻", "earnings report", "quarterly preview", "earnings season", "semi preview", "preview:"], 3.0),
    ("Market Data", ["market share", "市场份额", "650 group", "idc data", "gartner data", "market size", "市场规模", "market share & outlook"], 3.5),
    ("Macro Research", ["macro", "宏观", "gdp", "inflation", "monetary policy", "fiscal", "央行", "货币政策"], 2.5),
    ("Conference Notes", ["conference", "会议", "summit", "forum", "峰会", "纪要", "roundtable"], 2.0),
    ("Strategy Outlook", ["outlook", "展望", "strategy", "策略", "年度展望", "investment strategy"], 2.0),
    ("Weekly Report", ["weekly", "周报", "week in review", "weekly tech talk", "weekly update"], 2.5),
    ("Industry Overview", ["industry overview", "行业概览", "sector overview", "industry primer", "行业入门"], 2.0),
    ("Rating Change", ["rating change", "upgrade to", "downgrade to", "上调评级", "下调评级", "initiating coverage", "首次覆盖"], 3.0),
    ("Equity Research", [], 0.0),  # default fallback
]

# ---------------------------------------------------------------------------
# Fact layer v2 taxonomy + confidence
# ---------------------------------------------------------------------------
FACT_LAYER_VERSION = "fact_layer_v2"
FACT_CANONICAL_TYPES: Set[str] = {
    "FORECAST_FACT",
    "OBSERVED_METRIC_FACT",
    "RATING_RECOMMENDATION_FACT",
    "VALUATION_FACT",
    "EVENT_CATALYST_FACT",
    "CAUSAL_CLAIM_FACT",
    "COMPARATIVE_FACT",
    "SUPPLY_CHAIN_FACT",
    "MACRO_POLICY_FACT",
    "RISK_SCENARIO_FACT",
    "POSITIONING_FLOW_FACT",
    "EVIDENCE_ONLY_FACT",
}

FACT_TYPE_KEYWORDS: Dict[str, List[str]] = {
    "RATING_RECOMMENDATION_FACT": [
        "buy", "sell", "neutral", "outperform", "underperform", "overweight", "hold",
        "评级", "上调评级", "下调评级", "增持", "减持", "买入", "卖出",
    ],
    "VALUATION_FACT": [
        "target price", "price target", "p/e", "pe", "ev/ebitda", "sotp", "valuation",
        "目标价", "估值", "倍数", "市盈率", "自由现金流折现",
    ],
    "FORECAST_FACT": [
        "forecast", "guidance", "expect", "estimate", "预计", "预期", "预测", "展望",
        "指引", "qoq", "yoy", "同比", "环比",
    ],
    "SUPPLY_CHAIN_FACT": [
        "supply", "supplier", "capacity", "shortage", "制造", "供应", "产能", "缺货",
        "bottleneck", "交付",
    ],
    "MACRO_POLICY_FACT": [
        "fed", "fomc", "cpi", "inflation", "policy", "rate cut", "rate hike",
        "美联储", "通胀", "政策", "降息", "加息", "财政",
    ],
    "POSITIONING_FLOW_FACT": [
        "positioning", "flow", "allocation", "fund flow", "仓位", "资金流", "配置",
    ],
    "RISK_SCENARIO_FACT": [
        "risk", "downside", "upside", "scenario", "uncertainty", "风险", "下行", "上行",
        "情景", "不确定性",
    ],
    "EVENT_CATALYST_FACT": [
        "launch", "release", "conference", "catalyst", "approval", "发布", "上市",
        "会议", "催化", "获批", "路演",
    ],
    "CAUSAL_CLAIM_FACT": [
        "because", "driven by", "lead to", "therefore", "due to", "导致", "驱动",
        "受益于", "因为", "因此",
    ],
    "COMPARATIVE_FACT": [
        "vs", "versus", "better than", "worse than", "优于", "劣于", "高于", "低于",
        "替代", "比较",
    ],
    "OBSERVED_METRIC_FACT": [
        "reported", "was", "reached", "actual", "achieved", "录得", "达到", "实现", "实际",
    ],
}

FACT_OBJECT_HINTS: Dict[str, List[str]] = {
    "RATING_RECOMMENDATION_FACT": ["rating", "recommendation", "评级", "建议"],
    "VALUATION_FACT": ["target price", "valuation", "pe", "目标价", "估值", "市盈率"],
    "FORECAST_FACT": ["forecast", "guidance", "预期", "预测", "指引"],
    "SUPPLY_CHAIN_FACT": ["supply", "capacity", "供应", "产能"],
    "MACRO_POLICY_FACT": ["inflation", "rate", "policy", "通胀", "利率", "政策"],
    "POSITIONING_FLOW_FACT": ["positioning", "flow", "仓位", "资金流"],
    "RISK_SCENARIO_FACT": ["risk", "scenario", "风险", "情景"],
    "EVENT_CATALYST_FACT": ["event", "catalyst", "事件", "催化"],
    "CAUSAL_CLAIM_FACT": ["driver", "logic", "驱动", "逻辑"],
    "COMPARATIVE_FACT": ["comparison", "relative", "对比", "比较"],
    "OBSERVED_METRIC_FACT": ["metric", "actual", "指标", "实际"],
}

PERIOD_REGEXES = [
    re.compile(r"\b(20\d{2}\s*Q[1-4]|Q[1-4]\s*20\d{2}|20\d{2})\b", re.IGNORECASE),
    re.compile(r"(20\d{2}年(?:[Qq][1-4]|[一二三四]季度)?)"),
]
VALUE_REGEX = re.compile(
    r"(?P<currency>[$€¥￥])?\s*(?P<num>-?\d{1,3}(?:,\d{3})*(?:\.\d+)?|-?\d+(?:\.\d+)?)\s*(?P<unit>%|bp|bps|x|倍|USD|EUR|CNY|RMB|元|亿美元|百万美元|万|亿|M|B|bn|mn)?",
    re.IGNORECASE,
)
NUMBER_REQUIRED_TYPES = {
    "FORECAST_FACT",
    "OBSERVED_METRIC_FACT",
    "VALUATION_FACT",
    "MACRO_POLICY_FACT",
    "POSITIONING_FLOW_FACT",
}

COMPARISON_MARKERS = [
    "vs", "versus", "better than", "worse than", "higher than", "lower than",
    "优于", "劣于", "高于", "低于", "相比", "对比", "替代",
]

METADATA_NOISE_PATTERNS = [
    re.compile(r"^\s*\d{1,2}\s+[A-Za-z]{3,9}\s+20\d{2}", re.IGNORECASE),  # 20 Jan 2026
    re.compile(r"\b\d{1,4}\s+pages?\b", re.IGNORECASE),
    re.compile(r"^(source|analyst|published|report)\b", re.IGNORECASE),
]

HOOK_NOISE_REGEX = {
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "ric_code": re.compile(r"\((?:RIC|BB):[^)]+\)", re.IGNORECASE),
    "disclaimer": re.compile(
        r"(important disclosures?|analyst certification|investment ratings|"
        r"for important disclosures|免责声明|风险提示|评级说明)",
        re.IGNORECASE,
    ),
}

MACRO_SUBJECT_REGEX: List[Tuple[re.Pattern, str]] = [
    (re.compile(r"\b(fed|fomc|federal reserve)\b", re.IGNORECASE), "Federal Reserve"),
    (re.compile(r"\b(ecb|european central bank)\b", re.IGNORECASE), "European Central Bank"),
    (re.compile(r"\b(pboc|people'?s bank of china)\b", re.IGNORECASE), "PBOC"),
    (re.compile(r"\b(boj|bank of japan)\b", re.IGNORECASE), "Bank of Japan"),
    (re.compile(r"\b(china|cn)\s+(macro|economy|growth|policy)\b", re.IGNORECASE), "China Macro"),
    (re.compile(r"\b(us|u\\.s\\.)\s+(macro|economy|growth|policy)\b", re.IGNORECASE), "US Macro"),
    (re.compile(r"\b(inflation|cpi|ppi|liquidity|rate cut|rate hike)\b", re.IGNORECASE), "Global Macro"),
]

HIGH_VALUE_OBS_MARKERS = [
    "pivot", "upside risk", "downside risk", "repricing", "soft landing", "hard landing",
    "policy easing", "policy tightening", "liquidity", "inflation expectation", "overweight", "underweight",
    "拐点", "上行风险", "下行风险", "再定价", "软着陆", "硬着陆", "流动性", "通胀预期", "超配", "低配",
]

SEMANTIC_SHADOW_STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "over", "under", "while",
    "is", "are", "was", "were", "will", "would", "could", "should", "to", "of", "in", "on",
    "a", "an", "as", "by", "or", "at", "it", "its", "we", "our", "their",
}

SLOT_KEYWORD_HINTS: Dict[str, List[str]] = {
    "CAPEX_ALLOCATION": ["capex", "资本开支", "投入", "开支"],
    "AI_ROI": ["ai", "roi", "回报", "变现", "算力"],
    "REGULATORY": ["监管", "反垄断", "政策约束", "compliance", "regulation"],
    "SUPPLY_CHAIN_CONSTRAINT": ["供应链", "短缺", "约束", "交付延迟", "hbm", "cowos"],
    "CAPACITY_BOTTLENECK": ["产能", "瓶颈", "满载", "allocation"],
    "NODE_TRANSITION": ["制程", "节点", "nm", "transition"],
    "EQUIPMENT_ORDER": ["设备订单", "交付", "订单", "equipment"],
    "HBM_ROADMAP": ["hbm", "量产", "路线图", "roadmap"],
    "RATE_PATH": ["降息", "加息", "利率路径", "fed", "fomc", "rate"],
    "INFLATION_EXPECTATION": ["通胀", "cpi", "ppi", "inflation"],
    "EXPECTATION_GAP": ["预期差", "一致预期", "expectation gap", "surprise"],
}

ANALYST_LINE_PATTERNS = [
    re.compile(r"^\s*(?:analyst|analysts|分析师|作者|author|authors)\s*[:：]\s*(.+)$", re.IGNORECASE),
    re.compile(r"^\s*(.+?)\s*(?:analyst|分析师)\b", re.IGNORECASE),
]

REPORT_ID_PATTERNS = [
    re.compile(r"\b(?:report\s*(?:id|no\.?|number)|note\s*id)\s*[:：#]?\s*([A-Za-z0-9._/-]{4,48})\b", re.IGNORECASE),
    re.compile(r"(?:报告(?:编号|号)|研报编号)\s*[:：#]?\s*([A-Za-z0-9._/-]{4,48})"),
]

DOC_TYPE_CONF_PROFILE = {
    "macro research": {"bias": -4.65, "numeric_weight": 0.55, "descriptive_bonus": 0.10, "schema_weight": 1.1},
    "strategy outlook": {"bias": -4.75, "numeric_weight": 0.65, "descriptive_bonus": 0.08, "schema_weight": 1.15},
    "conference notes": {"bias": -4.75, "numeric_weight": 0.65, "descriptive_bonus": 0.08, "schema_weight": 1.1},
    "equity research": {"bias": -5.10, "numeric_weight": 1.00, "descriptive_bonus": 0.03, "schema_weight": 1.2},
    "earnings preview": {"bias": -5.20, "numeric_weight": 1.10, "descriptive_bonus": 0.02, "schema_weight": 1.22},
    "rating change": {"bias": -5.05, "numeric_weight": 0.95, "descriptive_bonus": 0.04, "schema_weight": 1.2},
}


def strip_html(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def pick_first_file(folder: Path, pattern: str) -> Optional[Path]:
    matches = sorted(folder.glob(pattern))
    return matches[0] if matches else None


# ---------------------------------------------------------------------------
# P0: Source extraction from layout JSON page-0 headers
# ---------------------------------------------------------------------------
def extract_layout_page0_headers(layout_obj: Any) -> List[str]:
    """Extract text from page-0 header/title blocks of the layout JSON (布局.json).

    The layout JSON has structure: list-of-pages, each page is list-of-blocks.
    Each block has {type, bbox, content, ...}.
    We look at page 0 for type in ("header", "title") to find institution names and dates.
    """
    headers: List[str] = []
    pages = layout_obj
    if isinstance(layout_obj, dict):
        pages = layout_obj.get("pdf_info", [])

    if not pages or not isinstance(pages, list):
        return headers

    page0 = pages[0] if pages else []
    # layout.json may be list-of-pages (each page = list of blocks)
    # or model.json style: dict with pdf_info -> list of page dicts with para_blocks
    blocks: List[Any] = []
    if isinstance(page0, list):
        blocks = page0
    elif isinstance(page0, dict):
        blocks = page0.get("para_blocks", [])

    for block in blocks[:60]:
        if not isinstance(block, dict):
            continue
        btype = str(block.get("type", "")).lower()
        if btype in ("header", "title"):
            content = block.get("content")
            if isinstance(content, str) and content.strip():
                headers.append(content.strip())
            # Also check nested lines/spans (model.json style)
            for line in block.get("lines", []):
                for span in line.get("spans", []):
                    sc = span.get("content")
                    if isinstance(sc, str) and sc.strip():
                        headers.append(sc.strip())
    return headers


def detect_source(header_texts: List[str], folder_name: str) -> Tuple[Optional[str], Optional[str], Optional[str]]:
    """Detect source institution from layout headers + folder name.

    Returns (source_code, source_full_name, default_tz).
    """
    combined = " ".join(header_texts) + " " + folder_name
    for pat, code, full_name, tz in SOURCE_PATTERNS:
        if pat.search(combined):
            return code, full_name, tz
    return None, None, None


def detect_source_region(header_texts: List[str]) -> Optional[str]:
    """Detect whether the report covers Asia or US/Americas from header text."""
    combined = " ".join(header_texts).lower()
    asia_hits = sum(1 for kw in ASIA_REGION_KEYWORDS if kw in combined)
    us_hits = sum(1 for kw in US_REGION_KEYWORDS if kw in combined)
    if asia_hits > us_hits:
        return "ASIA"
    if us_hits > asia_hits:
        return "US"
    return None


# ---------------------------------------------------------------------------
# P0: Language detection
# ---------------------------------------------------------------------------
def detect_language(text: str) -> str:
    """Detect document language based on Chinese character ratio in first 500 chars."""
    sample = text[:500]
    if not sample:
        return "unknown"
    zh_chars = len(re.findall(r'[\u4e00-\u9fff]', sample))
    ratio = zh_chars / max(len(sample), 1)
    if ratio > 0.3:
        return "zh"
    return "en"


# ---------------------------------------------------------------------------
# Date parsing
# ---------------------------------------------------------------------------
def resolve_cst_offset(source_region: Optional[str]) -> int:
    """Resolve CST ambiguity: China Standard Time (+8) vs US Central (-6)."""
    if source_region == "ASIA":
        return 8
    # Default to US Central for this corpus (most reports are US investment banks)
    return -6


def parse_date_tokens(
    year: int,
    month: int,
    day: int,
    hour: int = 0,
    minute: int = 0,
    second: int = 0,
    ampm: Optional[str] = None,
    tz_name: Optional[str] = None,
    source_region: Optional[str] = None,
) -> Tuple[str, int, Optional[str]]:
    if ampm:
        ap = ampm.upper()
        if ap == "PM" and hour < 12:
            hour += 12
        if ap == "AM" and hour == 12:
            hour = 0

    dt = datetime(year, month, day, hour, minute, second)
    tz_clean = tz_name.upper() if tz_name else None

    # Build effective TZ offset map
    tz_map = dict(TZ_OFFSET_HOURS)
    if tz_clean == "CST":
        tz_map["CST"] = resolve_cst_offset(source_region)

    if tz_clean and tz_clean in tz_map:
        offset = tz_map[tz_clean]
        aware = dt.replace(tzinfo=timezone(timedelta(hours=offset)))
    else:
        aware = dt.replace(tzinfo=timezone.utc)
        tz_clean = "UTC" if not tz_clean else tz_clean

    obs = int(aware.timestamp())
    return aware.isoformat(), obs, tz_clean


def parse_datetime_from_text(
    text: str,
    source_region: Optional[str] = None,
) -> Tuple[Optional[str], Optional[int], Optional[str], Optional[str]]:
    def is_likely_non_publish_context(start: int, end: int) -> bool:
        # Skip dates embedded in policy windows/deadlines, e.g.
        # "available through September 30, 2029" or "responses due Nov 21, 2025".
        left = text[max(0, start - 64):start].lower()
        right = text[end:min(len(text), end + 40)].lower()
        left_hit = re.search(
            r"(available\s+through|through|until|due|expires?|expiry|expiration|fiscal\s+year|valid\s+through)",
            left,
        )
        right_hit = re.search(
            r"(for\s+investments|responses?\s+are\s+due|deadline|maturity|expiration|expires?)",
            right,
        )
        return bool(left_hit or right_hit)

    def is_reasonable_publish_date(year: int, month: int, day: int) -> bool:
        try:
            d = datetime(year, month, day).date()
        except ValueError:
            return False
        today = datetime.now(timezone.utc).date()
        # Publish dates should not be far in the future.
        if d > (today + timedelta(days=45)):
            return False
        if d.year < 2020:
            return False
        return True

    # Pattern 1: 20 Jan 2026 05:00:00 ET
    p1_iter = re.finditer(
        r"\b(\d{1,2})\s+([A-Za-z]{3,9})\s+(\d{4})"
        r"(?:\s+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(AM|PM)?)?"
        r"(?:\s*(UTC|GMT|ET|EST|EDT|CST))?\b",
        text,
        flags=re.IGNORECASE,
    )
    for p1 in p1_iter:
        day = int(p1.group(1))
        month_name = p1.group(2).lower()
        month = MONTH_MAP.get(month_name)
        year = int(p1.group(3))
        if month:
            if is_likely_non_publish_context(p1.start(), p1.end()):
                continue
            if not is_reasonable_publish_date(year, month, day):
                continue
            hour = int(p1.group(4) or 0)
            minute = int(p1.group(5) or 0)
            second = int(p1.group(6) or 0)
            iso, obs, tz_out = parse_date_tokens(
                year=year,
                month=month,
                day=day,
                hour=hour,
                minute=minute,
                second=second,
                ampm=p1.group(7),
                tz_name=p1.group(8),
                source_region=source_region,
            )
            return iso, obs, tz_out, p1.group(0)

    # Pattern 2: September 24, 2025 01:23 AM GMT
    p2_iter = re.finditer(
        r"\b([A-Za-z]{3,9})\s+(\d{1,2}),\s*(\d{4})"
        r"(?:\s+(\d{1,2}):(\d{2})(?::(\d{2}))?\s*(AM|PM)?)?"
        r"(?:\s*(UTC|GMT|ET|EST|EDT|CST))?\b",
        text,
        flags=re.IGNORECASE,
    )
    for p2 in p2_iter:
        month = MONTH_MAP.get(p2.group(1).lower())
        if month:
            day = int(p2.group(2))
            year = int(p2.group(3))
            if is_likely_non_publish_context(p2.start(), p2.end()):
                continue
            if not is_reasonable_publish_date(year, month, day):
                continue
            hour = int(p2.group(4) or 0)
            minute = int(p2.group(5) or 0)
            second = int(p2.group(6) or 0)
            iso, obs, tz_out = parse_date_tokens(
                year=year,
                month=month,
                day=day,
                hour=hour,
                minute=minute,
                second=second,
                ampm=p2.group(7),
                tz_name=p2.group(8),
                source_region=source_region,
            )
            return iso, obs, tz_out, p2.group(0)

    # Pattern 3: YYYY-MM-DD or YYYY/MM/DD
    p3_iter = re.finditer(r"\b(\d{4})[/-](\d{1,2})[/-](\d{1,2})\b", text)
    for p3 in p3_iter:
        year = int(p3.group(1))
        month = int(p3.group(2))
        day = int(p3.group(3))
        if is_likely_non_publish_context(p3.start(), p3.end()):
            continue
        if not is_reasonable_publish_date(year, month, day):
            continue
        iso, obs, tz_out = parse_date_tokens(
            year=year,
            month=month,
            day=day,
            source_region=source_region,
        )
        return iso, obs, tz_out, p3.group(0)

    # Pattern 4: Chinese date: 2025年9月24日
    p4_iter = re.finditer(r"(\d{4})年(\d{1,2})月(\d{1,2})[日号]?", text)
    for p4 in p4_iter:
        year = int(p4.group(1))
        month = int(p4.group(2))
        day = int(p4.group(3))
        if is_likely_non_publish_context(p4.start(), p4.end()):
            continue
        if not is_reasonable_publish_date(year, month, day):
            continue
        iso, obs, tz_out = parse_date_tokens(
            year=year,
            month=month,
            day=day,
            tz_name="CST",
            source_region="ASIA",  # Chinese date → always Asia
        )
        return iso, obs, tz_out, p4.group(0)

    return None, None, None, None


def extract_pages_from_text(text: str) -> Optional[int]:
    m = re.search(r"\|\s*(\d{1,4})\s+pages\b", text, flags=re.IGNORECASE)
    if m:
        return int(m.group(1))
    return None


# ---------------------------------------------------------------------------
# P2: Enhanced knowledge_depth with table + financial signals
# ---------------------------------------------------------------------------
def choose_knowledge_depth(text: str, table_count: int = 0, has_financial_table: bool = False) -> str:
    low = text.lower()
    dynamic_score = sum(1 for k in DYNAMIC_KEYWORDS if k.lower() in low)
    static_score = sum(1 for k in STATIC_KEYWORDS if k.lower() in low)

    # Strong signals from structural features
    if has_financial_table:
        dynamic_score += 5
    if table_count >= 3:
        dynamic_score += 2
    elif table_count >= 1:
        dynamic_score += 1

    return "DYNAMIC" if dynamic_score >= static_score else "STATIC"


def has_financial_table_content(content_items: List[Dict[str, Any]]) -> bool:
    """Check if any table contains financial data (revenue, EPS, margins, etc.)."""
    financial_keywords = [
        "revenue", "sales", "eps", "margin", "ebitda", "capex", "fcf",
        "operating income", "net income", "gross profit", "p/e", "pe ",
        "营收", "收入", "利润", "毛利", "每股收益",
    ]
    for item in content_items:
        if not isinstance(item, dict) or item.get("type") != "table":
            continue
        body = strip_html(item.get("table_body", "")).lower()
        captions = " ".join(item.get("table_caption", []) or []).lower()
        combined = body + " " + captions
        if any(kw in combined for kw in financial_keywords):
            return True
    return False


# ---------------------------------------------------------------------------
# Ticker matching
# ---------------------------------------------------------------------------
@dataclass
class TickerMatcher:
    ticker: str
    pattern: re.Pattern


@dataclass
class AliasCandidateMatcher:
    alias: str
    tickers: Set[str]
    pattern: re.Pattern


def load_master_ticker_aliases(config_path: Path) -> Dict[str, str]:
    if not config_path.exists():
        return {}

    data = load_json(config_path)
    alias_to_ticker: Dict[str, str] = {}

    tickers_obj = data.get("tickers", {})
    if isinstance(tickers_obj, dict):
        for ticker, aliases in tickers_obj.items():
            for alias in aliases or []:
                key = str(alias).strip().lower()
                if key:
                    alias_to_ticker[key] = str(ticker).upper()

    for comp in data.get("companies", []):
        ticker = str(comp.get("ticker", "")).upper()
        if not ticker:
            continue
        alias_to_ticker[ticker.lower()] = ticker
        for alias in comp.get("aliases", []):
            key = str(alias).strip().lower()
            if key:
                alias_to_ticker[key] = ticker

    return alias_to_ticker


def load_master_alias_candidates(config_path: Path) -> Dict[str, Set[str]]:
    if not config_path.exists():
        return {}
    data = load_json(config_path)
    alias_to_tickers: Dict[str, Set[str]] = {}

    def _add(alias: str, ticker: str) -> None:
        a = str(alias or "").strip().lower()
        t = str(ticker or "").strip().upper()
        if not a or not t:
            return
        alias_to_tickers.setdefault(a, set()).add(t)

    tickers_obj = data.get("tickers", {})
    if isinstance(tickers_obj, dict):
        for ticker, aliases in tickers_obj.items():
            _add(str(ticker), str(ticker))
            for alias in aliases or []:
                _add(str(alias), str(ticker))

    for comp in data.get("companies", []):
        ticker = str(comp.get("ticker", "")).upper()
        if not ticker:
            continue
        _add(ticker, ticker)
        for alias in comp.get("aliases", []):
            _add(str(alias), ticker)
        full_name = str(comp.get("name", "")).strip()
        if full_name:
            _add(full_name, ticker)
    return alias_to_tickers


def build_alias_candidate_matchers(alias_to_tickers: Dict[str, Set[str]]) -> List[AliasCandidateMatcher]:
    out: List[AliasCandidateMatcher] = []
    for alias, tickers in alias_to_tickers.items():
        raw = alias.strip()
        if not raw or len(raw) <= 1:
            continue
        if len(raw) <= 2 and raw.isalpha():
            continue
        pat = re.compile(rf"(?<![A-Za-z0-9]){re.escape(raw)}(?![A-Za-z0-9])", re.IGNORECASE)
        out.append(AliasCandidateMatcher(alias=raw, tickers=set(tickers), pattern=pat))
    return out


def build_matchers(alias_to_ticker: Dict[str, str]) -> List[TickerMatcher]:
    seen = set()
    out: List[TickerMatcher] = []
    for alias, ticker in alias_to_ticker.items():
        raw = alias.strip()
        if not raw:
            continue
        if len(raw) <= 1:
            continue
        key = (ticker, raw)
        if key in seen:
            continue
        seen.add(key)

        # Avoid over-matching one-letter tickers and bare punctuation-heavy aliases.
        if len(raw) <= 2 and raw.isalpha():
            continue

        pat = re.compile(rf"(?<![A-Za-z0-9]){re.escape(raw)}(?![A-Za-z0-9])", re.IGNORECASE)
        out.append(TickerMatcher(ticker=ticker, pattern=pat))
    return out


def detect_tickers(text: str, matchers: List[TickerMatcher]) -> List[str]:
    """Detect tickers in text, filtering out ambiguous common-word tickers."""
    found = set()
    for m in matchers:
        if m.pattern.search(text):
            found.add(m.ticker)
    # P0: Filter ambiguous tickers
    found -= AMBIGUOUS_TICKERS
    return sorted(found)


def rank_primary_ticker(
    tickers: List[str],
    title: Optional[str],
    subtitle: Optional[str],
    md_text: str,
) -> Optional[str]:
    """Determine primary ticker by: (1) appears in title, (2) highest frequency in text."""
    if not tickers:
        return None

    title_text = ((title or "") + " " + (subtitle or "")).upper()
    # Tickers that appear in the title get highest priority
    title_tickers = [t for t in tickers if t in title_text]
    if title_tickers:
        return title_tickers[0]

    # Otherwise rank by frequency in first 15k chars
    sample = md_text[:15000].upper()
    freq = {}
    for t in tickers:
        freq[t] = len(re.findall(rf"(?<![A-Za-z]){re.escape(t)}(?![A-Za-z])", sample))
    if freq:
        return max(freq, key=lambda x: freq[x])
    return tickers[0]


def is_likely_person_name(s: str) -> bool:
    raw = str(s or "").strip(" ,;|/\t")
    if not raw:
        return False
    if re.fullmatch(r"[\u4e00-\u9fff]{2,5}", raw):
        return True
    if re.fullmatch(r"[A-Z][A-Za-z'`.-]+(?:\s+[A-Z][A-Za-z'`.-]+){1,3}", raw):
        return True
    if re.fullmatch(r"[A-Z][A-Za-z'`.-]+,\s*[A-Z][A-Za-z'`.-]+", raw):
        return True
    return False


def extract_analyst_fields(md_text: str, candidate_text: str) -> Dict[str, Any]:
    blob = (md_text[:12000] + "\n" + candidate_text[:12000]).replace("\r", "\n")
    header_blob = (md_text[:5000] + "\n" + candidate_text[:3000]).replace("\r", "\n")
    lines = [ln.strip() for ln in blob.splitlines() if ln.strip()]
    email_re = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    keyword_emails: List[str] = []
    for ln in header_blob.splitlines():
        low = ln.lower()
        if any(k in low for k in ["analyst", "analysis by", "author", "分析师", "作者"]):
            keyword_emails.extend(re.findall(email_re, ln))
    emails = dedupe_keep_order(keyword_emails, limit=12)
    if not emails:
        # Fallback to header section only; avoid disclaimer emails in footer blocks.
        emails = dedupe_keep_order(re.findall(email_re, header_blob), limit=12)

    names: List[str] = []
    for ln in lines[:600]:
        line = re.sub(r"\s+", " ", ln).strip()
        for rx in ANALYST_LINE_PATTERNS:
            m = rx.search(line)
            if not m:
                continue
            tail = (m.group(1) or "").strip()
            tail = re.sub(r"\b(?:CFA|PhD|博士|硕士|FRM)\b", " ", tail, flags=re.IGNORECASE)
            tail = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", " ", tail)
            parts = re.split(r"[|,;/，、&]+|\band\b", tail, flags=re.IGNORECASE)
            for p in parts:
                candidate = re.sub(r"\s+", " ", p).strip(" -:\t")
                if is_likely_person_name(candidate):
                    names.append(candidate)
            break

    report_id = None
    for rx in REPORT_ID_PATTERNS:
        m = rx.search(blob)
        if m:
            rid = str(m.group(1) or "").strip()
            if rid:
                report_id = rid[:64]
                break

    return {
        "analyst_names": dedupe_keep_order(names, limit=8),
        "analyst_emails": emails,
        "report_id": report_id,
    }


def build_metadata_layer(
    *,
    title: Optional[str],
    subtitle: Optional[str],
    source_code: Optional[str],
    source_full: Optional[str],
    publish_date_iso: Optional[str],
    publish_timezone: Optional[str],
    observation_time: Optional[int],
    analyst_names: List[str],
    analyst_emails: List[str],
    report_id: Optional[str],
) -> Dict[str, Any]:
    return {
        "title": title,
        "subtitle": subtitle,
        "source": source_code,
        "source_full_name": source_full,
        "publish_date_iso": publish_date_iso,
        "publish_timezone": publish_timezone,
        "observation_time": observation_time,
        "analyst_names": analyst_names,
        "analyst_emails": analyst_emails,
        "report_id": report_id,
    }


def validate_metadata_layer(metadata_layer: Dict[str, Any]) -> Dict[str, Any]:
    checks = {
        "title": bool(str(metadata_layer.get("title") or "").strip()),
        "source": bool(str(metadata_layer.get("source") or "").strip()),
        "publish_time": bool(
            str(metadata_layer.get("publish_date_iso") or "").strip() or metadata_layer.get("observation_time")
        ),
        "analyst_names": bool(metadata_layer.get("analyst_names") or []),
    }
    flags = [f"missing_{k}" for k, ok in checks.items() if not ok]
    score = round(sum(1 for ok in checks.values() if ok) / max(len(checks), 1), 4)
    return {
        "checks": checks,
        "flags": flags,
        "score": score,
    }


# ---------------------------------------------------------------------------
# Candidate text gathering
# ---------------------------------------------------------------------------
def gather_candidate_text(md_text: str, content_items: List[Dict[str, Any]], model_pages: List[Any]) -> str:
    parts: List[str] = [md_text[:8000]]

    for item in content_items[:200]:
        t = item.get("text")
        if isinstance(t, str) and t.strip():
            parts.append(t.strip())
        if item.get("type") == "table":
            parts.extend(item.get("table_caption", []) or [])
            parts.extend(item.get("table_footnote", []) or [])
            parts.append(strip_html(item.get("table_body", "")))

    if model_pages and isinstance(model_pages[0], list):
        for block in model_pages[0][:80]:
            if isinstance(block, dict):
                content = block.get("content")
                if isinstance(content, str) and content.strip():
                    parts.append(content.strip())

    return "\n".join(parts)[:50000]


# ---------------------------------------------------------------------------
# P2: Improved title extraction — prefer layout titles, smart concat
# ---------------------------------------------------------------------------
def infer_title(
    md_text: str,
    content_items: List[Dict[str, Any]],
    model_pages: List[Any],
    layout_obj: Any,
) -> Tuple[Optional[str], Optional[str]]:
    """Extract title and subtitle, preferring layout JSON's title blocks.

    Strategy: collect all candidate title blocks from layout page-0,
    then apply smart concatenation: if first title is short (<40 chars)
    and a second title exists, concatenate them as the full title.
    """
    # Strategy 1: From layout JSON page-0 title blocks (most reliable)
    layout_titles = _extract_layout_titles(layout_obj)
    if layout_titles:
        return _smart_title_concat(layout_titles)

    # Strategy 2: From content list text_level == 1
    title_items = [x for x in content_items if x.get("text_level") == 1 and isinstance(x.get("text"), str)]
    if title_items:
        texts = [x["text"].strip() for x in title_items if x["text"].strip()]
        if texts:
            return _smart_title_concat(texts)

    # Strategy 3: From markdown headings
    md_lines = [ln.strip() for ln in md_text.splitlines() if ln.strip()]
    md_titles = [ln.lstrip("#").strip() for ln in md_lines if ln.startswith("#")]
    if md_titles:
        return _smart_title_concat(md_titles)

    return None, None


def _extract_layout_titles(layout_obj: Any) -> List[str]:
    """Extract title-typed blocks from layout JSON page 0."""
    pages = layout_obj
    if isinstance(layout_obj, dict):
        pages = layout_obj.get("pdf_info", [])
    if not pages or not isinstance(pages, list):
        return []

    page0 = pages[0] if pages else []
    blocks: List[Any] = []
    if isinstance(page0, list):
        blocks = page0
    elif isinstance(page0, dict):
        blocks = page0.get("para_blocks", [])

    titles = []
    for block in blocks[:40]:
        if not isinstance(block, dict):
            continue
        if str(block.get("type", "")).lower() == "title":
            content = block.get("content")
            if isinstance(content, str) and content.strip():
                titles.append(content.strip())
            else:
                # model.json style: nested lines/spans
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        sc = span.get("content")
                        if isinstance(sc, str) and sc.strip():
                            titles.append(sc.strip())
    return titles


def _smart_title_concat(titles: List[str]) -> Tuple[Optional[str], Optional[str]]:
    """If first title is short (likely a department/section name), concatenate with second."""
    if not titles:
        return None, None

    first = titles[0]
    second = titles[1] if len(titles) > 1 else None

    # Short first title is likely a section/department name, not the real title
    # e.g. "Hardware & Networking" followed by "Weekly Tech Talk: Soaring AI Spend..."
    if second and len(first) < 40:
        # Check if second title looks like a real subtitle (not a section name)
        full_title = f"{first}: {second}" if not second.startswith(first) else second
        remaining_subtitle = titles[2] if len(titles) > 2 else None
        return full_title, remaining_subtitle

    return first, second


# ---------------------------------------------------------------------------
# P2: Improved doc_type classification with keyword scoring
# ---------------------------------------------------------------------------
def infer_doc_type(text: str, folder_name: str = "") -> str:
    combined = (text + " " + folder_name).lower()
    best_type = "Equity Research"
    best_score = 0.0

    for doc_type, keywords, weight in DOC_TYPE_RULES:
        if not keywords:
            continue
        hits = sum(1 for kw in keywords if kw.lower() in combined)
        score = hits * weight
        if score > best_score:
            best_score = score
            best_type = doc_type

    return best_type


# ---------------------------------------------------------------------------
# P1: Rebuilt quality scoring
# ---------------------------------------------------------------------------
def build_quality_flags(
    title: Optional[str],
    source: Optional[str],
    observation_time: Optional[int],
    content_hash: Optional[str],
    language: Optional[str],
    page_count_layout: Optional[int],
    page_count_header: Optional[int],
    tickers: List[str],
    knowledge_depth: Optional[str],
) -> Tuple[List[str], float]:
    """Compute quality flags and a 0.0-1.0 quality score based on field completeness."""
    flags = []
    # Weights: total must sum to 1.0
    checks = {
        "title": (bool(title), 0.15),
        "source": (bool(source), 0.15),
        "observation_time": (bool(observation_time), 0.20),
        "content_hash": (bool(content_hash), 0.05),
        "language": (bool(language and language != "unknown"), 0.05),
        "tickers": (bool(tickers), 0.10),
        "knowledge_depth": (bool(knowledge_depth), 0.10),
    }

    score = 0.0
    for field, (present, weight) in checks.items():
        if present:
            score += weight
        else:
            flags.append(f"missing_{field}")

    # Bonus/penalty checks (add to remaining 0.20)
    # Ticker count sanity: 1-50 is normal range
    if tickers:
        if len(tickers) > 50:
            flags.append("excessive_tickers")
            score += 0.05  # partial credit
        elif len(tickers) < 1:
            pass  # already flagged
        else:
            score += 0.10

    # Page count consistency
    if page_count_layout and page_count_header:
        if page_count_layout == page_count_header:
            score += 0.05
        else:
            flags.append("page_count_mismatch")
            score += 0.02
    elif page_count_layout:
        score += 0.05  # can't verify but layout is present

    # Observation time sanity: should be in reasonable range (2020-2027)
    if observation_time:
        year = datetime.fromtimestamp(observation_time, tz=timezone.utc).year
        if year < 2020 or year > 2030:
            flags.append("observation_time_out_of_range")
            score -= 0.05

    return flags, round(min(max(score, 0.0), 1.0), 4)


# ---------------------------------------------------------------------------
# Fact layer v2 extraction from markdown + confidence scoring
# ---------------------------------------------------------------------------
def split_sentences_for_facts(text: str, max_sentences: int = 500) -> List[Tuple[str, int, int]]:
    """Split text into sentence-like spans while keeping character offsets."""
    spans: List[Tuple[str, int, int]] = []
    for m in re.finditer(r"[^。\n！？!?;]{10,320}[。\n！？!?;]?", text):
        s = m.group(0).strip()
        if len(s) < 10:
            continue
        spans.append((s, m.start(), m.end()))
        if len(spans) >= max_sentences:
            break
    return spans


def _normalize_heading_text(raw: str) -> str:
    s = str(raw or "").strip().rstrip("#").strip()
    if not s:
        return ""
    s = re.sub(r"`([^`]+)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def build_markdown_section_index(text: str, max_headings: int = 500) -> List[Dict[str, Any]]:
    """Build heading intervals so sentence spans can be mapped to section paths."""
    if not text:
        return []
    entries: List[Dict[str, Any]] = []
    stack: Dict[int, str] = {}
    offset = 0
    lines = text.splitlines(keepends=True)
    for line in lines:
        line_len = len(line)
        m = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*$", line)
        if m:
            level = len(m.group(1))
            title = _normalize_heading_text(m.group(2))
            if title:
                for lv in list(stack.keys()):
                    if lv >= level:
                        stack.pop(lv, None)
                stack[level] = title
                path = [stack[k] for k in sorted(stack.keys()) if k <= level and stack.get(k)]
                entries.append(
                    {
                        "start": int(offset),
                        "end": int(len(text)),
                        "level": int(level),
                        "heading": title,
                        "section_path": " > ".join(path),
                    }
                )
                if len(entries) >= max_headings:
                    break
        offset += line_len
    if not entries:
        return []
    for i in range(len(entries) - 1):
        entries[i]["end"] = int(entries[i + 1]["start"])
    entries[-1]["end"] = int(len(text))
    return entries


def resolve_section_path_for_span(
    start: int,
    section_index: List[Dict[str, Any]],
) -> Tuple[Optional[str], Optional[str], Optional[int]]:
    if not section_index:
        return None, None, None
    best: Optional[Dict[str, Any]] = None
    for ent in section_index:
        s0 = int(ent.get("start", 0) or 0)
        s1 = int(ent.get("end", 0) or 0)
        if s0 <= int(start) < max(s1, s0 + 1):
            best = ent
        elif s0 > int(start):
            break
    if not best:
        return None, None, None
    return (
        str(best.get("section_path") or "").strip() or None,
        str(best.get("heading") or "").strip() or None,
        int(best.get("level", 0) or 0) or None,
    )


def _safe_float(x: Any) -> Optional[float]:
    try:
        return float(x)
    except Exception:
        return None


def dedupe_keep_order(items: List[str], limit: int = 20) -> List[str]:
    out: List[str] = []
    seen: Set[str] = set()
    for x in items:
        s = str(x or "").strip()
        if not s:
            continue
        k = s.lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(s)
        if len(out) >= limit:
            break
    return out


def load_external_denoise_hook(script_path: Optional[Path], fn_name: str = "denoise_research_text"):
    if not isinstance(script_path, Path) or (not script_path.exists()):
        return None
    try:
        spec = importlib.util.spec_from_file_location("external_denoise_hook", str(script_path))
        if not spec or not spec.loader:
            return None
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)  # type: ignore[attr-defined]
        fn = getattr(module, fn_name, None)
        return fn if callable(fn) else None
    except Exception:
        return None


def load_noise_pattern_seed(path: Path, limit: int = 300) -> List[str]:
    if not path.exists():
        return []
    rows: List[str] = []
    try:
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s:
                continue
            try:
                obj = json.loads(s)
            except Exception:
                continue
            if not isinstance(obj, dict):
                continue
            mode = str(obj.get("mode", "")).strip().lower()
            if mode and mode != "verified":
                continue
            p = str(obj.get("pattern", "")).strip()
            if p:
                rows.append(p)
    except Exception:
        return []
    return dedupe_keep_order(rows[-limit:], limit=limit)


def detect_noise_tags(sentence: str) -> List[str]:
    tags: List[str] = []
    s = str(sentence or "")
    for k, rx in HOOK_NOISE_REGEX.items():
        if rx.search(s):
            tags.append(k)
    return tags


def is_visual_placeholder_sentence(sentence: str) -> bool:
    s = str(sentence or "").strip()
    if not s:
        return False
    if re.fullmatch(r"!\[[^\]]*\]\([^)]+\)", s):
        return True
    if re.fullmatch(r"\[\]\([^)]+\)", s):
        return True
    if re.fullmatch(r"<img[^>]*>", s, flags=re.IGNORECASE):
        return True
    return False


def is_rating_template_sentence(sentence: str) -> bool:
    low = str(sentence or "").lower()
    markers = ["reiterate rating", "rating:", "po:", "price:", "target price", "price target"]
    return any(m in low for m in markers)


def normalize_doc_type_for_conf(doc_type: Optional[str]) -> str:
    return str(doc_type or "").strip().lower()


def is_macro_or_strategy_doc(doc_type: Optional[str]) -> bool:
    dt = normalize_doc_type_for_conf(doc_type)
    return any(x in dt for x in ["macro", "strategy", "conference"])


def resolve_macro_subject(sentence: str) -> Optional[str]:
    s = str(sentence or "").strip()
    if not s:
        return None
    for rx, label in MACRO_SUBJECT_REGEX:
        if rx.search(s):
            return label
    return None


def is_high_value_observation(sentence: str, doc_type: Optional[str], fact_type: Optional[str] = None) -> bool:
    s = str(sentence or "").strip()
    if not s:
        return False
    low = s.lower()
    if any(m in low for m in HIGH_VALUE_OBS_MARKERS):
        return True
    if is_macro_or_strategy_doc(doc_type):
        if str(fact_type or "").upper() in {"MACRO_POLICY_FACT", "RISK_SCENARIO_FACT", "CAUSAL_CLAIM_FACT"}:
            return True
        return bool(has_comparison_signal(s) or re.search(r"\b(?:cpi|ppi|gdp|fomc|fed|ecb|pboc)\b", low))
    return False


def resolve_conf_profile(doc_type: Optional[str]) -> Dict[str, float]:
    dt = normalize_doc_type_for_conf(doc_type)
    for k, profile in DOC_TYPE_CONF_PROFILE.items():
        if k in dt:
            return profile
    return {"bias": -5.0, "numeric_weight": 0.8, "descriptive_bonus": 0.05, "schema_weight": 1.15}


def has_ticker_signal(sentence: str, primary_ticker: Optional[str]) -> bool:
    upper = sentence.upper()
    if primary_ticker and primary_ticker.upper() in upper:
        return True
    tokens = re.findall(r"\b[A-Z]{3,5}\b", upper)
    stop = {"THE", "WITH", "FROM", "THIS", "THAT", "WILL", "HAVE", "NOT", "ARE", "AND", "FOR"}
    return any(tok not in stop for tok in tokens)


def has_comparison_signal(sentence: str) -> bool:
    low = sentence.lower()
    return any(m in low for m in COMPARISON_MARKERS)


def is_metadata_noise_sentence(sentence: str) -> bool:
    s = sentence.strip()
    if not s:
        return True
    if s.startswith("#") and len(s) <= 90:
        return True
    for p in METADATA_NOISE_PATTERNS:
        if p.search(s):
            return True
    return False


def resolve_subject_from_alias_matches(
    sentence: str,
    primary_ticker: Optional[str],
    alias_matchers: Optional[List[AliasCandidateMatcher]],
) -> Tuple[Optional[str], List[str], bool]:
    if not alias_matchers:
        return None, [], False
    matched_aliases: List[str] = []
    candidate_tickers: Set[str] = set()
    for m in alias_matchers:
        if m.pattern.search(sentence):
            matched_aliases.append(m.alias)
            candidate_tickers.update(m.tickers)
    if not candidate_tickers:
        return None, [], False
    primary = str(primary_ticker or "").strip().upper()
    if primary and primary in candidate_tickers:
        return primary, dedupe_keep_order(matched_aliases, limit=10), len(candidate_tickers) > 1
    if len(candidate_tickers) == 1:
        return next(iter(candidate_tickers)), dedupe_keep_order(matched_aliases, limit=10), False
    # Ambiguous multi-entity alias hit and no primary_ticker to disambiguate.
    return None, dedupe_keep_order(matched_aliases, limit=10), True


def sentence_entropy(sentence: str) -> float:
    tokens = re.findall(r"[A-Za-z]+|[\u4e00-\u9fff]|[0-9]+", sentence.lower())
    if len(tokens) <= 1:
        return 0.0
    cnt: Dict[str, int] = {}
    for t in tokens:
        cnt[t] = cnt.get(t, 0) + 1
    total = float(len(tokens))
    probs = [v / total for v in cnt.values()]
    ent = -sum(p * math.log(p + 1e-12, 2) for p in probs)
    denom = math.log(max(len(cnt), 2), 2)
    return float(ent / denom) if denom > 0 else 0.0


def is_simple_list_sentence(sentence: str) -> bool:
    s = sentence.strip()
    if re.match(r"^(\d+[\)\.]|[-*•])\s+", s):
        return True
    low = s.lower()
    if len(s) < 140 and any(x in low for x in ["takeaway", "top ", "key points", "要点", "观点", "总结"]):
        return True
    return False


def semantic_density(sentence: str, primary_ticker: Optional[str]) -> Dict[str, bool]:
    has_numeric = VALUE_REGEX.search(sentence) is not None
    has_percent = "%" in sentence or bool(re.search(r"\b(?:bp|bps)\b", sentence, re.IGNORECASE))
    has_compare = has_comparison_signal(sentence)
    has_ticker = has_ticker_signal(sentence, primary_ticker)
    return {
        "has_numeric": has_numeric,
        "has_percent": has_percent,
        "has_compare": has_compare,
        "has_ticker": has_ticker,
        "is_fact_candidate": bool(has_ticker or has_numeric or has_percent or has_compare),
    }


def tokenize_semantic_text(text: str) -> Set[str]:
    low = str(text or "").lower()
    toks = re.findall(r"[a-z]{2,}|[0-9]+|[\u4e00-\u9fff]{1,4}", low)
    out: Set[str] = set()
    for t in toks:
        if t in SEMANTIC_SHADOW_STOPWORDS:
            continue
        if len(t) <= 1:
            continue
        out.add(t)
    return out


def proposition_slices(sentence: str, max_slices: int = 4) -> List[str]:
    s = str(sentence or "").strip()
    if not s:
        return []
    parts = re.split(r"[;；。！？!?]|(?:\s+-\s+)|(?:\s+and\s+)|(?:\s+but\s+)|，", s, flags=re.IGNORECASE)
    out: List[str] = []
    seen: Set[str] = set()
    for p in parts:
        x = p.strip(" -•\t\r\n")
        if len(x) < 14:
            continue
        k = x.lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(x)
        if len(out) >= max_slices:
            break
    if not out and len(s) >= 14:
        out.append(s[:280])
    return out


def compute_shadow_semantic_alignment(
    sentence: str,
    primitive_registry: Optional[PrimitiveRegistry],
    doc_type: Optional[str],
) -> Optional[Dict[str, Any]]:
    if not primitive_registry or not isinstance(getattr(primitive_registry, "scenarios", None), dict):
        return None
    if not is_macro_or_strategy_doc(doc_type):
        return None
    scenarios: Dict[str, str] = primitive_registry.scenarios  # type: ignore[assignment]
    if not scenarios:
        return None
    slices = proposition_slices(sentence, max_slices=4)
    if not slices:
        return None

    best_slot = ""
    best_score = 0.0
    best_slice = ""
    scored = 0
    for ps in slices:
        ps_low = ps.lower()
        ptoks = tokenize_semantic_text(ps)
        if not ptoks:
            continue
        for slot, desc in scenarios.items():
            st = str(slot or "").strip().upper()
            if not st:
                continue
            ref_text = f"{st} {str(desc or '')}"
            stoks = tokenize_semantic_text(ref_text)
            if not stoks:
                continue
            inter = len(ptoks & stoks)
            uni = len(ptoks | stoks)
            if uni <= 0:
                continue
            score = inter / uni
            hints = SLOT_KEYWORD_HINTS.get(st, [])
            if hints:
                hit = sum(1 for h in hints if h and h.lower() in ps_low)
                if hit > 0:
                    score = max(score, min(0.95, score + 0.08 * hit))
            scored += 1
            if score > best_score:
                best_score = score
                best_slot = st
                best_slice = ps

    if scored <= 0:
        return None
    # Shadow signal only; never used as hard gate.
    pass_threshold = 0.12
    return {
        "mode": "shadow",
        "best_slot": best_slot or None,
        "best_score": round(float(best_score), 4),
        "aligned": bool(best_score >= pass_threshold),
        "slice_count": len(slices),
        "best_slice": best_slice[:200] if best_slice else None,
        "threshold": pass_threshold,
    }


def summarize_shadow_slot_hotspots(
    facts: List[Dict[str, Any]],
    observations: List[Dict[str, Any]],
    top_k: int = 10,
) -> Dict[str, int]:
    cnt: Counter = Counter()
    for seq in (facts, observations):
        for x in seq:
            if not isinstance(x, dict):
                continue
            ss = x.get("shadow_semantic")
            if not isinstance(ss, dict):
                continue
            raw_slot = ss.get("best_slot")
            if raw_slot in (None, "", []):
                continue
            slot = str(raw_slot).strip().upper()
            if not slot or slot == "NONE":
                continue
            if slot:
                cnt[slot] += 1
    if not cnt:
        return {}
    return {k: int(v) for k, v in cnt.most_common(max(1, int(top_k)))}


def percentile(values: List[float], q: float) -> float:
    if not values:
        return 0.0
    vv = sorted(float(x) for x in values)
    if len(vv) == 1:
        return vv[0]
    qq = max(0.0, min(1.0, float(q)))
    pos = qq * (len(vv) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return vv[lo]
    frac = pos - lo
    return vv[lo] * (1.0 - frac) + vv[hi] * frac


def collect_shadow_scores_from_rows(rows: List[Dict[str, Any]]) -> List[float]:
    vals: List[float] = []
    for r in rows:
        if not isinstance(r, dict) or r.get("status") != "ok":
            continue
        for f in (r.get("facts_v2") or []):
            if not isinstance(f, dict):
                continue
            ss = f.get("shadow_semantic")
            if not isinstance(ss, dict):
                continue
            sc = _safe_float(ss.get("best_score"))
            if sc is not None:
                vals.append(float(sc))
    return vals


def recompute_fact_stats_with_context(row: Dict[str, Any]) -> None:
    facts = row.get("facts_v2", [])
    observations = row.get("observations_v2", [])
    if not isinstance(facts, list):
        facts = []
    if not isinstance(observations, list):
        observations = []
    prev = row.get("fact_stats", {}) if isinstance(row.get("fact_stats"), dict) else {}
    fs = summarize_facts(facts)
    fs["observation_count"] = int(prev.get("observation_count", len(observations)) or len(observations))
    fs["sentinel_block_count"] = int(prev.get("sentinel_block_count", 0) or 0)
    fs["sentinel_warn_count"] = int(prev.get("sentinel_warn_count", 0) or 0)
    fs["fact_candidate_count"] = int(prev.get("fact_candidate_count", 0) or 0)
    if isinstance(prev.get("denoise_hook"), dict):
        fs["denoise_hook"] = prev["denoise_hook"]
    if isinstance(prev.get("noise_pattern_suggestions"), list):
        fs["noise_pattern_suggestions"] = prev["noise_pattern_suggestions"]
    fs["shadow_scored_fact_count"] = sum(
        1 for f in facts if isinstance(f, dict) and isinstance(f.get("shadow_semantic"), dict)
    )
    fs["shadow_high_alignment_fact_count"] = sum(
        1
        for f in facts
        if isinstance(f, dict)
        and isinstance(f.get("shadow_semantic"), dict)
        and bool((f.get("shadow_semantic") or {}).get("aligned"))
    )
    fs["shadow_scored_observation_count"] = sum(
        1 for o in observations if isinstance(o, dict) and isinstance(o.get("shadow_semantic"), dict)
    )
    fs["shadow_high_alignment_observation_count"] = sum(
        1
        for o in observations
        if isinstance(o, dict)
        and isinstance(o.get("shadow_semantic"), dict)
        and bool((o.get("shadow_semantic") or {}).get("aligned"))
    )
    fs["shadow_slot_hotspots"] = summarize_shadow_slot_hotspots(facts, observations, top_k=12)
    row["fact_stats"] = fs


def apply_shadow_promotions(rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    scores = collect_shadow_scores_from_rows(rows)
    if not scores:
        return {"enabled": False, "promoted_count": 0, "p95": 0.0, "p85": 0.0}
    p85 = percentile(scores, 0.85)
    p95 = percentile(scores, 0.95)
    promoted = 0
    affected_docs: Set[str] = set()
    for r in rows:
        if not isinstance(r, dict) or r.get("status") != "ok":
            continue
        dt = normalize_doc_type_for_conf(r.get("doc_type"))
        if not any(x in dt for x in ["macro", "strategy", "conference"]):
            continue
        facts = r.get("facts_v2", [])
        if not isinstance(facts, list):
            continue
        row_changed = False
        for f in facts:
            if not isinstance(f, dict):
                continue
            sent = f.get("sentinel", {})
            if not (isinstance(sent, dict) and str(sent.get("status", "")).lower() == "warn"):
                continue
            ss = f.get("shadow_semantic")
            if not isinstance(ss, dict):
                continue
            sc = _safe_float(ss.get("best_score"))
            if sc is None or float(sc) < float(p95):
                continue
            conf = f.get("confidence", {})
            if not isinstance(conf, dict):
                conf = {}
                f["confidence"] = conf
            cur = _safe_float(conf.get("final"))
            if cur is None:
                cur = _safe_float(conf.get("calibrated"))
            if cur is None:
                cur = 0.5
            if float(cur) < 0.65:
                conf["final"] = 0.65
                conf["shadow_promotion"] = {
                    "rule": "macro_warn_p95_raise_to_pass",
                    "p95": round(float(p95), 4),
                    "score": round(float(sc), 4),
                }
                promoted += 1
                row_changed = True
        if row_changed:
            affected_docs.add(str(r.get("doc_id", "")))
            recompute_fact_stats_with_context(r)
    return {
        "enabled": True,
        "p85": round(float(p85), 4),
        "p95": round(float(p95), 4),
        "promoted_count": int(promoted),
        "affected_doc_ids": sorted(x for x in affected_docs if x),
    }


def infer_fact_type(sentence: str) -> Tuple[str, int]:
    low = sentence.lower()
    best_type = "EVIDENCE_ONLY_FACT"
    best_hits = 0

    for fact_type, keywords in FACT_TYPE_KEYWORDS.items():
        hits = sum(1 for k in keywords if k.lower() in low)
        if hits > best_hits:
            best_hits = hits
            best_type = fact_type

    # Numeric-only fallback: observed metric if no stronger semantic signal.
    if best_type == "EVIDENCE_ONLY_FACT":
        if VALUE_REGEX.search(sentence):
            return "OBSERVED_METRIC_FACT", 1
    return best_type, best_hits


def extract_value_bundle(sentence: str) -> Dict[str, Any]:
    m = VALUE_REGEX.search(sentence)
    if not m:
        return {
            "value": None,
            "numeric_value": None,
            "unit": None,
            "currency": None,
        }

    raw_num = str(m.group("num") or "").replace(",", "").strip()
    unit = (m.group("unit") or "").strip() or None
    cur = (m.group("currency") or "").strip() or None
    num = _safe_float(raw_num)

    # Map currency from unit when possible.
    if not cur and unit:
        if unit.upper() in {"USD", "EUR", "CNY", "RMB"}:
            cur = unit.upper()
        elif unit in {"元"}:
            cur = "CNY"
        elif unit in {"亿美元", "百万美元"}:
            cur = "USD"

    value_raw = m.group(0).strip() if m.group(0) else None
    return {
        "value": value_raw,
        "numeric_value": num,
        "unit": unit,
        "currency": cur,
    }


def extract_period(sentence: str) -> Optional[str]:
    for rx in PERIOD_REGEXES:
        m = rx.search(sentence)
        if m:
            return str(m.group(1)).strip()
    return None


def infer_fact_object(sentence: str, canonical_type: str) -> Optional[str]:
    low = sentence.lower()
    hints = FACT_OBJECT_HINTS.get(canonical_type, [])
    for h in hints:
        if h.lower() in low:
            return h
    if canonical_type == "EVIDENCE_ONLY_FACT":
        return None
    return canonical_type.lower().replace("_fact", "")


def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))


def compute_fact_confidence(
    fact_type: str,
    doc_type: Optional[str],
    keyword_hits: int,
    has_subject: bool,
    has_numeric: bool,
    has_period: bool,
    has_source: bool,
    evidence_len: int,
    complexity_penalty: float,
    complexity_bonus: float,
) -> Dict[str, float]:
    profile = resolve_conf_profile(doc_type)
    extraction = min(1.0, 0.45 + 0.15 * keyword_hits)
    schema_hits = int(has_subject) + int(evidence_len >= 15) + int(fact_type in FACT_CANONICAL_TYPES)
    schema_hits += int(has_numeric) + int(has_period)
    schema = min(1.0, schema_hits / 5.0)
    entity = 0.9 if has_subject else 0.45
    grounding = 0.92 if evidence_len >= 30 else (0.75 if evidence_len >= 15 else 0.55)
    if fact_type in NUMBER_REQUIRED_TYPES:
        numeric = 0.9 if has_numeric else 0.35
    else:
        numeric = 0.75 if has_numeric else 0.6
    temporal = 0.85 if has_period else 0.55
    source = 0.85 if has_source else 0.45

    penalty = 0.0
    if fact_type == "EVIDENCE_ONLY_FACT":
        penalty += 0.6
    if fact_type in NUMBER_REQUIRED_TYPES and not has_numeric:
        penalty += 0.25
    if complexity_penalty > 0:
        penalty += complexity_penalty

    z = (
        float(profile["bias"])
        + 1.7 * extraction
        + float(profile["schema_weight"]) * schema
        + 1.1 * entity
        + 1.4 * grounding
        + float(profile["numeric_weight"]) * numeric
        + 0.7 * temporal
        + 0.6 * source
        + float(profile["descriptive_bonus"]) * (1.0 if (not has_numeric and evidence_len > 80) else 0.0)
        + complexity_bonus
        - penalty
    )
    confidence_raw = sigmoid(z)
    confidence_calibrated = min(max(confidence_raw * 0.96 + 0.02, 0.0), 1.0)

    return {
        "extraction": round(extraction, 4),
        "schema": round(schema, 4),
        "entity": round(entity, 4),
        "grounding": round(grounding, 4),
        "numeric": round(numeric, 4),
        "temporal": round(temporal, 4),
        "source": round(source, 4),
        "complexity_penalty": round(complexity_penalty, 4),
        "complexity_bonus": round(complexity_bonus, 4),
        "confidence_raw": round(confidence_raw, 4),
        "confidence_calibrated": round(confidence_calibrated, 4),
        "confidence_final": round(confidence_calibrated, 4),
    }


def non_numeric_reasoning(
    sentence: str,
    canonical_fact_type: str,
    keyword_hits: int,
    is_fact_candidate: bool,
) -> str:
    if not is_fact_candidate:
        return "Not a logic fact: low semantic density."
    if canonical_fact_type == "RATING_RECOMMENDATION_FACT":
        return "Classified as rating/recommendation statement without explicit numeric value."
    if canonical_fact_type == "CAUSAL_CLAIM_FACT":
        return "Classified as causal claim based on explicit driver/causality wording."
    if canonical_fact_type == "EVENT_CATALYST_FACT":
        return "Classified as event/catalyst statement with concrete trigger semantics."
    if canonical_fact_type == "COMPARATIVE_FACT":
        return "Classified as comparative statement due to explicit comparison markers."
    if keyword_hits >= 2:
        return "Classified by strong fact-type keyword signals despite missing numeric value."
    return "Borderline non-numeric claim retained as low-confidence logic fact."


def extract_fact_layer_from_markdown(
    *,
    candidate_text: str,
    primary_ticker: Optional[str],
    source_code: Optional[str],
    publish_date_iso: Optional[str],
    observation_time: Optional[int],
    doc_type: Optional[str],
    max_facts_per_doc: int,
    primitive_registry: Optional[PrimitiveRegistry] = None,
    alias_candidate_matchers: Optional[List[AliasCandidateMatcher]] = None,
    rule_candidates: Optional[List[Dict[str, Any]]] = None,
    sentinel_enabled: bool = True,
    industry_primitives_enabled: bool = True,
    graph_context_enabled: bool = True,
    shadow_scoring_enabled: bool = True,
    denoise_hook: Optional[Any] = None,
    noise_pattern_seed: Optional[List[str]] = None,
) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], Dict[str, Any]]:
    working_text = candidate_text
    denoise_info: Dict[str, Any] = {
        "enabled": bool(callable(denoise_hook)),
        "removed_count": 0,
        "pattern_counts": {},
    }
    if callable(denoise_hook):
        try:
            try:
                hook_res = denoise_hook(working_text, extra_noise_patterns=noise_pattern_seed or [])
            except TypeError:
                hook_res = denoise_hook(working_text)
            if isinstance(hook_res, dict):
                cleaned = str(hook_res.get("cleaned_text", "")).strip()
                if cleaned:
                    working_text = cleaned
                denoise_info["removed_count"] = int(hook_res.get("removed_count", 0) or 0)
                denoise_info["pattern_counts"] = hook_res.get("pattern_counts", {}) if isinstance(hook_res.get("pattern_counts"), dict) else {}
        except Exception:
            pass

    spans = split_sentences_for_facts(working_text)
    section_index = build_markdown_section_index(working_text)
    facts: List[Dict[str, Any]] = []
    observations: List[Dict[str, Any]] = []
    sentinel_block_count = 0
    sentinel_warn_count = 0
    noise_pattern_suggestions: List[Dict[str, Any]] = []

    for idx, (sentence, start, end) in enumerate(spans):
        section_path, section_heading, section_level = resolve_section_path_for_span(start, section_index)
        if is_metadata_noise_sentence(sentence):
            continue
        if is_visual_placeholder_sentence(sentence):
            observations.append(
                {
                    "observation_id": f"obs_{idx+1:03d}",
                    "observation_type": "OBSERVATION",
                    "reason": "visual_element_exempt",
                    "evidence_text": sentence,
                    "evidence_span": {"start": int(start), "end": int(end)},
                    "section_path": section_path,
                    "section_heading": section_heading,
                    "section_level": section_level,
                }
            )
            continue
        shadow_semantic = (
            compute_shadow_semantic_alignment(sentence, primitive_registry, doc_type)
            if shadow_scoring_enabled
            else None
        )

        density = semantic_density(sentence, primary_ticker)
        if not density["is_fact_candidate"]:
            obs = {
                "observation_id": f"obs_{idx+1:03d}",
                "observation_type": "OBSERVATION",
                "reason": "low_semantic_density",
                "evidence_text": sentence,
                "evidence_span": {"start": int(start), "end": int(end)},
                "section_path": section_path,
                "section_heading": section_heading,
                "section_level": section_level,
            }
            if shadow_semantic:
                obs["shadow_semantic"] = shadow_semantic
            observations.append(obs)
            continue

        fact_type, hits = infer_fact_type(sentence)
        if fact_type not in FACT_CANONICAL_TYPES:
            fact_type = "EVIDENCE_ONLY_FACT"
        values = extract_value_bundle(sentence)
        period = extract_period(sentence)

        if (
            values.get("numeric_value") is None
            and not density["has_compare"]
            and fact_type in {"VALUATION_FACT", "OBSERVED_METRIC_FACT", "FORECAST_FACT"}
            and hits <= 1
        ):
            obs = {
                "observation_id": f"obs_{idx+1:03d}",
                "observation_type": "OBSERVATION",
                "reason": "non_numeric_generic_statement",
                "candidate_type": fact_type,
                "evidence_text": sentence,
                "evidence_span": {"start": int(start), "end": int(end)},
                "section_path": section_path,
                "section_heading": section_heading,
                "section_level": section_level,
            }
            if shadow_semantic:
                obs["shadow_semantic"] = shadow_semantic
            observations.append(obs)
            continue

        is_forecast = fact_type == "FORECAST_FACT" or ("预计" in sentence or "forecast" in sentence.lower())
        context_prev = " ".join(x[0] for x in spans[max(0, idx - 2):idx])
        context_subject_available = bool(
            primary_ticker and primary_ticker.upper() in context_prev.upper()
        )
        subject, subject_aliases, alias_ambiguous = resolve_subject_from_alias_matches(
            sentence,
            primary_ticker=primary_ticker,
            alias_matchers=alias_candidate_matchers,
        )
        if (not subject) and density["has_ticker"]:
            subject = primary_ticker
        if (not subject) and fact_type == "RATING_RECOMMENDATION_FACT" and is_rating_template_sentence(sentence):
            subject = primary_ticker
        context_resolved = False
        if (not subject) and context_subject_available and primary_ticker:
            subject = primary_ticker
            context_resolved = True
        literal_match = bool(subject and str(subject).upper() in sentence.upper())
        obj = infer_fact_object(sentence, fact_type)

        sentinel_status = "pass"
        sentinel_reason = "sentinel_not_enabled"
        if sentinel_enabled and callable(apply_logic_sentinel):
            sentinel_status, sentinel_reason = apply_logic_sentinel(
                sentence=sentence,
                fact_type=fact_type,
                subject=subject,
                doc_type=doc_type,
                has_numeric=values.get("numeric_value") is not None,
                has_period=bool(period),
                keyword_hits=hits,
                context_subject_available=context_subject_available,
                subject_aliases=subject_aliases,
            )
        if sentinel_status == "block":
            sentinel_block_count += 1
            tags = detect_noise_tags(sentence)
            if tags:
                for t in tags:
                    noise_pattern_suggestions.append(
                        {
                            "pattern": str(HOOK_NOISE_REGEX[t].pattern),
                            "tag": t,
                            "trigger_reason": sentinel_reason,
                            "example_text": sentence[:220],
                        }
                    )
            obs = {
                "observation_id": f"obs_{idx+1:03d}",
                "observation_type": "OBSERVATION",
                "reason": f"sentinel_block:{sentinel_reason}",
                "candidate_type": fact_type,
                "evidence_text": sentence,
                "evidence_span": {"start": int(start), "end": int(end)},
                "reflow_candidate": bool("entity_grounding" in sentinel_reason or "evidence_only" in sentinel_reason),
                "subject_hint": primary_ticker,
                "section_path": section_path,
                "section_heading": section_heading,
                "section_level": section_level,
            }
            if alias_ambiguous:
                obs["alias_ambiguity"] = True
                if subject_aliases:
                    obs["matched_aliases"] = subject_aliases[:10]
            if shadow_semantic:
                obs["shadow_semantic"] = shadow_semantic
            observations.append(obs)
            continue

        tok_cnt = len(re.findall(r"[A-Za-z]+|[\u4e00-\u9fff]+|[0-9]+", sentence))
        ent = sentence_entropy(sentence)
        simple_list = is_simple_list_sentence(sentence)
        schema_complete = bool(subject and obj and values.get("numeric_value") is not None and period)
        complexity_penalty = 0.0
        complexity_bonus = 0.0
        if simple_list and tok_cnt < 28:
            complexity_penalty += 0.18
        if ent < 0.45 and tok_cnt < 20:
            complexity_penalty += 0.10
        if (not simple_list) and tok_cnt >= 26 and schema_complete:
            complexity_bonus += 0.12
        if (not simple_list) and tok_cnt >= 40 and hits >= 2:
            complexity_bonus += 0.06

        conf = compute_fact_confidence(
            fact_type=fact_type,
            doc_type=doc_type,
            keyword_hits=hits,
            has_subject=bool(subject),
            has_numeric=values.get("numeric_value") is not None,
            has_period=bool(period or observation_time),
            has_source=bool(source_code),
            evidence_len=len(sentence),
            complexity_penalty=complexity_penalty,
            complexity_bonus=complexity_bonus,
        )

        fact_id = f"fact_{idx+1:03d}_{hashlib.md5((sentence + fact_type).encode('utf-8')).hexdigest()[:8]}"
        reasoning = None
        if values.get("numeric_value") is None:
            reasoning = non_numeric_reasoning(
                sentence=sentence,
                canonical_fact_type=fact_type,
                keyword_hits=hits,
                is_fact_candidate=density["is_fact_candidate"],
            )
        fact = {
            "fact_id": fact_id,
            "canonical_fact_type": fact_type,
            "raw_type": fact_type,
            "subject": subject,
            "object": obj,
            "value": values.get("value"),
            "numeric_value": values.get("numeric_value"),
            "unit": values.get("unit"),
            "currency": values.get("currency"),
            "period": period,
            "is_forecast": bool(is_forecast),
            "reasoning": reasoning,
            "evidence_text": sentence,
            "evidence_span": {"start": int(start), "end": int(end)},
            "section_path": section_path,
            "section_heading": section_heading,
            "section_level": section_level,
            "source_provenance": {
                "source": source_code,
                "publish_date_iso": publish_date_iso,
                "observation_time": observation_time,
            },
            "context_resolved": bool(context_resolved),
            "literal_match": bool(literal_match),
            "subject_aliases": subject_aliases[:10],
            "alias_ambiguity": bool(alias_ambiguous),
            "shadow_semantic": shadow_semantic,
            "confidence": {
                "breakdown": {
                    "extraction": conf["extraction"],
                    "schema": conf["schema"],
                    "entity": conf["entity"],
                    "grounding": conf["grounding"],
                    "numeric": conf["numeric"],
                    "temporal": conf["temporal"],
                    "source": conf["source"],
                    "complexity_penalty": conf["complexity_penalty"],
                    "complexity_bonus": conf["complexity_bonus"],
                    "industry_bonus": 0.0,
                    "graph_delta": 0.0,
                },
                "raw": conf["confidence_raw"],
                "calibrated": conf["confidence_calibrated"],
                "final": conf["confidence_final"],
            },
        }

        industry_bonus = 0.0
        if industry_primitives_enabled and callable(annotate_fact_with_industry_context) and primitive_registry is not None:
            ticker_for_context = subject or primary_ticker
            fact = annotate_fact_with_industry_context(
                fact=fact,
                registry=primitive_registry,
                ticker_or_alias=ticker_for_context,
            )
            ctx = fact.get("industry_context", {})
            if isinstance(ctx, dict):
                industry_bonus = float(ctx.get("confidence_bonus", 0.0) or 0.0)

        graph_delta = 0.0
        if graph_context_enabled and callable(compute_graph_consistency) and isinstance(rule_candidates, list):
            graph_res = compute_graph_consistency(fact=fact, rule_candidates=rule_candidates)
            fact["graph_context"] = graph_res
            graph_delta = float((graph_res or {}).get("confidence_delta", 0.0) or 0.0)

        if industry_bonus or graph_delta:
            conf_obj = fact.get("confidence", {})
            cal = _safe_float(conf_obj.get("calibrated")) or 0.5
            fin = _safe_float(conf_obj.get("final")) or cal
            boosted = round(min(max(fin + industry_bonus + graph_delta, 0.01), 0.99), 4)
            conf_obj["calibrated"] = round(min(max(cal + industry_bonus + graph_delta, 0.01), 0.99), 4)
            conf_obj["final"] = boosted
            bd = conf_obj.get("breakdown", {})
            if isinstance(bd, dict):
                bd["industry_bonus"] = round(industry_bonus, 4)
                bd["graph_delta"] = round(graph_delta, 4)
            fact["confidence"] = conf_obj

        if sentinel_status == "warn":
            sentinel_warn_count += 1
            prev_final = _safe_float((fact.get("confidence") or {}).get("final")) or 0.5
            fact.setdefault("confidence", {})
            fact["confidence"]["final"] = round(min(prev_final, 0.55), 4)
            fact["sentinel"] = {"status": sentinel_status, "reason": sentinel_reason}
        elif sentinel_status != "pass":
            fact["sentinel"] = {"status": sentinel_status, "reason": sentinel_reason}

        facts.append(fact)

        if len(facts) >= max_facts_per_doc:
            break

    summary = summarize_facts(facts)
    summary["observation_count"] = len(observations)
    summary["sentinel_block_count"] = int(sentinel_block_count)
    summary["sentinel_warn_count"] = int(sentinel_warn_count)
    summary["fact_candidate_count"] = int(len(spans))
    summary["shadow_scored_fact_count"] = sum(
        1 for f in facts
        if isinstance(f, dict) and isinstance(f.get("shadow_semantic"), dict)
    )
    summary["shadow_high_alignment_fact_count"] = sum(
        1 for f in facts
        if isinstance(f, dict)
        and isinstance(f.get("shadow_semantic"), dict)
        and bool((f.get("shadow_semantic") or {}).get("aligned"))
    )
    summary["shadow_scored_observation_count"] = sum(
        1 for o in observations
        if isinstance(o, dict) and isinstance(o.get("shadow_semantic"), dict)
    )
    summary["shadow_high_alignment_observation_count"] = sum(
        1 for o in observations
        if isinstance(o, dict)
        and isinstance(o.get("shadow_semantic"), dict)
        and bool((o.get("shadow_semantic") or {}).get("aligned"))
    )
    summary["shadow_slot_hotspots"] = summarize_shadow_slot_hotspots(facts, observations, top_k=12)
    summary["section_index_count"] = int(len(section_index))
    summary["fact_section_path_coverage"] = round(
        (sum(1 for f in facts if isinstance(f, dict) and str(f.get("section_path") or "").strip()) / max(len(facts), 1)),
        4,
    )
    summary["observation_section_path_coverage"] = round(
        (
            sum(
                1 for o in observations
                if isinstance(o, dict) and str(o.get("section_path") or "").strip()
            )
            / max(len(observations), 1)
        ),
        4,
    )
    summary["denoise_hook"] = denoise_info
    if noise_pattern_suggestions:
        summary["noise_pattern_suggestions"] = noise_pattern_suggestions[:100]
    return facts, observations, summary


def summarize_facts(facts: List[Dict[str, Any]]) -> Dict[str, Any]:
    type_dist: Dict[str, int] = {}
    finals: List[float] = []
    for f in facts:
        if not isinstance(f, dict):
            continue
        t = str(f.get("canonical_fact_type", "EVIDENCE_ONLY_FACT"))
        type_dist[t] = type_dist.get(t, 0) + 1
        v = _safe_float((f.get("confidence") or {}).get("final"))
        if v is not None:
            finals.append(float(v))
    avg_conf = round(sum(finals) / len(finals), 4) if finals else 0.0
    return {
        "fact_count": len(facts),
        "fact_type_distribution": type_dist,
        "avg_fact_confidence": avg_conf,
        "high_confidence_count": sum(1 for x in finals if x >= 0.85),
        "medium_confidence_count": sum(1 for x in finals if 0.65 <= x < 0.85),
        "low_confidence_count": sum(1 for x in finals if x < 0.65),
    }


def choose_llm_client(model_override: str = "") -> Optional[Dict[str, Any]]:
    providers: List[Dict[str, str]] = []

    # Preferred provider: SCNET (OpenAI-compatible endpoint)
    scnet_key = os.getenv("SCNET_API_KEY", "").strip()
    if scnet_key:
        scnet_base = os.getenv("SCNET_BASE_URL", "https://api.scnet.cn/api/llm/v1").strip()
        scnet_model = model_override.strip() or os.getenv("SCNET_MODEL", "MiniMax-M2.5").strip() or "MiniMax-M2.5"
        providers.append(
            {
                "name": "scnet",
                "api_key": scnet_key,
                "base_url": scnet_base.rstrip("/"),
                "model": scnet_model,
            }
        )

    # Fallback provider: DeepSeek
    deepseek_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if deepseek_key:
        deepseek_base = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1").strip()
        deepseek_model = model_override.strip() or os.getenv("DEEPSEEK_MODEL", "deepseek-chat").strip() or "deepseek-chat"
        providers.append(
            {
                "name": "deepseek",
                "api_key": deepseek_key,
                "base_url": deepseek_base.rstrip("/"),
                "model": deepseek_model,
            }
        )

    if not providers:
        return None
    return {"providers": providers}


SCNET_CONSECUTIVE_FAILURES = 0
SCNET_FAILURE_THRESHOLD = 3
SCNET_LLM_PAUSED = False


def extract_json_object(text: str) -> Optional[Dict[str, Any]]:
    s = (text or "").strip()
    if not s:
        return None
    if s.startswith("```json"):
        s = s[7:].lstrip()
    elif s.startswith("```"):
        s = s[3:].lstrip()
    if s.endswith("```"):
        s = s[:-3].rstrip()
    m = re.search(r"\{.*\}", s, re.DOTALL)
    candidate = m.group(0) if m else s
    try:
        data = json.loads(candidate)
        if isinstance(data, dict):
            return data
    except Exception:
        return None
    return None


def call_llm_review(
    client: Dict[str, Any],
    prompt: str,
    timeout_sec: int,
) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
    global SCNET_CONSECUTIVE_FAILURES, SCNET_LLM_PAUSED
    providers = client.get("providers") if isinstance(client, dict) else None
    if not isinstance(providers, list) or (not providers):
        return None, "invalid_client:no_providers"
    if SCNET_LLM_PAUSED:
        return None, "scnet_paused_after_3_failures"

    errors: List[str] = []
    for p in providers:
        name = str(p.get("name", "")).strip().lower()
        body = {
            "model": p["model"],
            "temperature": 0,
            "messages": [{"role": "user", "content": prompt}],
        }
        url = f"{p['base_url']}/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {p['api_key']}",
        }
        req = urllib.request.Request(
            url=url,
            data=json.dumps(body).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                payload = json.loads(resp.read().decode("utf-8", errors="ignore"))
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore") if hasattr(e, "read") else str(e)
            errors.append(f"{p.get('name','unknown')}:http_error:{e.code}:{err_body[:180]}")
            if name == "scnet":
                SCNET_CONSECUTIVE_FAILURES += 1
                if SCNET_CONSECUTIVE_FAILURES >= SCNET_FAILURE_THRESHOLD:
                    SCNET_LLM_PAUSED = True
                    return None, "scnet_paused_after_3_failures"
            continue
        except Exception as e:
            errors.append(f"{p.get('name','unknown')}:request_error:{type(e).__name__}:{e}")
            if name == "scnet":
                SCNET_CONSECUTIVE_FAILURES += 1
                if SCNET_CONSECUTIVE_FAILURES >= SCNET_FAILURE_THRESHOLD:
                    SCNET_LLM_PAUSED = True
                    return None, "scnet_paused_after_3_failures"
            continue

        try:
            content = payload["choices"][0]["message"]["content"]
        except Exception:
            errors.append(f"{p.get('name','unknown')}:invalid_response:{str(payload)[:180]}")
            if name == "scnet":
                SCNET_CONSECUTIVE_FAILURES += 1
                if SCNET_CONSECUTIVE_FAILURES >= SCNET_FAILURE_THRESHOLD:
                    SCNET_LLM_PAUSED = True
                    return None, "scnet_paused_after_3_failures"
            continue

        parsed = extract_json_object(content)
        if not parsed:
            errors.append(f"{p.get('name','unknown')}:json_parse_failed:{str(content)[:180]}")
            if name == "scnet":
                SCNET_CONSECUTIVE_FAILURES += 1
                if SCNET_CONSECUTIVE_FAILURES >= SCNET_FAILURE_THRESHOLD:
                    SCNET_LLM_PAUSED = True
                    return None, "scnet_paused_after_3_failures"
            continue
        if name == "scnet":
            SCNET_CONSECUTIVE_FAILURES = 0
        parsed["_llm_provider"] = p.get("name")
        parsed["_llm_model"] = p.get("model")
        return parsed, None

    return None, " | ".join(errors[:4]) if errors else "llm_all_failed"


def _primary_llm_provider(client: Dict[str, Any]) -> Dict[str, Any]:
    providers = client.get("providers") if isinstance(client, dict) else None
    if isinstance(providers, list) and providers and isinstance(providers[0], dict):
        return providers[0]
    return {}


def load_recent_feedback_cases(path: Path, limit: int = 6) -> List[Dict[str, Any]]:
    if limit <= 0 or (not path.exists()):
        return []
    rows: List[Dict[str, Any]] = []
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            s = line.strip()
            if not s:
                continue
            try:
                obj = json.loads(s)
            except Exception:
                continue
            if isinstance(obj, dict):
                rows.append(obj)
    if not rows:
        return []
    tail = rows[-min(limit * 4, len(rows)):]
    ranked = sorted(
        tail,
        key=lambda x: float(x.get("score_gap", 0.0) or 0.0),
        reverse=True,
    )
    out = []
    for x in ranked:
        out.append(x)
        if len(out) >= limit:
            break
    return out


def select_negative_fewshots(
    cases: List[Dict[str, Any]],
    doc_type: Optional[str],
    limit: int = 3,
) -> List[Dict[str, Any]]:
    if not cases or limit <= 0:
        return []
    dt = normalize_doc_type_for_conf(doc_type)
    ranked = sorted(
        [c for c in cases if isinstance(c, dict)],
        key=lambda x: float(x.get("score_gap", 0.0) or 0.0),
        reverse=True,
    )
    out: List[Dict[str, Any]] = []
    used_fact_types: Set[str] = set()
    used_doc_types: Set[str] = set()
    used_sources: Set[str] = set()

    # Pass 1: prioritize same doc_type while preserving diversity.
    for c in ranked:
        c_dt = normalize_doc_type_for_conf(c.get("doc_type"))
        if dt and c_dt and c_dt not in dt:
            continue
        ftype = str(c.get("canonical_fact_type", "")).strip().upper() or "__UNKNOWN__"
        src = str(c.get("source", "")).strip().upper() or "__UNKNOWN__"
        if ftype in used_fact_types or c_dt in used_doc_types or src in used_sources:
            continue
        out.append(c)
        used_fact_types.add(ftype)
        used_doc_types.add(c_dt or "__UNKNOWN__")
        used_sources.add(src)
        if len(out) >= limit:
            return out

    # Pass 2: fill remaining slots from global pool under same diversity caps.
    for c in ranked:
        c_dt = normalize_doc_type_for_conf(c.get("doc_type"))
        ftype = str(c.get("canonical_fact_type", "")).strip().upper() or "__UNKNOWN__"
        src = str(c.get("source", "")).strip().upper() or "__UNKNOWN__"
        if ftype in used_fact_types or c_dt in used_doc_types or src in used_sources:
            continue
        out.append(c)
        used_fact_types.add(ftype)
        used_doc_types.add(c_dt or "__UNKNOWN__")
        used_sources.add(src)
        if len(out) >= limit:
            return out
    return out


def build_negative_fewshot_block(cases: List[Dict[str, Any]]) -> str:
    if not cases:
        return ""
    lines = [
        "负样例错题集（用于避免重复误判）:",
    ]
    for i, c in enumerate(cases, 1):
        neg = c.get("negative_fewshot", {}) if isinstance(c.get("negative_fewshot"), dict) else {}
        evidence = str(neg.get("evidence_text", "") or c.get("evidence_text", "")).strip()[:260]
        expected = str(neg.get("expected_behavior", "")).strip()[:180]
        instruction = str(c.get("prompt_fix_instruction", "")).strip()[:180]
        ctype = str(c.get("canonical_fact_type", "")).strip()
        verdict = str(c.get("verdict", "")).strip()
        lines.append(
            f"{i}. type={ctype} verdict={verdict}\n"
            f"   evidence={evidence}\n"
            f"   expected={expected}\n"
            f"   instruction={instruction}"
        )
    return "\n".join(lines) + "\n"


def build_industry_slot_block(facts: List[Dict[str, Any]], max_items: int = 6) -> str:
    rows: List[str] = []
    seen: Set[Tuple[str, str]] = set()
    for f in facts:
        if not isinstance(f, dict):
            continue
        ctx = f.get("industry_context", {})
        if not isinstance(ctx, dict):
            continue
        ticker = str(ctx.get("ticker", "")).strip()
        sector = str(ctx.get("sector", "")).strip()
        slots = ctx.get("slots", [])
        if not ticker or not isinstance(slots, list) or not slots:
            continue
        key = (ticker.upper(), sector.lower())
        if key in seen:
            continue
        seen.add(key)
        rows.append(f"- {ticker} | sector={sector} | slots={', '.join(str(x) for x in slots[:6])}")
        if len(rows) >= max_items:
            break
    if not rows:
        return ""
    return "行业原语上下文（辅助，不可替代原文证据）:\n" + "\n".join(rows) + "\n"


def apply_llm_reflow_from_observations(
    *,
    row: Dict[str, Any],
    md_text: str,
    client: Dict[str, Any],
    max_observations: int,
    timeout_sec: int,
    max_chars: int,
) -> Dict[str, Any]:
    def _annotate_high_value_only(
        observations_list: List[Dict[str, Any]],
        doc_type_label: str,
    ) -> int:
        cnt = 0
        for obs in observations_list:
            if not isinstance(obs, dict):
                continue
            if obs.get("reflow_status") == "restored":
                continue
            sentence = str(obs.get("evidence_text", "")).strip()
            if not sentence:
                continue
            candidate_type = str(obs.get("candidate_type", "")).strip().upper()
            if is_high_value_observation(sentence, doc_type_label, candidate_type):
                obs["observation_tier"] = "HIGH_VALUE_OBSERVATION"
                obs["high_value_observation"] = True
                obs["reflow_status"] = "retained_high_value"
                inferred_macro_subject = resolve_macro_subject(sentence)
                if inferred_macro_subject:
                    obs["macro_subject_hint"] = inferred_macro_subject
                cnt += 1
        return cnt

    if max_observations <= 0:
        return {"status": "skipped", "reason": "disabled"}
    observations = row.get("observations_v2", [])
    if not isinstance(observations, list) or not observations:
        return {"status": "skipped", "reason": "no_observations"}
    candidates = [
        x for x in observations
        if isinstance(x, dict) and x.get("reflow_candidate") and str(x.get("evidence_text", "")).strip()
    ]
    doc_type = str(row.get("doc_type", "")).strip()
    if not candidates:
        high_value = _annotate_high_value_only(observations, doc_type)
        row["observations_v2"] = observations
        return {
            "status": "skipped",
            "reason": "no_reflow_candidates",
            "reflow_candidates": 0,
            "restored_count": 0,
            "high_value_observation_count": high_value,
        }
    candidates = candidates[:max_observations]
    primary_ticker = str(row.get("primary_ticker", "")).strip()
    macro_mode = is_macro_or_strategy_doc(doc_type)
    primary_sector = ""
    if isinstance(row.get("facts_v2"), list):
        for f in row["facts_v2"]:
            if not isinstance(f, dict):
                continue
            ctx = f.get("industry_context", {})
            if isinstance(ctx, dict):
                sec = str(ctx.get("sector", "")).strip()
                if sec:
                    primary_sector = sec
                    break

    prompt = (
        "你是金融研报观察值回流审核器。任务: 判断 observation 是否可恢复为 logic fact（主体还原）。\n"
        "只返回 JSON:\n"
        "{\n"
        "  \"reflows\": [\n"
        "    {\n"
        "      \"observation_id\": \"...\",\n"
        "      \"restore\": true/false,\n"
        "      \"entity_scope\": \"ticker|sector|macro_subject\",\n"
        "      \"subject\": \"可选\",\n"
        "      \"sector\": \"可选，仅 entity_scope=sector 时\",\n"
        "      \"macro_subject\": \"可选，仅 entity_scope=macro_subject 时\",\n"
        "      \"canonical_fact_type\": \"可选，必须是标准类型\",\n"
        "      \"note\": \"一句话\"\n"
        "    }\n"
        "  ]\n"
        "}\n\n"
        f"标准类型: {sorted(FACT_CANONICAL_TYPES)}\n"
        f"主主体候选 primary_ticker: {primary_ticker or 'N/A'}\n"
        f"主行业候选 primary_sector: {primary_sector or 'N/A'}\n"
        f"文档类型: {doc_type}\n"
        f"回流准则: {'宏观/策略允许 sector 或 macro_subject 回流；不强制 ticker。' if macro_mode else '优先回流到 ticker。'}\n\n"
        f"文档节选:\n{md_text[:max_chars]}\n\n"
        f"候选 observations:\n{json.dumps(candidates, ensure_ascii=False)}\n"
    )
    parsed, err = call_llm_review(client, prompt, timeout_sec=timeout_sec)
    if err:
        return {"status": "error", "reason": err}
    reflows = parsed.get("reflows", [])
    if not isinstance(reflows, list):
        return {"status": "error", "reason": "invalid_reflows_shape"}

    obs_by_id = {str(x.get("observation_id", "")): x for x in observations if isinstance(x, dict)}
    facts = row.get("facts_v2", [])
    if not isinstance(facts, list):
        facts = []

    restored = 0
    provider = {
        "name": parsed.get("_llm_provider"),
        "model": parsed.get("_llm_model"),
    }
    if not provider.get("name"):
        provider = _primary_llm_provider(client)
    high_value_observation_count = 0
    for rf in reflows:
        if not isinstance(rf, dict):
            continue
        obs_id = str(rf.get("observation_id", "")).strip()
        if not obs_id or obs_id not in obs_by_id:
            continue
        if not bool(rf.get("restore")):
            continue
        obs = obs_by_id[obs_id]
        sentence = str(obs.get("evidence_text", "")).strip()
        if not sentence:
            continue
        suggested_type = str(rf.get("canonical_fact_type", "")).strip().upper()
        inferred_type, hits = infer_fact_type(sentence)
        fact_type = suggested_type if suggested_type in FACT_CANONICAL_TYPES else inferred_type
        if fact_type not in FACT_CANONICAL_TYPES:
            fact_type = "EVIDENCE_ONLY_FACT"
        entity_scope = str(rf.get("entity_scope", "")).strip().lower()
        if entity_scope not in {"ticker", "sector", "macro_subject"}:
            entity_scope = "ticker"
        sector = str(rf.get("sector", "")).strip() or primary_sector
        macro_subject = str(rf.get("macro_subject", "")).strip() or resolve_macro_subject(sentence) or ""
        subject = (
            str(rf.get("subject", "")).strip()
            or str(obs.get("subject_hint", "")).strip()
            or primary_ticker
            or None
        )
        if entity_scope == "sector":
            subject = sector or subject
        elif entity_scope == "macro_subject":
            subject = macro_subject or subject
        values = extract_value_bundle(sentence)
        period = extract_period(sentence)
        conf = compute_fact_confidence(
            fact_type=fact_type,
            doc_type=row.get("doc_type"),
            keyword_hits=hits,
            has_subject=bool(subject),
            has_numeric=values.get("numeric_value") is not None,
            has_period=bool(period or row.get("observation_time")),
            has_source=bool(row.get("source")),
            evidence_len=len(sentence),
            complexity_penalty=0.0,
            complexity_bonus=0.0,
        )
        final = round(min(max((_safe_float(conf.get("confidence_final")) or 0.55), 0.30), 0.75), 4)
        new_fact = {
            "fact_id": f"fact_reflow_{hashlib.md5((obs_id + sentence).encode('utf-8')).hexdigest()[:10]}",
            "canonical_fact_type": fact_type,
            "raw_type": str(obs.get("candidate_type") or fact_type),
            "subject": subject,
            "object": infer_fact_object(sentence, fact_type),
            "value": values.get("value"),
            "numeric_value": values.get("numeric_value"),
            "unit": values.get("unit"),
            "currency": values.get("currency"),
            "period": period,
            "is_forecast": bool(fact_type == "FORECAST_FACT"),
            "reasoning": f"Recovered from observation by LLM subject restoration. {str(rf.get('note', '')).strip()[:200]}",
            "evidence_text": sentence,
            "evidence_span": obs.get("evidence_span"),
            "section_path": obs.get("section_path"),
            "section_heading": obs.get("section_heading"),
            "section_level": obs.get("section_level"),
            "source_provenance": {
                "source": row.get("source"),
                "publish_date_iso": row.get("publish_date_iso"),
                "observation_time": row.get("observation_time"),
            },
            "reflow_from_observation_id": obs_id,
            "confidence": {
                "breakdown": {
                    "extraction": conf["extraction"],
                    "schema": conf["schema"],
                    "entity": conf["entity"],
                    "grounding": conf["grounding"],
                    "numeric": conf["numeric"],
                    "temporal": conf["temporal"],
                    "source": conf["source"],
                    "complexity_penalty": conf["complexity_penalty"],
                    "complexity_bonus": conf["complexity_bonus"],
                    "reflow_bonus": 0.02,
                },
                "raw": conf["confidence_raw"],
                "calibrated": conf["confidence_calibrated"],
                "final": final,
            },
            "llm_reflow": {
                "entity_scope": entity_scope,
                "subject": subject,
                "sector": sector or None,
                "macro_subject": macro_subject or None,
                "note": str(rf.get("note", "")).strip()[:260],
                "model": provider.get("model"),
                "provider": provider.get("name"),
            },
        }
        facts.append(new_fact)
        obs["restored_to_fact_id"] = new_fact["fact_id"]
        obs["reflow_status"] = "restored"
        restored += 1

    high_value_observation_count += _annotate_high_value_only(observations, doc_type)

    row["facts_v2"] = facts
    row["observations_v2"] = observations
    return {
        "status": "ok",
        "reflow_candidates": len(candidates),
        "restored_count": restored,
        "high_value_observation_count": high_value_observation_count,
    }


def apply_llm_review_to_facts(
    *,
    row: Dict[str, Any],
    md_text: str,
    client: Dict[str, Any],
    max_facts_per_doc: int,
    timeout_sec: int,
    max_chars: int,
    feedback_threshold: float,
    negative_fewshot_cases: Optional[List[Dict[str, Any]]] = None,
    rule_candidates: Optional[List[Dict[str, Any]]] = None,
    include_graph_context: bool = True,
    max_reflow_observations: int = 2,
) -> Dict[str, Any]:
    facts = row.get("facts_v2", [])
    if not isinstance(facts, list) or not facts:
        return {"status": "skipped", "reason": "no_facts"}

    ranked = sorted(
        facts,
        key=lambda x: float(x.get("confidence", {}).get("final", 0.0)),
    )
    candidates = ranked[:max(1, min(max_facts_per_doc, len(ranked)))]

    fewshots = select_negative_fewshots(
        negative_fewshot_cases or [],
        doc_type=row.get("doc_type"),
        limit=3,
    )
    fewshot_block = build_negative_fewshot_block(fewshots)
    industry_block = build_industry_slot_block(facts)
    graph_block = ""
    if include_graph_context and callable(build_graph_context_block):
        graph_block = build_graph_context_block(rule_candidates or [], max_items=6)

    prompt = (
        "你是金融研报事实抽取审核器。基于文档节选，审核候选逻辑事实并仅返回JSON对象。\n"
        "重要约束: 标题、发布日期、页码、机构名属于metadata层，不是logic fact。\n"
        "输出格式:\n"
        "{\n"
        "  \"reviews\": [\n"
        "    {\n"
        "      \"fact_id\": \"...\",\n"
        "      \"verdict\": \"supported|weak|unsupported\",\n"
        "      \"confidence_delta\": -0.3 到 0.2,\n"
        "      \"canonical_fact_type\": \"可选，必须是标准类型\",\n"
        "      \"fill\": {\"period\": \"可选\", \"unit\": \"可选\", \"currency\": \"可选\", \"value\": \"可选\", \"numeric_value\": 可选数字, \"is_forecast\": 可选布尔},\n"
        "      \"note\": \"一句话\"\n"
        "    }\n"
        "  ]\n"
        "}\n\n"
        f"标准类型: {sorted(FACT_CANONICAL_TYPES)}\n\n"
        f"{fewshot_block}\n"
        f"{industry_block}\n"
        f"{graph_block}\n"
        f"文档节选:\n{md_text[:max_chars]}\n\n"
        f"候选事实:\n{json.dumps(candidates, ensure_ascii=False)}\n"
    )

    parsed, err = call_llm_review(client, prompt, timeout_sec=timeout_sec)
    if err:
        return {"status": "error", "reason": err}

    reviews = parsed.get("reviews", [])
    if not isinstance(reviews, list):
        return {"status": "error", "reason": "invalid_reviews_shape"}

    by_id = {str(f.get("fact_id")): f for f in facts if isinstance(f, dict)}
    applied = 0
    feedback_cases: List[Dict[str, Any]] = []
    verdict_score = {"supported": 0.85, "weak": 0.5, "unsupported": 0.15}
    provider = {
        "name": parsed.get("_llm_provider"),
        "model": parsed.get("_llm_model"),
    }
    if not provider.get("name"):
        provider = _primary_llm_provider(client)

    for rv in reviews:
        if not isinstance(rv, dict):
            continue
        fact_id = str(rv.get("fact_id", "")).strip()
        if not fact_id or fact_id not in by_id:
            continue
        target = by_id[fact_id]
        delta = _safe_float(rv.get("confidence_delta"))
        if delta is None:
            delta = 0.0
        delta = max(-0.35, min(0.25, float(delta)))
        verdict = str(rv.get("verdict", "")).strip().lower()

        suggested_type = str(rv.get("canonical_fact_type", "")).strip().upper()
        if suggested_type in FACT_CANONICAL_TYPES:
            target["canonical_fact_type"] = suggested_type

        fill = rv.get("fill", {})
        if isinstance(fill, dict):
            for k in ["period", "unit", "currency", "value", "numeric_value", "is_forecast"]:
                if k in fill and fill[k] not in (None, "", []):
                    if k == "numeric_value":
                        nv = _safe_float(fill[k])
                        if nv is not None:
                            target[k] = nv
                    else:
                        target[k] = fill[k]

        conf_obj = target.get("confidence", {})
        calibrated_before = _safe_float(conf_obj.get("calibrated"))
        if calibrated_before is None:
            calibrated_before = _safe_float(conf_obj.get("final"))
        if calibrated_before is None:
            calibrated_before = 0.5
        old_final = _safe_float(conf_obj.get("final"))
        if old_final is None:
            old_final = 0.5
        new_final = old_final + delta
        if verdict == "unsupported":
            new_final = min(new_final, 0.45)
        elif verdict == "weak":
            new_final = min(new_final, 0.70)

        new_final = round(min(max(new_final, 0.01), 0.99), 4)
        target.setdefault("confidence", {})
        target["confidence"]["final"] = new_final
        target["llm_review"] = {
            "verdict": verdict or "unknown",
            "confidence_delta": round(delta, 4),
            "note": str(rv.get("note", "")).strip()[:280],
            "model": provider.get("model"),
            "provider": provider.get("name"),
        }

        llm_score = verdict_score.get(verdict, 0.5)
        score_gap = abs(float(calibrated_before) - float(llm_score))
        if score_gap > float(feedback_threshold):
            note = str(rv.get("note", "")).strip()[:280]
            fix_instruction = (
                "Avoid similar mismatch: if evidence is mostly metadata/header noise, down-rank extraction and grounding. "
                "Require stronger numeric/period/entity signals before labeling as logic fact."
                if verdict == "unsupported"
                else "Improve extraction guidance: emphasize semantic density checks and avoid over-penalizing non-list dense paragraphs."
            )
            feedback_cases.append(
                {
                    "fact_id": fact_id,
                    "canonical_fact_type": target.get("canonical_fact_type"),
                    "doc_type": row.get("doc_type"),
                    "calibrated_score": round(float(calibrated_before), 4),
                    "llm_review_score": round(float(llm_score), 4),
                    "score_gap": round(score_gap, 4),
                    "verdict": verdict or "unknown",
                    "note": note,
                    "prompt_fix_instruction": fix_instruction,
                    "negative_fewshot": {
                        "evidence_text": str(target.get("evidence_text", ""))[:420],
                        "reasoning": str(target.get("reasoning", ""))[:240],
                        "expected_behavior": "Treat as observation or lower confidence unless structured fact signals are present.",
                    },
                }
            )
        applied += 1

    row["facts_v2"] = facts
    reflow_result = apply_llm_reflow_from_observations(
        row=row,
        md_text=md_text,
        client=client,
        max_observations=max_reflow_observations,
        timeout_sec=timeout_sec,
        max_chars=max_chars,
    )
    prev_obs = 0
    prev_sentinel_block = 0
    prev_sentinel_warn = 0
    prev_candidates = 0
    prev_denoise_hook: Dict[str, Any] = {}
    prev_noise_suggestions: List[Dict[str, Any]] = []
    prev_shadow_stats: Dict[str, Any] = {}
    if isinstance(row.get("fact_stats"), dict):
        prev_obs = int(row["fact_stats"].get("observation_count", 0) or 0)
        prev_sentinel_block = int(row["fact_stats"].get("sentinel_block_count", 0) or 0)
        prev_sentinel_warn = int(row["fact_stats"].get("sentinel_warn_count", 0) or 0)
        prev_candidates = int(row["fact_stats"].get("fact_candidate_count", 0) or 0)
        if isinstance(row["fact_stats"].get("denoise_hook"), dict):
            prev_denoise_hook = row["fact_stats"].get("denoise_hook", {})
        if isinstance(row["fact_stats"].get("noise_pattern_suggestions"), list):
            prev_noise_suggestions = [x for x in row["fact_stats"]["noise_pattern_suggestions"] if isinstance(x, dict)]
        for k in [
            "shadow_scored_fact_count",
            "shadow_high_alignment_fact_count",
            "shadow_scored_observation_count",
            "shadow_high_alignment_observation_count",
            "shadow_slot_hotspots",
        ]:
            if k in row["fact_stats"]:
                prev_shadow_stats[k] = row["fact_stats"][k]
    row["fact_stats"] = summarize_facts(facts)
    row["fact_stats"]["observation_count"] = prev_obs
    row["fact_stats"]["sentinel_block_count"] = prev_sentinel_block
    row["fact_stats"]["sentinel_warn_count"] = prev_sentinel_warn
    row["fact_stats"]["fact_candidate_count"] = prev_candidates
    if prev_denoise_hook:
        row["fact_stats"]["denoise_hook"] = prev_denoise_hook
    if prev_noise_suggestions:
        row["fact_stats"]["noise_pattern_suggestions"] = prev_noise_suggestions
    if prev_shadow_stats:
        for k, v in prev_shadow_stats.items():
            row["fact_stats"][k] = v
    if isinstance(reflow_result, dict):
        row["fact_stats"]["high_value_observation_count"] = int(reflow_result.get("high_value_observation_count", 0) or 0)
    return {
        "status": "ok",
        "applied_reviews": applied,
        "reviewed_candidates": len(candidates),
        "feedback_cases": feedback_cases,
        "reflow_result": reflow_result,
    }


def apply_llm_review_to_metadata(
    *,
    row: Dict[str, Any],
    md_text: str,
    client: Dict[str, Any],
    timeout_sec: int,
    max_chars: int,
) -> Dict[str, Any]:
    layer = row.get("metadata_layer", {})
    if not isinstance(layer, dict):
        layer = {}
        row["metadata_layer"] = layer

    prompt = (
        "你是金融研报metadata审核器。只审核metadata字段，不要抽取logic fact。\n"
        "返回JSON对象，格式:\n"
        "{\n"
        "  \"metadata_review\": {\n"
        "    \"title\": \"可选\",\n"
        "    \"source\": \"可选\",\n"
        "    \"publish_date_iso\": \"可选ISO8601\",\n"
        "    \"analyst_names\": [\"可选\"],\n"
        "    \"analyst_emails\": [\"可选\"],\n"
        "    \"report_id\": \"可选\"\n"
        "  },\n"
        "  \"field_verdicts\": {\n"
        "    \"title\": \"confirmed|corrected|uncertain\",\n"
        "    \"source\": \"confirmed|corrected|uncertain\",\n"
        "    \"publish_date_iso\": \"confirmed|corrected|uncertain\",\n"
        "    \"analyst_names\": \"confirmed|corrected|uncertain\",\n"
        "    \"analyst_emails\": \"confirmed|corrected|uncertain\",\n"
        "    \"report_id\": \"confirmed|corrected|uncertain\"\n"
        "  },\n"
        "  \"note\": \"一句话\"\n"
        "}\n\n"
        f"当前metadata:\n{json.dumps(layer, ensure_ascii=False)}\n\n"
        f"文档节选:\n{md_text[:max_chars]}\n"
    )
    parsed, err = call_llm_review(client, prompt, timeout_sec=timeout_sec)
    if err:
        return {"status": "error", "reason": err}

    review = parsed.get("metadata_review", {})
    verdicts = parsed.get("field_verdicts", {})
    if not isinstance(review, dict):
        return {"status": "error", "reason": "invalid_metadata_review_shape"}
    if not isinstance(verdicts, dict):
        verdicts = {}

    updates = 0

    def _apply_str(field: str) -> None:
        nonlocal updates
        val = review.get(field)
        if val is None:
            return
        s = str(val).strip()
        if not s:
            return
        old = str(layer.get(field) or "").strip()
        verdict = str(verdicts.get(field, "")).strip().lower()
        should_update = (not old) or verdict == "corrected"
        if should_update and s != old:
            layer[field] = s
            updates += 1

    def _apply_list(field: str, item_limit: int = 12) -> None:
        nonlocal updates
        val = review.get(field)
        if not isinstance(val, list):
            return
        incoming = dedupe_keep_order([str(x).strip() for x in val if str(x).strip()], limit=item_limit)
        if not incoming:
            return
        old = layer.get(field)
        old_list = old if isinstance(old, list) else []
        merged = dedupe_keep_order([*old_list, *incoming], limit=item_limit)
        if merged != old_list:
            layer[field] = merged
            updates += 1

    _apply_str("title")
    _apply_str("source")
    _apply_str("publish_date_iso")
    _apply_str("report_id")
    _apply_list("analyst_names", item_limit=8)
    _apply_list("analyst_emails", item_limit=12)

    row["metadata_layer"] = layer
    row["metadata_validation"] = validate_metadata_layer(layer)
    row["analyst_names"] = layer.get("analyst_names", [])
    row["analyst_emails"] = layer.get("analyst_emails", [])
    row["report_id"] = layer.get("report_id")
    if not str(row.get("source") or "").strip() and str(layer.get("source") or "").strip():
        row["source"] = layer.get("source")
    if not str(row.get("title") or "").strip() and str(layer.get("title") or "").strip():
        row["title"] = layer.get("title")
    if not str(row.get("publish_date_iso") or "").strip() and str(layer.get("publish_date_iso") or "").strip():
        row["publish_date_iso"] = layer.get("publish_date_iso")

    return {
        "status": "ok",
        "applied_updates": updates,
        "note": str(parsed.get("note", "")).strip()[:280],
    }


# ---------------------------------------------------------------------------
# Main extraction
# ---------------------------------------------------------------------------
def extract_metadata_for_folder(
    folder: Path,
    matchers: List[TickerMatcher],
    alias_candidate_matchers: Optional[List[AliasCandidateMatcher]] = None,
    max_facts_per_doc: int = 20,
    primitive_registry: Optional[PrimitiveRegistry] = None,
    rule_layer_path: Optional[Path] = None,
    sentinel_enabled: bool = True,
    industry_primitives_enabled: bool = True,
    graph_context_enabled: bool = True,
    shadow_scoring_enabled: bool = True,
    denoise_hook: Optional[Any] = None,
    noise_pattern_seed: Optional[List[str]] = None,
) -> Dict[str, Any]:
    md_path = pick_first_file(folder, "*.md")
    content_path = pick_first_file(folder, "*+内容列表.json")
    layout_path = pick_first_file(folder, "*+布局.json")
    model_path = pick_first_file(folder, "*_model.json")

    missing = [
        name
        for name, p in [
            ("md", md_path),
            ("content_list", content_path),
            ("layout", layout_path),
        ]
        if p is None
    ]
    if missing:
        return {
            "source_folder": str(folder),
            "status": "error",
            "error": f"missing_files:{','.join(missing)}",
        }

    md_text = md_path.read_text(encoding="utf-8", errors="ignore")
    content_items = load_json(content_path)
    layout_obj = load_json(layout_path)
    model_pages = load_json(model_path) if model_path else []

    if not isinstance(content_items, list):
        content_items = []
    if not isinstance(layout_obj, (dict, list)):
        layout_obj = {}
    if not isinstance(model_pages, list):
        model_pages = []

    # --- P0: Source detection from layout headers ---
    layout_headers = extract_layout_page0_headers(layout_obj)
    # Also try model.json as fallback for headers
    model_headers = extract_layout_page0_headers(model_pages)
    all_headers = layout_headers + model_headers
    folder_name = folder.name

    source_code, source_full, source_tz = detect_source(all_headers, folder_name)
    source_region = detect_source_region(all_headers)

    # --- P0: Language detection ---
    language = detect_language(md_text)

    # --- P0: Content hash ---
    content_hash = hashlib.sha256(md_text.encode("utf-8")).hexdigest()

    # --- Structural stats ---
    page_count_layout = 0
    if isinstance(layout_obj, dict):
        page_count_layout = len(layout_obj.get("pdf_info", []) or [])
    elif isinstance(layout_obj, list):
        page_count_layout = len(layout_obj)

    type_counts = Counter(item.get("type", "unknown") for item in content_items if isinstance(item, dict))
    table_items = [x for x in content_items if isinstance(x, dict) and x.get("type") == "table"]

    # --- P2: Improved title extraction ---
    title, subtitle = infer_title(md_text, content_items, model_pages, layout_obj)

    candidate_text = gather_candidate_text(md_text, content_items, model_pages)
    analyst_fields = extract_analyst_fields(md_text, candidate_text)

    # --- Date parsing with region-aware CST ---
    iso_dt, obs_time, tz_name, date_match = parse_datetime_from_text(
        candidate_text[:12000], source_region=source_region,
    )
    if obs_time is None:
        # Fallback: use file mtime when no publish date can be parsed from text.
        ts = int(md_path.stat().st_mtime)
        dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        iso_dt = dt.isoformat()
        obs_time = ts
        tz_name = "UTC"
        date_match = f"fallback_mtime:{dt.date().isoformat()}"
    page_count_header = extract_pages_from_text(candidate_text[:2000])

    # --- P2: Improved doc_type ---
    doc_type = infer_doc_type(
        (title or "") + "\n" + (subtitle or "") + "\n" + candidate_text[:3000],
        folder_name=folder_name,
    )

    # --- P2: Enhanced knowledge_depth ---
    fin_table = has_financial_table_content(content_items)
    knowledge_depth = choose_knowledge_depth(
        candidate_text[:20000],
        table_count=len(table_items),
        has_financial_table=fin_table,
    )

    # --- Ticker detection with ambiguity filter ---
    table_blob_parts = []
    for t in table_items:
        table_blob_parts.extend(t.get("table_caption", []) or [])
        table_blob_parts.extend(t.get("table_footnote", []) or [])
        table_blob_parts.append(strip_html(t.get("table_body", "")))
    table_blob = "\n".join(table_blob_parts)

    tickers = detect_tickers((title or "") + "\n" + md_text[:15000] + "\n" + table_blob, matchers)

    # --- P0: Smart primary ticker ---
    primary_ticker = rank_primary_ticker(tickers, title, subtitle, md_text)

    causal_signals = [kw for kw in CAUSAL_KEYWORDS if kw.lower() in candidate_text.lower()]

    # --- P1: Rebuilt quality scoring ---
    quality_flags, quality_score = build_quality_flags(
        title=title,
        source=source_code,
        observation_time=obs_time,
        content_hash=content_hash,
        language=language,
        page_count_layout=page_count_layout,
        page_count_header=page_count_header,
        tickers=tickers,
        knowledge_depth=knowledge_depth,
    )

    metadata_layer = build_metadata_layer(
        title=title,
        subtitle=subtitle,
        source_code=source_code,
        source_full=source_full,
        publish_date_iso=iso_dt,
        publish_timezone=tz_name,
        observation_time=obs_time,
        analyst_names=analyst_fields.get("analyst_names", []),
        analyst_emails=analyst_fields.get("analyst_emails", []),
        report_id=analyst_fields.get("report_id"),
    )
    metadata_validation = validate_metadata_layer(metadata_layer)

    source_path_canonical = None
    doc_id_v2 = None
    if callable(canonicalize_source_path):
        source_path_canonical = canonicalize_source_path(str(md_path), project_root=str(ROOT))
    if callable(generate_doc_id_v2):
        try:
            doc_id_v2 = generate_doc_id_v2(str(md_path), project_root=str(ROOT), length=20)
        except Exception:
            doc_id_v2 = None

    doc_id = content_hash[:12]
    doc_rule_candidates: List[Dict[str, Any]] = []
    if graph_context_enabled and callable(load_rule_candidates_for_doc) and isinstance(rule_layer_path, Path):
        doc_rule_candidates = load_rule_candidates_for_doc(doc_id=doc_id, rule_layer_path=rule_layer_path)

    facts_v2, observations_v2, fact_stats = extract_fact_layer_from_markdown(
        candidate_text=candidate_text,
        primary_ticker=primary_ticker,
        source_code=source_code,
        publish_date_iso=iso_dt,
        observation_time=obs_time,
        doc_type=doc_type,
        max_facts_per_doc=max_facts_per_doc,
        primitive_registry=primitive_registry,
        alias_candidate_matchers=alias_candidate_matchers,
        rule_candidates=doc_rule_candidates,
        sentinel_enabled=sentinel_enabled,
        industry_primitives_enabled=industry_primitives_enabled,
        graph_context_enabled=graph_context_enabled,
        shadow_scoring_enabled=shadow_scoring_enabled,
        denoise_hook=denoise_hook,
        noise_pattern_seed=noise_pattern_seed,
    )

    ingest_time = int(time.time())

    return {
        "status": "ok",
        "doc_id": doc_id,
        "doc_id_v2": doc_id_v2,
        "doc_id_version": "v2_path_sha256_20" if doc_id_v2 else None,
        "content_hash": content_hash,
        "source_path_canonical": source_path_canonical,
        "source_folder": str(folder),
        "source_files": {
            "md": str(md_path),
            "content_list": str(content_path),
            "layout": str(layout_path),
            "model": str(model_path) if model_path else "",
        },
        # --- Core identity fields ---
        "source": source_code,
        "source_full_name": source_full,
        "source_account": source_code,  # alias for downstream compatibility
        "title": title,
        "subtitle": subtitle,
        "analyst_names": analyst_fields.get("analyst_names", []),
        "analyst_emails": analyst_fields.get("analyst_emails", []),
        "report_id": analyst_fields.get("report_id"),
        "language": language,
        # --- Time fields ---
        "publish_date_raw": date_match,
        "publish_date_iso": iso_dt,
        "publish_timezone": tz_name,
        "observation_time": obs_time,
        "ingest_time": ingest_time,
        # --- Classification ---
        "doc_type": doc_type,
        "knowledge_depth": knowledge_depth,
        # --- Structural ---
        "page_count_layout": page_count_layout,
        "page_count_header": page_count_header,
        "page_count_consistent": (
            None
            if page_count_header is None
            else bool(page_count_layout == page_count_header)
        ),
        "content_stats": {
            "block_type_counts": dict(type_counts),
            "table_count": len(table_items),
            "image_count": type_counts.get("image", 0),
            "text_count": type_counts.get("text", 0),
            "list_count": type_counts.get("list", 0),
        },
        # --- Entities ---
        "tickers": tickers,
        "primary_ticker": primary_ticker,
        "causal_signals": causal_signals[:20],
        # --- Fact layer v2 ---
        "fact_layer_version": FACT_LAYER_VERSION,
        "facts_v2": facts_v2,
        "observations_v2": observations_v2,
        "fact_stats": fact_stats,
        "rule_layer_candidates_count": len(doc_rule_candidates),
        # --- Metadata layer ---
        "metadata_layer_version": "metadata_layer_v2",
        "metadata_layer": metadata_layer,
        "metadata_validation": metadata_validation,
        # --- Quality ---
        "quality_flags": quality_flags,
        "quality_score": quality_score,
        "quality_action": "pass" if quality_score >= 0.7 else ("block" if quality_score >= 0.4 else "trash"),
    }


def pick_random_folders(root: Path, count: int, seed: int) -> List[Path]:
    folders = [p for p in sorted(root.iterdir()) if p.is_dir()]
    rng = random.Random(seed)
    if count >= len(folders):
        return folders
    return sorted(rng.sample(folders, count))


def load_folder_list(from_file: Path) -> List[Path]:
    rows = []
    for line in from_file.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            rows.append(Path(s))
    return rows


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


def write_metadata_shard(processed_root: Path, folder: Path, row: Dict[str, Any]) -> Path:
    shard_dir = processed_root / "shards" / folder_slug(folder)
    shard_dir.mkdir(parents=True, exist_ok=True)
    shard_path = shard_dir / "metadata.json"
    shard_path.write_text(json.dumps(row, ensure_ascii=False, indent=2), encoding="utf-8")
    return shard_path


def build_metadata_latest(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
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
        # Prefer pass > block > trash; then higher score
        rank = {"pass": 3, "block": 2, "trash": 1}
        qa_new = rank.get(str(r.get("quality_action", "")).lower(), 0)
        qa_old = rank.get(str(existing.get("quality_action", "")).lower(), 0)
        if qa_new > qa_old:
            best_by_hash[ch] = r
            continue
        if qa_new == qa_old and float(r.get("quality_score", 0)) > float(existing.get("quality_score", 0)):
            best_by_hash[ch] = r
    out = list(best_by_hash.values())
    out.sort(key=lambda x: str(x.get("source_folder", "")))
    return out


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Extract metadata from MinerU report folders.")
    p.add_argument("--folders", nargs="*", default=[], help="Explicit report folders.")
    p.add_argument("--from-file", type=str, default="", help="Path list file (one folder per line).")
    p.add_argument("--random-root", type=str, default="", help="Random sample root directory.")
    p.add_argument("--random-count", type=int, default=0, help="Random sample count.")
    p.add_argument("--seed", type=int, default=42, help="Random seed.")
    p.add_argument("--output", type=str, default="", help="Output JSON file path.")
    p.add_argument(
        "--processed-root",
        type=str,
        default=str(Path(__file__).resolve().parents[3] / "documents" / "processed_metadata"),
        help="Root directory for sharded artifacts, latest views, manifests, and ingestion state.",
    )
    p.add_argument("--run-id", type=str, default="", help="Optional run identifier; default is timestamp.")
    p.add_argument("--force", action="store_true", help="Force re-extract even if content_hash is already in state.")
    p.add_argument(
        "--max-facts-per-doc",
        type=int,
        default=20,
        help="Max number of fact_layer_v2 facts extracted per document.",
    )
    p.add_argument(
        "--llm-sample-size",
        type=int,
        default=0,
        help="Number of extracted documents to sample for LLM fact review.",
    )
    p.add_argument(
        "--llm-max-facts-per-doc",
        type=int,
        default=3,
        help="For sampled docs, max number of low-confidence facts to review via LLM.",
    )
    p.add_argument(
        "--llm-model",
        type=str,
        default="",
        help="Override model name for LLM review. Defaults from env DEEPSEEK_MODEL.",
    )
    p.add_argument(
        "--llm-timeout-sec",
        type=int,
        default=60,
        help="HTTP timeout in seconds for each LLM review request.",
    )
    p.add_argument(
        "--llm-max-chars",
        type=int,
        default=10000,
        help="Max markdown chars sent to LLM per sampled document.",
    )
    p.add_argument(
        "--llm-observation-reflow-per-doc",
        type=int,
        default=4,
        help="For sampled docs, max observation candidates for LLM restoration reflow (ticker/sector/macro_subject).",
    )
    p.add_argument(
        "--llm-metadata-sample-size",
        type=int,
        default=0,
        help="Number of extracted documents to sample for LLM metadata validation/completion.",
    )
    p.add_argument(
        "--feedback-threshold",
        type=float,
        default=0.2,
        help="If |LLM score - calibrated score| exceeds this, write a negative-feedback case.",
    )
    p.add_argument(
        "--feedback-fewshot-count",
        type=int,
        default=4,
        help="How many recent low-confidence feedback cases to inject into LLM review prompt.",
    )
    p.add_argument(
        "--rule-layer-json",
        type=str,
        default="",
        help="Optional path to rule-layer extraction JSON used for graph-context soft evidence.",
    )
    p.add_argument("--disable-sentinel", action="store_true", help="Disable logic sentinel gate.")
    p.add_argument("--disable-industry-primitives", action="store_true", help="Disable industry primitive annotation/bonus.")
    p.add_argument("--disable-graph-context", action="store_true", help="Disable graph soft-evidence in extraction and LLM review.")
    p.add_argument("--disable-shadow-scoring", action="store_true", help="Disable proposition slicing + semantic shadow scoring (analysis-only).")
    p.add_argument("--disable-denoise-hook", action="store_true", help="Disable external denoise hook before fact extraction.")
    p.add_argument(
        "--denoise-hook-script",
        type=str,
        default=str(Path(__file__).resolve().parents[3] / "scripts" / "build_doc_tree.py"),
        help="Path to external denoise hook script (expects denoise_research_text).",
    )
    p.add_argument(
        "--noise-patterns-path",
        type=str,
        default="",
        help="Path to noise_patterns.jsonl for denoise feedback loop; defaults to processed_root/feedback/noise_patterns.jsonl",
    )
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
    sentinel_enabled = not bool(args.disable_sentinel)
    industry_primitives_enabled = not bool(args.disable_industry_primitives)
    graph_context_enabled = not bool(args.disable_graph_context)
    shadow_scoring_enabled = not bool(args.disable_shadow_scoring)
    denoise_hook_enabled = not bool(args.disable_denoise_hook)
    repo_root = Path(__file__).resolve().parents[3]
    noise_patterns_path = Path(args.noise_patterns_path).expanduser() if args.noise_patterns_path else (processed_root / "feedback" / "noise_patterns.jsonl")
    denoise_hook_script = Path(args.denoise_hook_script).expanduser() if args.denoise_hook_script else None
    denoise_hook = load_external_denoise_hook(denoise_hook_script) if denoise_hook_enabled else None
    noise_pattern_seed = load_noise_pattern_seed(noise_patterns_path, limit=300) if denoise_hook_enabled else []
    primitive_registry: Optional[PrimitiveRegistry] = None
    if industry_primitives_enabled and callable(load_primitive_registry):
        try:
            primitive_registry = load_primitive_registry(repo_root)
        except Exception:
            primitive_registry = None
    rule_layer_path = Path(args.rule_layer_json).expanduser() if args.rule_layer_json else None
    if not graph_context_enabled:
        rule_layer_path = None
    if rule_layer_path and (not rule_layer_path.exists()):
        print(f"Warning: rule-layer file not found, skip graph soft evidence: {rule_layer_path}")
        rule_layer_path = None
    if denoise_hook_enabled and not callable(denoise_hook):
        print(f"Warning: denoise hook unavailable from script: {denoise_hook_script}")

    state_path = processed_root / "ingestion_state.json"
    state = load_state(state_path)
    metadata_state = state.get("metadata", {}) if isinstance(state.get("metadata"), dict) else {}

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

    master_config_path = Path(args.master_config)
    alias_map = load_master_ticker_aliases(master_config_path)
    alias_candidates_map = load_master_alias_candidates(master_config_path)
    matchers = build_matchers(alias_map)
    alias_candidate_matchers = build_alias_candidate_matchers(alias_candidates_map)

    changed_hashes: List[str] = []
    reused_hashes: List[str] = []
    error_rows: List[Dict[str, Any]] = []
    noise_pattern_rows_all: List[Dict[str, Any]] = []
    outputs = []
    for folder in unique_folders:
        quick_hash = compute_md_content_hash_for_folder(folder)
        if quick_hash and (not args.force):
            prev = metadata_state.get(quick_hash)
            if isinstance(prev, dict):
                shard_path = Path(str(prev.get("shard_path", "")))
                if shard_path.exists():
                    try:
                        reused_row = json.loads(shard_path.read_text(encoding="utf-8"))
                        outputs.append(reused_row)
                        reused_hashes.append(quick_hash)
                        continue
                    except Exception:
                        pass
        try:
            row = extract_metadata_for_folder(
                folder,
                matchers,
                alias_candidate_matchers=alias_candidate_matchers,
                max_facts_per_doc=max(1, int(args.max_facts_per_doc)),
                primitive_registry=primitive_registry,
                rule_layer_path=rule_layer_path,
                sentinel_enabled=sentinel_enabled,
                industry_primitives_enabled=industry_primitives_enabled,
                graph_context_enabled=graph_context_enabled,
                shadow_scoring_enabled=shadow_scoring_enabled,
                denoise_hook=denoise_hook,
                noise_pattern_seed=noise_pattern_seed,
            )
            outputs.append(row)
            if row.get("status") == "ok":
                fs = row.get("fact_stats", {})
                if isinstance(fs, dict) and isinstance(fs.get("noise_pattern_suggestions"), list):
                    for n in fs.get("noise_pattern_suggestions", []):
                        if isinstance(n, dict):
                            n["run_id"] = run_id
                            n["source_folder"] = row.get("source_folder")
                            n["doc_type"] = row.get("doc_type")
                            noise_pattern_rows_all.append(n)
                shard_path = write_metadata_shard(processed_root, folder, row)
                ch = str(row.get("content_hash", "")).strip()
                if ch:
                    metadata_state[ch] = {
                        "doc_id": row.get("doc_id"),
                        "source_folder": row.get("source_folder"),
                        "shard_path": str(shard_path),
                        "last_run_id": run_id,
                        "last_processed_at": datetime.now().isoformat(timespec="seconds"),
                        "version": "metadata_v2_sharded",
                    }
                    changed_hashes.append(ch)
        except Exception as e:  # defensive
            err = {
                "source_folder": str(folder),
                "status": "error",
                "error": f"exception:{type(e).__name__}:{e}",
            }
            outputs.append(err)
            error_rows.append(err)

    feedback_cases_all: List[Dict[str, Any]] = []
    feedback_cases_written_count = 0
    feedback_path = processed_root / "feedback" / "low_confidence_cases.jsonl"
    feedback_fewshots = load_recent_feedback_cases(
        feedback_path,
        limit=max(0, int(args.feedback_fewshot_count)),
    )
    shadow_promotion_summary = apply_shadow_promotions(outputs) if shadow_scoring_enabled else {
        "enabled": False,
        "promoted_count": 0,
        "p85": 0.0,
        "p95": 0.0,
    }

    # Optional: LLM sampled review for fact-layer + metadata-layer validation/completion.
    if args.llm_sample_size > 0 or args.llm_metadata_sample_size > 0:
        client = choose_llm_client(model_override=args.llm_model)
        ok_indices = [
            i for i, r in enumerate(outputs)
            if isinstance(r, dict) and r.get("status") == "ok"
        ]
        fact_ok_indices = [
            i for i in ok_indices
            if isinstance(outputs[i].get("facts_v2"), list) and outputs[i].get("facts_v2")
        ]
        rng = random.Random(args.seed)
        fact_sample_n = min(len(fact_ok_indices), max(0, int(args.llm_sample_size)))
        meta_sample_n = min(len(ok_indices), max(0, int(args.llm_metadata_sample_size)))
        sampled_facts = rng.sample(fact_ok_indices, fact_sample_n) if fact_sample_n > 0 else []
        sampled_meta = rng.sample(ok_indices, meta_sample_n) if meta_sample_n > 0 else []

        sample_plan: Dict[int, Dict[str, bool]] = {}
        for i in sampled_facts:
            sample_plan.setdefault(i, {})["fact"] = True
        for i in sampled_meta:
            sample_plan.setdefault(i, {})["metadata"] = True

        if not client:
            for i, plan in sample_plan.items():
                if plan.get("fact"):
                    outputs[i]["llm_fact_review"] = {
                        "status": "skipped",
                        "reason": "missing_deepseek_api_key_in_env",
                        "sampled": True,
                    }
                if plan.get("metadata"):
                    outputs[i]["llm_metadata_review"] = {
                        "status": "skipped",
                        "reason": "missing_deepseek_api_key_in_env",
                        "sampled": True,
                    }
        else:
            for i, plan in sample_plan.items():
                row = outputs[i]
                md_file = str((row.get("source_files") or {}).get("md", "")).strip()
                if not md_file or not Path(md_file).exists():
                    if plan.get("fact"):
                        row["llm_fact_review"] = {
                            "status": "error",
                            "reason": "missing_md_file",
                            "sampled": True,
                        }
                    if plan.get("metadata"):
                        row["llm_metadata_review"] = {
                            "status": "error",
                            "reason": "missing_md_file",
                            "sampled": True,
                        }
                    continue
                md_text = Path(md_file).read_text(encoding="utf-8", errors="ignore")

                if plan.get("fact"):
                    doc_rule_candidates = []
                    if graph_context_enabled and callable(load_rule_candidates_for_doc) and isinstance(rule_layer_path, Path):
                        doc_rule_candidates = load_rule_candidates_for_doc(
                            doc_id=str(row.get("doc_id", "")),
                            rule_layer_path=rule_layer_path,
                        )
                    fact_review_result = apply_llm_review_to_facts(
                        row=row,
                        md_text=md_text,
                        client=client,
                        max_facts_per_doc=max(1, int(args.llm_max_facts_per_doc)),
                        timeout_sec=max(5, int(args.llm_timeout_sec)),
                        max_chars=max(1000, int(args.llm_max_chars)),
                        feedback_threshold=max(0.0, float(args.feedback_threshold)),
                        negative_fewshot_cases=feedback_fewshots,
                        rule_candidates=doc_rule_candidates,
                        include_graph_context=graph_context_enabled,
                        max_reflow_observations=max(0, int(args.llm_observation_reflow_per_doc)),
                    )
                    fact_review_result["sampled"] = True
                    row["llm_fact_review"] = fact_review_result
                    if isinstance(fact_review_result.get("feedback_cases"), list):
                        row["feedback_case_count"] = len(fact_review_result["feedback_cases"])
                        for c in fact_review_result["feedback_cases"]:
                            if isinstance(c, dict):
                                c["run_id"] = run_id
                                c["source_folder"] = row.get("source_folder")
                                c["source"] = row.get("source")
                                feedback_cases_all.append(c)

                if plan.get("metadata"):
                    metadata_review_result = apply_llm_review_to_metadata(
                        row=row,
                        md_text=md_text,
                        client=client,
                        timeout_sec=max(5, int(args.llm_timeout_sec)),
                        max_chars=max(1000, int(args.llm_max_chars)),
                    )
                    metadata_review_result["sampled"] = True
                    row["llm_metadata_review"] = metadata_review_result

                # Persist updated sampled rows to shard.
                ch = str(row.get("content_hash", "")).strip()
                shard_path = Path(str((metadata_state.get(ch) or {}).get("shard_path", "")))
                if ch and shard_path and shard_path.exists():
                    shard_path.write_text(json.dumps(row, ensure_ascii=False, indent=2), encoding="utf-8")

    if feedback_cases_all:
        unique_cases: List[Dict[str, Any]] = []
        seen_case_keys: Set[Tuple[str, str, str, str, str]] = set()
        for c in feedback_cases_all:
            key = (
                str(c.get("run_id", "")),
                str(c.get("source_folder", "")),
                str(c.get("fact_id", "")),
                str(c.get("verdict", "")),
                str(c.get("note", "")),
            )
            if key in seen_case_keys:
                continue
            seen_case_keys.add(key)
            unique_cases.append(c)

        existing_keys: Set[Tuple[str, str, str, str, str]] = set()
        if feedback_path.exists():
            with feedback_path.open("r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    s = line.strip()
                    if not s:
                        continue
                    try:
                        obj = json.loads(s)
                    except Exception:
                        continue
                    if not isinstance(obj, dict):
                        continue
                    existing_keys.add(
                        (
                            str(obj.get("run_id", "")),
                            str(obj.get("source_folder", "")),
                            str(obj.get("fact_id", "")),
                            str(obj.get("verdict", "")),
                            str(obj.get("note", "")),
                        )
                    )

        to_write = [c for c in unique_cases if (
            str(c.get("run_id", "")),
            str(c.get("source_folder", "")),
            str(c.get("fact_id", "")),
            str(c.get("verdict", "")),
            str(c.get("note", "")),
        ) not in existing_keys]

        feedback_path.parent.mkdir(parents=True, exist_ok=True)
        with feedback_path.open("a", encoding="utf-8") as f:
            for c in to_write:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")
                feedback_cases_written_count += 1

    noise_pattern_written_count = 0
    if noise_pattern_rows_all:
        noise_patterns_path.parent.mkdir(parents=True, exist_ok=True)
        existing_keys: Set[Tuple[str, str]] = set()
        if noise_patterns_path.exists():
            for line in noise_patterns_path.read_text(encoding="utf-8", errors="ignore").splitlines():
                s = line.strip()
                if not s:
                    continue
                try:
                    obj = json.loads(s)
                except Exception:
                    continue
                if isinstance(obj, dict):
                    existing_keys.add((str(obj.get("pattern", "")), str(obj.get("tag", ""))))
        dedup: List[Dict[str, Any]] = []
        local_seen: Set[Tuple[str, str]] = set()
        for n in noise_pattern_rows_all:
            key = (str(n.get("pattern", "")), str(n.get("tag", "")))
            if not key[0] or key in local_seen or key in existing_keys:
                continue
            local_seen.add(key)
            dedup.append(n)
        if dedup:
            with noise_patterns_path.open("a", encoding="utf-8") as f:
                for n in dedup:
                    n.setdefault("mode", "candidate")
                    f.write(json.dumps(n, ensure_ascii=False) + "\n")
                    noise_pattern_written_count += 1

    # Rebuild latest view from current outputs + known shard rows in state for global completeness.
    all_rows = []
    seen_hash = set()
    for row in outputs:
        if row.get("status") != "ok":
            continue
        ch = str(row.get("content_hash", "")).strip()
        if ch:
            seen_hash.add(ch)
        all_rows.append(row)

    for ch, meta in metadata_state.items():
        if ch in seen_hash:
            continue
        sp = Path(str(meta.get("shard_path", "")))
        if not sp.exists():
            continue
        try:
            all_rows.append(json.loads(sp.read_text(encoding="utf-8")))
        except Exception:
            continue

    latest_rows = build_metadata_latest(all_rows)
    latest_path = processed_root / "metadata_latest.json"
    latest_tmp = latest_path.with_suffix(".json.tmp")
    latest_path.parent.mkdir(parents=True, exist_ok=True)
    latest_tmp.write_text(json.dumps(latest_rows, ensure_ascii=False, indent=2), encoding="utf-8")
    latest_tmp.replace(latest_path)

    # Snapshot + manifest for audit
    snapshots_dir = processed_root / "snapshots"
    snapshots_dir.mkdir(parents=True, exist_ok=True)
    snapshot_path = snapshots_dir / f"{run_id}_metadata.json"
    snapshot_path.write_text(json.dumps(outputs, ensure_ascii=False, indent=2), encoding="utf-8")

    manifests_dir = processed_root / "manifests"
    manifests_dir.mkdir(parents=True, exist_ok=True)
    shadow_slot_counter: Counter = Counter()
    for row in outputs:
        if not isinstance(row, dict) or row.get("status") != "ok":
            continue
        fs = row.get("fact_stats", {})
        if not isinstance(fs, dict):
            continue
        hs = fs.get("shadow_slot_hotspots", {})
        if not isinstance(hs, dict):
            continue
        for k, v in hs.items():
            kk = str(k).strip().upper()
            vv = int(v or 0)
            if kk and vv > 0:
                shadow_slot_counter[kk] += vv
    manifest = {
        "run_id": run_id,
        "pipeline": "metadata",
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "force": bool(args.force),
        "fact_layer_version": FACT_LAYER_VERSION,
        "metadata_layer_version": "metadata_layer_v2",
        "max_facts_per_doc": int(args.max_facts_per_doc),
        "llm_sample_size": int(args.llm_sample_size),
        "llm_metadata_sample_size": int(args.llm_metadata_sample_size),
        "llm_max_facts_per_doc": int(args.llm_max_facts_per_doc),
        "llm_model": args.llm_model or "",
        "feedback_threshold": float(args.feedback_threshold),
        "feedback_fewshot_count": int(args.feedback_fewshot_count),
        "feedback_fewshot_loaded": len(feedback_fewshots),
        "rule_layer_json": str(rule_layer_path) if isinstance(rule_layer_path, Path) else None,
        "industry_primitives_enabled": bool(industry_primitives_enabled and primitive_registry is not None),
        "graph_context_enabled": bool(graph_context_enabled),
        "shadow_scoring_enabled": bool(shadow_scoring_enabled and primitive_registry is not None),
        "shadow_promotion": shadow_promotion_summary,
        "alias_matcher_enabled": bool(alias_candidate_matchers),
        "alias_candidate_count": len(alias_candidates_map),
        "sentinel_enabled": bool(sentinel_enabled),
        "denoise_hook_enabled": bool(denoise_hook_enabled and callable(denoise_hook)),
        "denoise_hook_script": str(denoise_hook_script) if isinstance(denoise_hook_script, Path) else None,
        "noise_pattern_seed_count": len(noise_pattern_seed),
        "noise_patterns_path": str(noise_patterns_path),
        "input_folders": [str(x) for x in unique_folders],
        "processed_count": len(outputs),
        "ok_count": sum(1 for x in outputs if x.get("status") == "ok"),
        "error_count": sum(1 for x in outputs if x.get("status") != "ok"),
        "llm_fact_reviewed_count": sum(
            1 for x in outputs
            if isinstance(x, dict) and isinstance(x.get("llm_fact_review"), dict) and x["llm_fact_review"].get("sampled")
        ),
        "llm_metadata_reviewed_count": sum(
            1 for x in outputs
            if isinstance(x, dict) and isinstance(x.get("llm_metadata_review"), dict) and x["llm_metadata_review"].get("sampled")
        ),
        "llm_reviewed_count": sum(1 for x in outputs if isinstance(x, dict) and isinstance(x.get("llm_fact_review"), dict) and x["llm_fact_review"].get("sampled")),
        "feedback_case_count": len(feedback_cases_all),
        "feedback_case_written_count": feedback_cases_written_count,
        "feedback_path": str(feedback_path) if feedback_cases_all else None,
        "noise_pattern_suggest_count": len(noise_pattern_rows_all),
        "noise_pattern_written_count": noise_pattern_written_count,
        "shadow_slot_hotspots_run": {k: int(v) for k, v in shadow_slot_counter.most_common(20)},
        "changed_hashes": sorted(set(changed_hashes)),
        "reused_hashes": sorted(set(reused_hashes)),
        "latest_path": str(latest_path),
        "snapshot_path": str(snapshot_path),
        "errors": error_rows,
    }
    manifest_path = manifests_dir / f"run_{run_id}_metadata.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    latest_state = load_state(state_path)
    if not isinstance(latest_state, dict):
        latest_state = {}
    latest_state["metadata"] = metadata_state
    save_state(state_path, latest_state)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(outputs, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved: {out_path}")
    else:
        print(json.dumps(outputs, ensure_ascii=False, indent=2))

    ok_count = sum(1 for x in outputs if x.get("status") == "ok")
    print(f"Saved latest: {latest_path}")
    print(f"Saved manifest: {manifest_path}")
    print(f"Changed hashes: {len(set(changed_hashes))}, Reused hashes: {len(set(reused_hashes))}")
    print(f"Processed: {len(outputs)}, OK: {ok_count}, Errors: {len(outputs) - ok_count}")
    return 0 if len(outputs) == ok_count else 1


if __name__ == "__main__":
    raise SystemExit(main())
