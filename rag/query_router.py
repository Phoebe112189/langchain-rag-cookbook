"""
Query Router

将查询路由逻辑从主 Agent 图中抽离，提供可独立测试的决策层。

v3 升级：支持 CascadingProbeOrchestrator（可选）；
         保留旧 entity_lookup_probe / graph_node_count_probe 路径。
"""
from __future__ import annotations

import concurrent.futures
import calendar
import hashlib
import json
import logging
import os
import re
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

logger = logging.getLogger(__name__)

SUPPORTED_PATHS = ("graph", "vector", "fts5", "hybrid")

ROUTER_TRACE_DEFAULT_PATH = str(
    (Path(__file__).resolve().parents[1] / "artifacts" / "router_trace.jsonl").resolve()
)

DEFAULT_GLOBAL_FORCE_PATTERNS: List[str] = [
    r"2026\s*年\s*(的)?\s*影响",
    r"行业\s*趋势",
    r"竞争\s*格局",
    r"投资\s*机会",
    r"供给\s*短缺",
    r"产能\s*瓶颈",
    r"供应链",
    r"投资\s*逻辑",
    r"市场\s*共识",
    r"观点\s*分歧",
    r"成本\s*效益\s*对比",
]

# Layer2 语义意图到检索权重的先验分布（仅 Canary 使用）
SEMANTIC_INTENT_WEIGHT_PRIORS: Dict[str, Dict[str, float]] = {
    "macro": {"graph": 0.72, "vector": 0.18, "fts5": 0.04, "hybrid": 0.06},
    "single_stock": {"graph": 0.26, "vector": 0.22, "fts5": 0.38, "hybrid": 0.14},
    "event": {"graph": 0.12, "vector": 0.22, "fts5": 0.46, "hybrid": 0.20},
    "compare": {"graph": 0.12, "vector": 0.25, "fts5": 0.15, "hybrid": 0.48},
    "vague": {"graph": 0.08, "vector": 0.42, "fts5": 0.12, "hybrid": 0.38},
    "compound": {"graph": 0.16, "vector": 0.25, "fts5": 0.14, "hybrid": 0.45},
    "doc_parse": {"graph": 0.05, "vector": 0.15, "fts5": 0.70, "hybrid": 0.10},
}


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return str(raw).strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int = 0) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        return int(str(raw).strip())
    except (TypeError, ValueError):
        return default


def _env_str(name: str, default: str = "") -> str:
    raw = os.getenv(name)
    return str(raw).strip() if raw is not None else default


# ---------------------------------------------------------------------------
# 结构化查询（NL→SQL）路由信号
#
# 只做"这句话该不该交给结构化通道"的判定，不生成计划、不碰数据库内容。
# 判定要素：目录别名命中 + 别名对问句的覆盖率 + 是否有取数意图 + 是否叙事型问句。
# 默认关闭（STRUCTURED_ROUTE_ENABLED=0），避免在图节点接好之前改变线上行为。
# ---------------------------------------------------------------------------
STRUCTURED_ROUTE_TARGET = "structured"
STRUCTURED_MIN_ALIAS_COVERAGE = 0.06
STRUCTURED_STRONG_ALIAS_COVERAGE = 0.30

_STRUCTURED_METRIC_INTENT = re.compile(
    r"(多少|几[个只家条项]|合计|总计|平均|最高|最低|最大|最小|"
    r"同比|环比|增速|增长率|趋势|走势|排名|占比|比重|"
    r"分别是|达到|超过|低于|高于|"
    r"\d{4}\s*年|\d+(?:\.\d+)?\s*(?:%|％|亿|万|倍|元))"
)

_STRUCTURED_NARRATIVE = re.compile(
    r"(为什么|为何|怎么看|如何看|怎么理解|分析一下|解读|展望|"
    r"影响|原因|逻辑|会不会|前景|风险|观点|看法|点评)"
)

# 通道当前只支持单标的、单表口径；跨标的对比一律留在文本检索。
_STRUCTURED_COMPARE = re.compile(r"(对比|相比|谁更|哪个更|孰高|孰低|排名第几)")

_STRUCTURED_CATALOG_CACHE: Dict[str, Any] = {"catalog": None, "error": ""}


def _load_structured_catalog() -> Any:
    """惰性加载结构化目录；失败只记一次，不抛出。"""
    cached = _STRUCTURED_CATALOG_CACHE
    if cached["catalog"] is not None or cached["error"]:
        return cached["catalog"]
    try:
        from rag.structured_catalog import StructuredCatalog

        cached["catalog"] = StructuredCatalog.load()
    except Exception as exc:  # noqa: BLE001 —— 目录不可用时不阻断主链路
        cached["error"] = f"{type(exc).__name__}: {exc}"
        logger.warning("[QueryRouter] 结构化目录加载失败，结构化路由停用: %s", cached["error"])
    return cached["catalog"]


def structured_route_signal(query: str) -> Dict[str, Any]:
    """返回结构化路由信号，供 decide() 与离线题集共用。"""
    text = (query or "").strip()
    signal: Dict[str, Any] = {
        "eligible": False,
        "reason": "",
        "aliases": [],
        "metrics": [],
        "blocked": [],
        "coverage": 0.0,
    }
    if not text:
        signal["reason"] = "empty_query"
        return signal

    catalog = _load_structured_catalog()
    if catalog is None:
        signal["reason"] = "catalog_unavailable"
        return signal

    from rag.structured_catalog import normalize as normalize_term

    hits = catalog.scan(text, min_len=2)
    if not hits:
        signal["reason"] = "no_metric_alias"
        return signal

    norm_text = normalize_term(text)
    alias, best_metric = max(hits, key=lambda item: len(item[0]))
    coverage = len(normalize_term(alias)) / max(len(norm_text), 1)

    mapped = [m for _, m in hits if m.queryable]
    blocked = [m for _, m in hits if not m.queryable]
    signal.update(
        {
            "aliases": [a for a, _ in hits],
            "metrics": [m.id for m in mapped],
            "blocked": [m.id for m in blocked],
            "coverage": round(coverage, 4),
            "anchor": best_metric.id,
        }
    )

    if not mapped:
        # 命中但不可查（text_only / absent），交给文本检索，避免多绕一跳再拒答。
        signal["reason"] = "no_mapped_metric"
        return signal

    if _STRUCTURED_COMPARE.search(text):
        signal["reason"] = "comparison_unsupported"
        return signal

    has_numeric_intent = bool(_STRUCTURED_METRIC_INTENT.search(text))

    if _STRUCTURED_NARRATIVE.search(text) and not has_numeric_intent:
        signal["reason"] = "narrative_query"
        return signal

    if coverage < STRUCTURED_MIN_ALIAS_COVERAGE:
        signal["reason"] = "alias_coverage_low"
        return signal

    if not has_numeric_intent and coverage < STRUCTURED_STRONG_ALIAS_COVERAGE:
        signal["reason"] = "weak_metric_signal"
        return signal

    signal["eligible"] = True
    signal["reason"] = "metric_hit"
    return signal


@dataclass
class RouterDecision:
    """查询前置路由决策结果。"""

    # v2 contract
    primary_path: str  # cache | graph | vector | fts5 | hybrid
    candidate_paths: List[Dict[str, Any]]
    weights: Dict[str, float]
    path_params: Dict[str, Dict[str, Any]]
    confidence: float
    fallback_plan: List[str]
    decision_trace: List[str]
    trace_id: str
    mode: str
    probe_signals: Dict[str, Any]
    abstain: bool
    should_retry: bool
    retry_reason: Optional[str]
    shadow_primary_path: Optional[str]

    # compatibility fields
    route_target: str  # cache | global | local
    strategy: str
    clean_query: str
    query_type: str  # cached | global | local
    use_cache: bool = False
    cached_answer: Optional[str] = None
    rewritten_queries: List[str] = field(default_factory=list)
    classification: Dict[str, Any] = field(default_factory=dict)
    fallback_policy: str = "global_to_local"

    # v3 新增（可选）
    execution_plan: List[Dict[str, Any]] = field(default_factory=list)
    cascade_layer_hit: int = 0
    canary_enabled: bool = False
    canary_bucket: str = "control"
    canary_percent: int = 0
    canary_hash_key: str = ""
    # K 值治理：记录路由输出时的 effective_k
    effective_k: Optional[int] = None

    def to_state(self) -> Dict[str, Any]:
        state = {
            "primary_path": self.primary_path,
            "candidate_paths": self.candidate_paths,
            "weights": self.weights,
            "path_params": self.path_params,
            "confidence": self.confidence,
            "fallback_plan": self.fallback_plan,
            "decision_trace": self.decision_trace,
            "trace_id": self.trace_id,
            "router_mode": self.mode,
            "probe_signals": self.probe_signals,
            "abstain": self.abstain,
            "should_retry": self.should_retry,
            "retry_reason": self.retry_reason,
            "shadow_primary_path": self.shadow_primary_path,
            "use_cache": self.use_cache,
            "cached_answer": self.cached_answer,
            "clean_query": self.clean_query,
            "strategy": self.strategy,
            "query_type": self.query_type,
            "classification": self.classification,
            "rewritten_queries": self.rewritten_queries,
            "route_target": self.route_target,
            "fallback_policy": self.fallback_policy,
            # deprecated 但保留兼容
            "router_trace": self.decision_trace,
            # v3
            "execution_plan": self.execution_plan,
            "cascade_layer_hit": self.cascade_layer_hit,
            "canary_enabled": self.canary_enabled,
            "canary_bucket": self.canary_bucket,
            "canary_percent": self.canary_percent,
            "canary_hash_key": self.canary_hash_key,
            "effective_k": self.effective_k,
        }
        return state


@dataclass
class GlobalRouteDecision:
    """Global 检索结果的后置路由决策。"""

    fallback_to_local: bool
    reason: str
    global_report: str = ""
    global_clusters: List[Dict[str, Any]] = field(default_factory=list)
    global_metadata: Dict[str, Any] = field(default_factory=dict)

    def to_state(self) -> Dict[str, Any]:
        return {
            "fallback_to_local": self.fallback_to_local,
            "global_report": self.global_report,
            "global_clusters": self.global_clusters,
            "global_metadata": self.global_metadata,
            "global_router_reason": self.reason,
        }


class QueryRouter:
    """
    Query Router 决策层：
    1. 调用 intent_engine 获取 clean_query / rewrite / cache 信息
    2. 执行 query type 分类（规则优先 + classifier）
    3. 运行 probes（优先 orchestrator，回退旧接口）
    4. 输出统一路由决策，供上层图执行工具调用
    """

    def __init__(
        self,
        intent_engine: Any,
        classifier: Optional[Callable[[str], Dict[str, Any]]] = None,
        global_force_patterns: Optional[Sequence[str]] = None,
        # 旧接口 probe 参数（保留兼容）
        entity_lookup_probe: Optional[Callable[[str], Any]] = None,
        graph_node_count_probe: Optional[Callable[[List[str], int], Any]] = None,
        enable_probes: bool = True,
        probe_timeout_ms: int = 50,
        max_probe_budget_ms: int = 120,
        mode: str = "active",  # active | shadow
        # v3 新增：可选 orchestrator
        probe_orchestrator: Any = None,
        # Canary 配置：默认启用，放量 5%
        canary_enabled: Optional[bool] = None,
        canary_percent: Optional[int] = None,
        canary_salt: Optional[str] = None,
        ambiguous_ticker_validator: Optional[Callable[[str, List[Dict[str, Any]]], Dict[str, Any]]] = None,
        ambiguous_tickers: Optional[Sequence[str]] = None,
        enable_ambiguous_ticker_guard: Optional[bool] = None,
    ) -> None:
        self.intent_engine = intent_engine
        self.classifier = classifier
        self.entity_lookup_probe = entity_lookup_probe
        self.graph_node_count_probe = graph_node_count_probe
        self.enable_probes = enable_probes
        self.probe_timeout_ms = max(10, int(probe_timeout_ms))
        self.max_probe_budget_ms = max(20, int(max_probe_budget_ms))
        self.mode = mode if mode in {"active", "shadow"} else "active"
        self.probe_orchestrator = probe_orchestrator
        # 默认开启 Canary，并放量 5%
        self.canary_enabled = _env_bool("QUERY_ROUTER_CANARY_ENABLED", True) if canary_enabled is None else bool(canary_enabled)
        percent = _env_int("QUERY_ROUTER_CANARY_PERCENT", 5) if canary_percent is None else int(canary_percent)
        self.canary_percent = max(0, min(100, percent))
        self.canary_salt = canary_salt if canary_salt is not None else (
            os.getenv("QUERY_ROUTER_CANARY_SALT", "query-router-canary-v1")
        )
        self.ambiguous_ticker_validator = ambiguous_ticker_validator
        if ambiguous_tickers is None:
            raw = os.getenv("ROUTER_AMBIGUOUS_TICKERS", "")
            self.ambiguous_tickers = {
                x.strip().upper() for x in raw.split(",") if x.strip()
            }
        else:
            self.ambiguous_tickers = {
                str(x).strip().upper() for x in ambiguous_tickers if str(x).strip()
            }
        self.trace_enabled = _env_bool("ROUTER_TRACE_ENABLED", False)
        self.trace_path = os.getenv("ROUTER_TRACE_PATH", ROUTER_TRACE_DEFAULT_PATH)
        if enable_ambiguous_ticker_guard is None:
            self.enable_ambiguous_ticker_guard = _env_bool("ENABLE_AMBIGUOUS_TICKER_GUARD", True)
        else:
            self.enable_ambiguous_ticker_guard = bool(enable_ambiguous_ticker_guard)

        # 共享线程池（旧 probe 路径用）
        self._executor = concurrent.futures.ThreadPoolExecutor(max_workers=2)

        patterns = list(global_force_patterns or DEFAULT_GLOBAL_FORCE_PATTERNS)
        self._global_force_regex = re.compile("|".join(patterns), re.IGNORECASE) if patterns else None
        self._macro_regex = re.compile(r"(宏观|行业|趋势|影响|供应链|共识|分歧|机会|格局)", re.IGNORECASE)
        self._fact_regex = re.compile(r"(营收|评级|目标价|财报|Q[1-4]|季度|多少|参数|EPS|PE)", re.IGNORECASE)
        self._compare_regex = re.compile(r"(对比|比较|差异|vs|versus|相比|跑赢)", re.IGNORECASE)
        self._vague_regex = re.compile(r"(最近|有什么|大事|怎么看|发生了什么)", re.IGNORECASE)
        self._topic_regex = re.compile(r"(整体|行业|板块|主题)", re.IGNORECASE)
        self._market_recency_regex = re.compile(
            r"(最近市场|市场发生了什么|交易台情绪|market sentiment|what's been happening in the market)",
            re.IGNORECASE,
        )
        self._month_only_regex = re.compile(r"(?<!\d)(\d{1,2})\s*月(?!\d)")
        self._month_day_regex = re.compile(r"(?<!\d)(\d{1,2})\s*月\s*(\d{1,2})\s*日?")
        self._english_month_regex = re.compile(
            r"\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b",
            re.IGNORECASE,
        )
        self._english_relative_period_regex = re.compile(
            r"\b(?:early|late)\s+(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b",
            re.IGNORECASE,
        )
        self._quarter_regex = re.compile(
            r"(?:\bQ([1-4])\b|([一二三四1-4])季度|第([一二三四1-4])季度)",
            re.IGNORECASE,
        )
        self._ytd_regex = re.compile(r"\bYTD\b|年初至今|今年以来", re.IGNORECASE)

    def _extract_temporal_signals(self, clean_query: str) -> Dict[str, Any]:
        query = clean_query or ""
        signals: Dict[str, Any] = {}
        current_year = datetime.now().year
        current_month = datetime.now().month
        month_name_map = {
            "january": 1, "jan": 1,
            "february": 2, "feb": 2,
            "march": 3, "mar": 3,
            "april": 4, "apr": 4,
            "may": 5,
            "june": 6, "jun": 6,
            "july": 7, "jul": 7,
            "august": 8, "aug": 8,
            "september": 9, "sep": 9, "sept": 9,
            "october": 10, "oct": 10,
            "november": 11, "nov": 11,
            "december": 12, "dec": 12,
        }

        month_day_matches = self._month_day_regex.findall(query)
        if month_day_matches:
            points: List[Dict[str, int]] = []
            for month_raw, day_raw in month_day_matches[:4]:
                month = int(month_raw)
                day = int(day_raw)
                if 1 <= month <= 12:
                    last_day = calendar.monthrange(current_year, month)[1]
                    if 1 <= day <= last_day:
                        points.append({"year": current_year, "month": month, "day": day})
            if points:
                signals["date_points"] = points

        month_matches = self._month_only_regex.findall(query)
        months = sorted({int(m) for m in month_matches if 1 <= int(m) <= 12}) if month_matches else []

        english_months = []
        for token in self._english_month_regex.findall(query.lower()):
            month_num = month_name_map.get(token.lower())
            if month_num and month_num not in english_months:
                english_months.append(month_num)
        if english_months:
            for month_num in sorted(english_months):
                if month_num not in months:
                    months.append(month_num)
        if months:
            signals["months"] = sorted(months)[:4]

        quarter_matches = self._quarter_regex.findall(query)
        if quarter_matches:
            quarter_to_months = {
                1: [1, 2, 3],
                2: [4, 5, 6],
                3: [7, 8, 9],
                4: [10, 11, 12],
            }
            detected_quarters: List[int] = []
            quarter_months: List[int] = []

            cn_map = {"一": 1, "二": 2, "三": 3, "四": 4}
            for groups in quarter_matches:
                for g in groups:
                    if not g:
                        continue
                    token = str(g).strip()
                    if token.isdigit():
                        q = int(token)
                    else:
                        q = cn_map.get(token)
                    if q and 1 <= q <= 4 and q not in detected_quarters:
                        detected_quarters.append(q)
                        quarter_months.extend(quarter_to_months[q])
            if detected_quarters:
                signals["quarters"] = sorted(detected_quarters)
                merged_months = sorted(set(signals.get("months", []) + quarter_months))
                if merged_months:
                    signals["months"] = merged_months[:6]

        if self._ytd_regex.search(query):
            signals["ytd"] = True
            has_explicit_month_or_day = bool(signals.get("months")) or bool(signals.get("date_points"))
            query_lower = query.lower()
            has_relative_period_anchor = any(
                token in query_lower for token in ("月底", "月末", "月初")
            ) or bool(self._english_relative_period_regex.search(query_lower))
            # YTD 仅在没有显式月份/日期锚点时扩窗，避免覆盖 "1月初 vs 3月底" 等精确时段问题。
            if not has_explicit_month_or_day and not has_relative_period_anchor:
                ytd_months = list(range(1, current_month + 1))
                merged_months = sorted(set(signals.get("months", []) + ytd_months))
                signals["months"] = merged_months[:12]

        if self._compare_regex.search(query) and len(signals.get("months", [])) >= 2:
            signals["has_temporal_comparison"] = True

        query_lower = query.lower()
        if any(token in query_lower for token in ("月底", "月末", "月初")) or self._english_relative_period_regex.search(query_lower):
            signals["relative_period"] = True

        return signals

    def _emit_trace(self, decision: RouterDecision, user_input: str) -> None:
        if not self.trace_enabled:
            return
        try:
            probe_entities = [
                str(item.get("ticker", "")).upper()
                for item in decision.probe_signals.get("entities", [])
                if isinstance(item, dict) and item.get("ticker")
            ]
            probe_entities = [e for e in probe_entities if e]
            payload = {
                "ts": time.time(),
                "trace_id": decision.trace_id,
                "query": user_input,
                "clean_query": decision.clean_query,
                "query_type": decision.query_type,
                "strategy": decision.strategy,
                "primary_path": decision.primary_path,
                "route_target": decision.route_target,
                "confidence": decision.confidence,
                "weights": decision.weights,
                "classification": decision.classification,
                "entities": probe_entities,
                "probe_signals": {
                    "entity_count": len(probe_entities),
                    "graph_node_count": decision.probe_signals.get("graph_node_count"),
                    "entity_density": decision.probe_signals.get("entity_density"),
                },
                "mode": decision.mode,
                "should_retry": decision.should_retry,
                "retry_reason": decision.retry_reason,
                "fallback_plan": decision.fallback_plan,
                "execution_plan": decision.execution_plan,
                "decision_trace": decision.decision_trace,
                "canary_bucket": decision.canary_bucket,
                "canary_percent": decision.canary_percent,
                "canary_hash_key": decision.canary_hash_key,
            }
            trace_path = Path(self.trace_path)
            trace_path.parent.mkdir(parents=True, exist_ok=True)
            with trace_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(payload, ensure_ascii=False) + "\n")
        except Exception as exc:
            logger.warning(f"[QueryRouter] router_trace write failed: {exc}")

    def shutdown(self) -> None:
        """清理共享线程池。"""
        self._executor.shutdown(wait=False)

    # ------------------------------------------------------------------
    # 静态工具方法
    # ------------------------------------------------------------------

    @staticmethod
    def _normalize_weights(
        weights: Dict[str, float],
        trace: Optional[List[str]] = None,
    ) -> Dict[str, float]:
        clipped = {k: max(0.0, float(v)) for k, v in weights.items() if k in SUPPORTED_PATHS}
        for path in SUPPORTED_PATHS:
            clipped.setdefault(path, 0.0)
        total = sum(clipped.values())
        if total <= 0:
            if trace is not None:
                trace.append("warn:uniform_weight_fallback")
            return {"graph": 0.25, "vector": 0.25, "fts5": 0.25, "hybrid": 0.25}
        return {k: round(v / total, 6) for k, v in clipped.items()}

    @staticmethod
    def _rank_paths(weights: Dict[str, float]) -> List[Tuple[str, float]]:
        return sorted(weights.items(), key=lambda x: x[1], reverse=True)

    @staticmethod
    def _map_primary_to_route_target(primary_path: str) -> str:
        if primary_path == "cache":
            return "cache"
        if primary_path == STRUCTURED_ROUTE_TARGET:
            return STRUCTURED_ROUTE_TARGET
        return "global" if primary_path == "graph" else "local"

    @staticmethod
    def _fallback_plan(primary_path: str) -> List[str]:
        plans = {
            "graph": ["hybrid", "vector", "fts5"],
            "hybrid": ["vector", "fts5", "graph"],
            "vector": ["hybrid", "fts5", "graph"],
            "fts5": ["hybrid", "vector", "graph"],
        }
        return plans.get(primary_path, ["hybrid", "vector", "fts5"])

    @staticmethod
    def _extract_keywords_for_fts5(query: str, limit: int = 8) -> str:
        tokens = re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", query or "")
        deduped: List[str] = []
        for token in tokens:
            lowered = token.lower()
            if lowered not in deduped:
                deduped.append(lowered)
            if len(deduped) >= limit:
                break
        return " ".join(deduped)

    @staticmethod
    def _infer_hyperedge_hint(query: str, entities: List[str]) -> Optional[str]:
        q = (query or "").lower()
        if "m7" in q or "magnificent 7" in q or "七巨头" in q:
            return "M7"
        m7_members = {"AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"}
        if len(m7_members.intersection(set(entities))) >= 2:
            return "M7"
        return None

    def _resolve_canary(self, query: str, trace_id: str) -> Tuple[str, str]:
        """
        返回 canary_bucket 与 canary_hash_key。
        使用 query + trace_id 组成 key，确保流量可打标并可复现分桶规则。
        """
        hash_key = f"{(query or '').strip().lower()}|{trace_id}"
        if not self.canary_enabled or self.canary_percent <= 0:
            return "control", hash_key
        digest = hashlib.sha256(f"{self.canary_salt}:{hash_key}".encode("utf-8")).hexdigest()
        bucket_num = int(digest[:8], 16) % 100
        return ("canary" if bucket_num < self.canary_percent else "control"), hash_key

    @staticmethod
    def _intent_weight_prior(intent: str) -> Dict[str, float]:
        prior = SEMANTIC_INTENT_WEIGHT_PRIORS.get(
            str(intent or "").lower(),
            {"graph": 0.25, "vector": 0.25, "fts5": 0.25, "hybrid": 0.25},
        )
        return QueryRouter._normalize_weights(prior)

    def _extract_semantic_prior(
        self,
        probe_signals: Dict[str, Any],
    ) -> Tuple[Optional[Dict[str, float]], float]:
        """
        从 SemanticProbe 输出中提取概率分布先验。
        优先使用 semantic_top_intents（多标签概率），否则回退到 semantic_intent/confidence。
        """
        top_intents = probe_signals.get("semantic_top_intents")
        if isinstance(top_intents, list) and top_intents:
            mixed = {path: 0.0 for path in SUPPORTED_PATHS}
            prob_sum = 0.0
            for item in top_intents:
                if not isinstance(item, (list, tuple)) or len(item) < 2:
                    continue
                intent = str(item[0] or "").lower()
                try:
                    prob = float(item[1] or 0.0)
                except (TypeError, ValueError):
                    prob = 0.0
                if prob <= 0:
                    continue
                prior = self._intent_weight_prior(intent)
                for path in SUPPORTED_PATHS:
                    mixed[path] += prior.get(path, 0.0) * prob
                prob_sum += prob
            if prob_sum > 0:
                normalized = {path: mixed[path] / prob_sum for path in SUPPORTED_PATHS}
                return self._normalize_weights(normalized), min(1.0, prob_sum)

        semantic_intent = str(probe_signals.get("semantic_intent", "unknown") or "unknown").lower()
        try:
            semantic_confidence = float(probe_signals.get("semantic_confidence", 0.0) or 0.0)
        except (TypeError, ValueError):
            semantic_confidence = 0.0
        if semantic_confidence <= 0:
            return None, 0.0
        return self._intent_weight_prior(semantic_intent), max(0.0, min(1.0, semantic_confidence))

    def _merge_semantic_into_base_weights(
        self,
        base_weights: Dict[str, float],
        probe_signals: Dict[str, Any],
        trace: List[str],
    ) -> Dict[str, float]:
        """
        Canary 路径：将 SemanticProbe 概率融合进 base weights。
        """
        semantic_prior, semantic_score = self._extract_semantic_prior(probe_signals)
        if not semantic_prior or semantic_score <= 0:
            trace.append("canary_semantic:no_signal")
            return base_weights

        alpha = min(0.65, max(0.0, semantic_score))
        fused = {}
        for path in SUPPORTED_PATHS:
            base = float(base_weights.get(path, 0.0))
            sem = float(semantic_prior.get(path, 0.0))
            fused[path] = ((1.0 - alpha) * base) + (alpha * sem)
        trace.append(f"canary_semantic:fused:alpha={round(alpha, 4)}")
        return self._normalize_weights(fused, trace)

    # ------------------------------------------------------------------
    # 旧 probe 路径（当 orchestrator 未配置时使用）
    # ------------------------------------------------------------------

    def _run_probe_with_timeout(
        self,
        fn: Callable[..., Any],
        timeout_ms: int,
        *args: Any,
    ) -> Tuple[bool, Any, Optional[str]]:
        future = self._executor.submit(fn, *args)
        try:
            result = future.result(timeout=max(timeout_ms, 10) / 1000.0)
            return True, result, None
        except concurrent.futures.TimeoutError:
            return False, None, "timeout"
        except Exception as exc:
            return False, None, str(exc)

    def _run_probes(self, clean_query: str, trace: List[str]) -> Dict[str, Any]:
        probe_start = time.perf_counter()
        signals: Dict[str, Any] = {
            "entities": [],
            "entity_count": 0,
            "graph_total_count": 0,
            "graph_counts": {},
            "timed_out_probes": [],
            "probe_errors": [],
            "elapsed_ms": 0,
            "budget_exhausted": False,
        }
        if not self.enable_probes:
            return signals

        def _remaining_ms() -> int:
            used = int((time.perf_counter() - probe_start) * 1000)
            return self.max_probe_budget_ms - used

        if self.entity_lookup_probe:
            remaining = _remaining_ms()
            if remaining <= 0:
                signals["budget_exhausted"] = True
            else:
                timeout_ms = min(self.probe_timeout_ms, remaining)
                ok, result, err = self._run_probe_with_timeout(self.entity_lookup_probe, timeout_ms, clean_query)
                if ok:
                    if isinstance(result, dict) and isinstance(result.get("entities"), list):
                        entities = result.get("entities", [])
                    elif isinstance(result, list):
                        entities = result
                    else:
                        entities = []
                    normalized = []
                    for item in entities:
                        if isinstance(item, dict):
                            ticker = str(item.get("ticker", "")).upper().strip()
                            if ticker:
                                normalized.append(item)
                        elif isinstance(item, str):
                            normalized.append({"ticker": item.upper()})
                    signals["entities"] = normalized
                    signals["entity_count"] = len(normalized)
                    trace.append(f"probe.entity_lookup:{len(normalized)}")
                else:
                    if err == "timeout":
                        signals["timed_out_probes"].append("entity_lookup")
                    else:
                        signals["probe_errors"].append(f"entity_lookup:{err}")
                    trace.append("probe.entity_lookup:failed")

        tickers = [
            str(e.get("ticker", "")).upper().strip()
            for e in signals.get("entities", [])
            if isinstance(e, dict) and e.get("ticker")
        ]
        tickers = [t for t in tickers if t]

        if tickers and self.graph_node_count_probe:
            remaining = _remaining_ms()
            if remaining <= 0:
                signals["budget_exhausted"] = True
            else:
                timeout_ms = min(self.probe_timeout_ms, remaining)
                ok, result, err = self._run_probe_with_timeout(
                    self.graph_node_count_probe,
                    timeout_ms,
                    tickers[:5],
                    30,
                )
                if ok:
                    if isinstance(result, dict):
                        total = int(result.get("total_count", 0) or 0)
                        per_ticker = result.get("per_ticker", {}) or {}
                    elif isinstance(result, int):
                        total = result
                        per_ticker = {}
                    else:
                        total = 0
                        per_ticker = {}
                    signals["graph_total_count"] = max(0, total)
                    signals["graph_counts"] = per_ticker
                    trace.append(f"probe.graph_node_count:{signals['graph_total_count']}")
                else:
                    if err == "timeout":
                        signals["timed_out_probes"].append("graph_node_count")
                    else:
                        signals["probe_errors"].append(f"graph_node_count:{err}")
                    trace.append("probe.graph_node_count:failed")

        signals["elapsed_ms"] = int((time.perf_counter() - probe_start) * 1000)
        if signals["elapsed_ms"] >= self.max_probe_budget_ms:
            signals["budget_exhausted"] = True
        return signals

    # ------------------------------------------------------------------
    # 权重与置信度
    # ------------------------------------------------------------------

    def _build_base_weights(self, clean_query: str, classification: Dict[str, Any]) -> Dict[str, float]:
        query_type = classification.get("query_type", "local")
        if query_type == "global":
            weights = {"graph": 0.65, "vector": 0.2, "fts5": 0.05, "hybrid": 0.1}
        else:
            weights = {"graph": 0.22, "vector": 0.35, "fts5": 0.28, "hybrid": 0.15}

        if self._macro_regex.search(clean_query):
            weights["graph"] += 0.08
            weights["hybrid"] += 0.07
            weights["fts5"] -= 0.05

        if self._fact_regex.search(clean_query):
            weights["fts5"] += 0.15
            weights["vector"] += 0.05
            weights["graph"] -= 0.04

        if self._compare_regex.search(clean_query):
            weights["hybrid"] += 0.2
            weights["graph"] -= 0.12
            weights["fts5"] -= 0.05

        if self._topic_regex.search(clean_query):
            weights["vector"] += 0.12
            weights["hybrid"] += 0.05
            weights["graph"] -= 0.07
            weights["fts5"] -= 0.05

        if self._vague_regex.search(clean_query):
            weights["hybrid"] += 0.2
            weights["vector"] -= 0.05
            weights["fts5"] -= 0.05

        return self._normalize_weights(weights)

    def _apply_probe_adjustment(
        self,
        clean_query: str,
        weights: Dict[str, float],
        probe_signals: Dict[str, Any],
        trace: List[str],
        enable_semantic_signal: bool = False,
    ) -> Dict[str, float]:
        adjusted = dict(weights)
        entity_count = int(probe_signals.get("entity_count", 0) or 0)
        graph_total = int(probe_signals.get("graph_total_count", 0) or 0)
        has_probe_failures = bool(probe_signals.get("probe_errors") or probe_signals.get("timed_out_probes"))
        semantic_intent = str(probe_signals.get("semantic_intent", "unknown") or "unknown").lower()
        try:
            semantic_confidence = float(probe_signals.get("semantic_confidence", 0.0) or 0.0)
        except (TypeError, ValueError):
            semantic_confidence = 0.0

        if self._compare_regex.search(clean_query):
            adjusted["hybrid"] += 0.18
            adjusted["graph"] -= 0.12
            adjusted["vector"] += 0.03
            trace.append("probe_adjust:compare_bias_hybrid")

        if entity_count == 1 and graph_total >= 20 and not self._compare_regex.search(clean_query):
            adjusted["graph"] += 0.22
            adjusted["hybrid"] += 0.06
            adjusted["vector"] -= 0.12
            adjusted["fts5"] -= 0.05
            trace.append("probe_adjust:graph_dense_boost")
        elif entity_count >= 2 and self._compare_regex.search(clean_query):
            adjusted["hybrid"] += 0.25
            adjusted["graph"] -= 0.22
            adjusted["vector"] += 0.02
            trace.append("probe_adjust:multi_entity_compare_hybrid")
        elif entity_count > 0 and graph_total >= 20:
            adjusted["graph"] += 0.1
            adjusted["hybrid"] += 0.08
            trace.append("probe_adjust:graph_moderate_boost")
        elif entity_count > 0 and graph_total <= 2:
            adjusted["graph"] -= 0.45
            adjusted["hybrid"] += 0.18
            adjusted["vector"] += 0.14
            adjusted["fts5"] += 0.08
            trace.append("probe_adjust:graph_sparse_penalty")
        elif entity_count == 0 and self._macro_regex.search(clean_query):
            if self._global_force_regex and self._global_force_regex.search(clean_query):
                adjusted["graph"] -= 0.08
                adjusted["hybrid"] += 0.08
                adjusted["vector"] += 0.02
                trace.append("probe_adjust:no_entity_force_global_guard")
            else:
                adjusted["graph"] -= 0.35
                adjusted["hybrid"] += 0.24
                adjusted["vector"] += 0.08
                trace.append("probe_adjust:no_entity_macro_shift")

        # SemanticProbe 信号（仅调整权重，不改变 global/local 主契约）
        if enable_semantic_signal and semantic_confidence >= 0.55:
            if semantic_intent == "macro":
                adjusted["graph"] += 0.12
                adjusted["hybrid"] += 0.04
                adjusted["vector"] -= 0.06
                adjusted["fts5"] -= 0.05
                trace.append("probe_adjust:semantic_macro_boost")
            elif semantic_intent == "single_stock":
                adjusted["graph"] += 0.06
                adjusted["fts5"] += 0.06
                adjusted["hybrid"] -= 0.04
                trace.append("probe_adjust:semantic_stock_focus")
            elif semantic_intent == "event":
                adjusted["fts5"] += 0.12
                adjusted["vector"] += 0.03
                adjusted["graph"] -= 0.08
                trace.append("probe_adjust:semantic_event_fts5")
            elif semantic_intent == "compare":
                adjusted["hybrid"] += 0.1
                adjusted["vector"] += 0.03
                adjusted["graph"] -= 0.08
                trace.append("probe_adjust:semantic_compare_hybrid")
            elif semantic_intent == "vague":
                adjusted["hybrid"] += 0.08
                adjusted["vector"] += 0.05
                adjusted["fts5"] -= 0.04
                trace.append("probe_adjust:semantic_vague_semantic")
            elif semantic_intent == "doc_parse":
                adjusted["fts5"] += 0.1
                adjusted["graph"] -= 0.06
                trace.append("probe_adjust:semantic_doc_parse")
            elif semantic_intent == "compound":
                adjusted["hybrid"] += 0.1
                adjusted["vector"] += 0.05
                adjusted["graph"] -= 0.08
                adjusted["fts5"] -= 0.05
                trace.append("probe_adjust:semantic_compound_mix")

        if has_probe_failures:
            adjusted["hybrid"] += 0.05
            adjusted["graph"] -= 0.04
            trace.append("probe_adjust:failure_guard")

        return self._normalize_weights(adjusted, trace)

    @staticmethod
    def _build_candidate_paths(weights: Dict[str, float]) -> List[Dict[str, Any]]:
        ranked = QueryRouter._rank_paths(weights)
        return [{"path": p, "weight": round(w, 6)} for p, w in ranked]

    def _apply_ambiguous_ticker_guard(
        self,
        clean_query: str,
        probe_signals: Dict[str, Any],
        trace: List[str],
    ) -> Dict[str, Any]:
        """
        For ambiguous tickers (e.g. ON/IT/ALL), run one LLM confirmation pass
        to decide whether mentions refer to listed companies or plain language.
        """
        if not self.enable_ambiguous_ticker_guard:
            return probe_signals
        if not self.ambiguous_tickers:
            return probe_signals
        if not self.ambiguous_ticker_validator:
            return probe_signals

        entities = probe_signals.get("entities", [])
        if not isinstance(entities, list) or not entities:
            return probe_signals

        ambiguous_entities: List[Dict[str, Any]] = []
        passthrough_entities: List[Dict[str, Any]] = []
        for item in entities:
            if not isinstance(item, dict):
                continue
            ticker = str(item.get("ticker", "")).upper().strip()
            if ticker and ticker in self.ambiguous_tickers:
                ambiguous_entities.append(item)
            else:
                passthrough_entities.append(item)

        if not ambiguous_entities:
            return probe_signals

        try:
            confirmation = self.ambiguous_ticker_validator(clean_query, ambiguous_entities) or {}
            allowed = {
                str(t).upper().strip()
                for t in (confirmation.get("confirmed_tickers") or [])
                if str(t).strip()
            }
            filtered_ambiguous = [
                e for e in ambiguous_entities
                if str(e.get("ticker", "")).upper().strip() in allowed
            ]
            blocked = [
                str(e.get("ticker", "")).upper().strip()
                for e in ambiguous_entities
                if str(e.get("ticker", "")).upper().strip() not in allowed
            ]

            new_entities = passthrough_entities + filtered_ambiguous
            new_signals = dict(probe_signals)
            new_signals["entities"] = new_entities
            new_signals["entity_count"] = len(new_entities)

            graph_counts = new_signals.get("graph_counts", {})
            if isinstance(graph_counts, dict):
                kept = {
                    str(k).upper().strip()
                    for k in [
                        str(e.get("ticker", "")).upper().strip()
                        for e in new_entities if isinstance(e, dict)
                    ]
                    if k
                }
                filtered_counts = {
                    str(k): int(v)
                    for k, v in graph_counts.items()
                    if str(k).upper().strip() in kept
                }
                new_signals["graph_counts"] = filtered_counts
                new_signals["graph_total_count"] = sum(filtered_counts.values())

            new_signals["ambiguous_ticker_guard"] = {
                "triggered": True,
                "candidates": [str(e.get("ticker", "")).upper().strip() for e in ambiguous_entities],
                "confirmed_tickers": sorted(list(allowed)),
                "blocked_tickers": blocked,
                "reasoning": confirmation.get("reasoning", ""),
            }
            trace.append(
                "ambiguous_guard:"
                f"candidates={len(ambiguous_entities)};"
                f"confirmed={len(filtered_ambiguous)};"
                f"blocked={len(blocked)}"
            )
            return new_signals
        except Exception as exc:
            trace.append(f"ambiguous_guard:failed:{exc}")
            logger.warning(f"[QueryRouter] ambiguous ticker guard failed, keep original entities: {exc}")
            return probe_signals

    def _compute_confidence(
        self,
        classification: Dict[str, Any],
        weights: Dict[str, float],
        probe_signals: Dict[str, Any],
    ) -> float:
        base = float(classification.get("confidence", 0.5) or 0.5)
        ranked = self._rank_paths(weights)
        top = ranked[0][1] if ranked else 0.0
        second = ranked[1][1] if len(ranked) > 1 else 0.0
        margin = max(0.0, top - second)
        probe_bonus = 0.08 if not probe_signals.get("probe_errors") else -0.08
        timeout_penalty = -0.07 if probe_signals.get("timed_out_probes") else 0.0
        confidence = (0.55 * base) + (0.45 * min(1.0, margin * 2.5)) + probe_bonus + timeout_penalty
        return max(0.0, min(1.0, round(confidence, 4)))

    # ------------------------------------------------------------------
    # 分类
    # ------------------------------------------------------------------

    def classify_query(self, query: str) -> Dict[str, Any]:
        normalized_query = (query or "").strip()
        if not normalized_query:
            return {
                "query_type": "local",
                "reasoning": "空查询默认 local",
                "confidence": 1.0,
            }

        if self._global_force_regex and self._global_force_regex.search(normalized_query):
            return {
                "query_type": "global",
                "reasoning": "命中强制 global 关键词",
                "confidence": 1.0,
            }

        if not self.classifier:
            return {
                "query_type": "local",
                "reasoning": "未配置 classifier，默认 local",
                "confidence": 0.5,
            }

        try:
            raw_result = self.classifier(normalized_query) or {}
            query_type = str(raw_result.get("query_type", "local")).strip().lower()
            if query_type not in {"global", "local"}:
                query_type = "local"
            return {
                "query_type": query_type,
                "reasoning": raw_result.get("reasoning", "classifier 未提供理由"),
                "confidence": raw_result.get("confidence", 0.5),
            }
        except Exception as exc:
            logger.error(f"[QueryRouter] classifier 执行失败，降级 local: {exc}")
            return {
                "query_type": "local",
                "reasoning": f"classifier 失败，默认 local: {exc}",
                "confidence": 0.5,
            }

    # ------------------------------------------------------------------
    # 主决策
    # ------------------------------------------------------------------

    def decide(
        self,
        user_input: str,
        chat_history: Optional[List[Any]] = None,
        enable_memory: bool = True,
        enable_rerank: bool = True,
    ) -> RouterDecision:
        query = (user_input or "").strip()
        trace: List[str] = []
        trace_id = f"qr-{uuid.uuid4().hex[:12]}"
        canary_bucket, canary_hash_key = self._resolve_canary(query, trace_id)
        trace.append(f"canary:{canary_bucket}:{self.canary_percent}")

        if not query:
            trace.append("empty_input_default_hybrid")
            weights = {"graph": 0.1, "vector": 0.3, "fts5": 0.2, "hybrid": 0.4}
            decision = RouterDecision(
                primary_path="hybrid",
                candidate_paths=self._build_candidate_paths(weights),
                weights=weights,
                path_params={},
                confidence=1.0,
                fallback_plan=["vector", "fts5", "graph"],
                decision_trace=trace,
                trace_id=trace_id,
                mode=self.mode,
                probe_signals={},
                abstain=False,
                should_retry=False,
                retry_reason=None,
                shadow_primary_path=None,
                route_target="local",
                strategy="empty_query",
                clean_query="",
                query_type="local",
                rewritten_queries=[],
                classification={"query_type": "local", "reasoning": "空查询", "confidence": 1.0},
                canary_enabled=self.canary_enabled,
                canary_bucket=canary_bucket,
                canary_percent=self.canary_percent,
                canary_hash_key=canary_hash_key,
            )
            self._emit_trace(decision, query)
            return decision

        trace.append("intent_engine.process_query")
        try:
            intent_result = self.intent_engine.process_query(
                user_input=query,
                chat_history=chat_history or [],
                enable_memory=enable_memory,
                enable_rerank=enable_rerank,
            )
        except Exception as exc:
            logger.error(f"[QueryRouter] intent_engine 失败，回退 identity: {exc}")
            intent_result = {
                "use_cache": False,
                "clean_query": query,
                "rewritten_queries": [query],
                "strategy": "identity_fallback",
            }
            trace.append("intent_engine.failed")

        clean_query = (intent_result.get("clean_query") or query).strip()

        if intent_result.get("use_cache") and intent_result.get("cached_answer"):
            trace.append("cache_hit")
            decision = RouterDecision(
                primary_path="cache",
                candidate_paths=[],
                weights={},
                path_params={},
                confidence=1.0,
                fallback_plan=[],
                decision_trace=trace,
                trace_id=trace_id,
                mode=self.mode,
                probe_signals={},
                abstain=False,
                should_retry=False,
                retry_reason=None,
                shadow_primary_path=None,
                route_target="cache",
                strategy="cached",
                clean_query=clean_query,
                query_type="cached",
                use_cache=True,
                cached_answer=intent_result.get("cached_answer"),
                rewritten_queries=[clean_query],
                classification={
                    "query_type": "cached",
                    "reasoning": "intent engine 命中缓存",
                    "confidence": 1.0,
                },
                canary_enabled=self.canary_enabled,
                canary_bucket=canary_bucket,
                canary_percent=self.canary_percent,
                canary_hash_key=canary_hash_key,
            )
            self._emit_trace(decision, query)
            return decision

        trace.append("classify_query")
        classification = self.classify_query(clean_query)

        # ---- 结构化查询（NL→SQL）：命中目录指标且带取数意图时直接分流 ----
        if _env_bool("STRUCTURED_ROUTE_ENABLED", False):
            structured_signal = structured_route_signal(clean_query)
            if structured_signal.get("eligible"):
                trace.append(
                    "structured_signal:"
                    + json.dumps(
                        {
                            "metrics": structured_signal.get("metrics"),
                            "blocked": structured_signal.get("blocked"),
                            "coverage": structured_signal.get("coverage"),
                        },
                        ensure_ascii=False,
                    )
                )
                has_mapped = bool(structured_signal.get("metrics"))
                trace.append(f"route:{STRUCTURED_ROUTE_TARGET}/structured")
                decision = RouterDecision(
                    primary_path=STRUCTURED_ROUTE_TARGET,
                    candidate_paths=[],
                    weights={},
                    path_params={
                        "structured": {
                            "metrics": structured_signal.get("metrics", []),
                            "blocked": structured_signal.get("blocked", []),
                            "aliases": structured_signal.get("aliases", []),
                            "coverage": structured_signal.get("coverage", 0.0),
                        }
                    },
                    confidence=0.92 if has_mapped else 0.6,
                    fallback_plan=["hybrid", "vector", "fts5"],
                    decision_trace=trace,
                    trace_id=trace_id,
                    mode=self.mode,
                    probe_signals={"structured": structured_signal},
                    abstain=False,
                    should_retry=False,
                    retry_reason=None,
                    shadow_primary_path=None,
                    route_target=STRUCTURED_ROUTE_TARGET,
                    strategy="structured_routed",
                    clean_query=clean_query,
                    query_type="structured",
                    rewritten_queries=[clean_query],
                    classification=classification,
                    fallback_policy="structured -> hybrid -> vector -> fts5",
                    canary_enabled=self.canary_enabled,
                    canary_bucket=canary_bucket,
                    canary_percent=self.canary_percent,
                    canary_hash_key=canary_hash_key,
                )
                self._emit_trace(decision, query)
                return decision

        # ---- Probe 阶段：优先 orchestrator，回退旧接口 ----
        execution_plan: List[Dict[str, Any]] = []
        cascade_layer_hit: int = 0

        if self.probe_orchestrator is not None:
            trace.append("run_cascading_probes")
            cascade_result = self.probe_orchestrator.run(clean_query, trace)
            probe_signals = cascade_result.to_legacy_signals()
            cascade_layer_hit = cascade_result.cascade_layer_hit
            # 提取 execution_plan（仅落 state，不驱动图执行）
            if cascade_result.cognitive and cascade_result.cognitive.is_compound:
                execution_plan = [
                    {"path": s.path, "query_rewrite": s.query_rewrite, "params": s.params}
                    for s in cascade_result.cognitive.execution_plan
                ]
        else:
            trace.append("run_probes")
            probe_signals = self._run_probes(clean_query, trace)

        # Optional guard: re-confirm ambiguous ticker mentions via LLM.
        probe_signals = self._apply_ambiguous_ticker_guard(clean_query, probe_signals, trace)
        temporal_signals = self._extract_temporal_signals(clean_query)
        if temporal_signals:
            probe_signals["temporal_signals"] = temporal_signals
            trace.append(f"temporal_signals:{json.dumps(temporal_signals, ensure_ascii=False)}")
        if self._market_recency_regex.search(clean_query):
            probe_signals["market_recency_query"] = True
            probe_signals["recent_days_hint"] = 7
            probe_signals["desired_doc_types"] = ["trading_desk", "tmtb_wrap", "flow_show"]
            trace.append("market_recency_query:true")

        trace.append("weight_fusion")
        base_weights = self._build_base_weights(clean_query, classification)
        use_semantic_signal = canary_bucket == "canary"
        if use_semantic_signal:
            base_weights = self._merge_semantic_into_base_weights(base_weights, probe_signals, trace)
        else:
            trace.append("canary_semantic:control_skip")
        final_weights = self._apply_probe_adjustment(
            clean_query,
            base_weights,
            probe_signals,
            trace,
            enable_semantic_signal=use_semantic_signal,
        )
        ranked = self._rank_paths(final_weights)
        model_primary = ranked[0][0] if ranked else "hybrid"

        effective_primary = model_primary
        shadow_primary_path: Optional[str] = None
        if self.mode == "shadow":
            shadow_primary_path = model_primary
            if classification.get("query_type") == "global":
                effective_primary = "graph"
            else:
                effective_primary = "hybrid"
            trace.append(f"shadow_mode_override:{effective_primary}")

        confidence = self._compute_confidence(classification, final_weights, probe_signals)
        fallback_plan = self._fallback_plan(model_primary)
        should_retry = confidence < 0.55
        abstain = confidence < 0.35
        retry_reason = None
        if should_retry:
            retry_reason = "router_confidence_low"
            trace.append("confidence_low_retry")

        entities = [
            str(item.get("ticker", "")).upper()
            for item in probe_signals.get("entities", [])
            if isinstance(item, dict) and item.get("ticker")
        ]
        entities = [e for e in entities if e]

        # Optional: query expansion (rule-based, no LLM)
        if _env_bool("QUERY_EXPANSION_ENABLED", False):
            try:
                from rag.query_expansion import expand_query
                max_variants = _env_int("QUERY_EXPANSION_MAX", 5)
                expanded = expand_query(clean_query, entities, max_variants=max_variants)
                if expanded:
                    rewritten_queries = intent_result.get("rewritten_queries") or [clean_query]
                    rewritten_queries = [q for q in rewritten_queries if q]
                    for q in expanded:
                        if q not in rewritten_queries:
                            rewritten_queries.append(q)
                    trace.append(f"query_expansion:{len(expanded)}")
                else:
                    rewritten_queries = intent_result.get("rewritten_queries") or [clean_query]
            except Exception as exc:
                trace.append(f"query_expansion_failed:{exc}")
                rewritten_queries = intent_result.get("rewritten_queries") or [clean_query]
        else:
            rewritten_queries = intent_result.get("rewritten_queries") or [clean_query]

        fts5_rewrite = self._extract_keywords_for_fts5(clean_query)
        path_params = {
            "graph": {
                "max_hop": 3 if self._compare_regex.search(clean_query) else 2,
                "entity_filter": entities[:5],
                "time_window_days": 30,
            },
            "vector": {
                "top_k": 10,
                "time_filter": "30d",
            },
            "fts5": {
                "query_rewrite": fts5_rewrite,
            },
            "hybrid": {
                "weights": {
                    "vector": round(final_weights.get("vector", 0.0), 4),
                    "fts5": round(final_weights.get("fts5", 0.0), 4),
                    "graph": round(final_weights.get("graph", 0.0), 4),
                },
            },
        }
        if temporal_signals:
            path_params["graph"]["temporal_signals"] = temporal_signals
            path_params["vector"]["temporal_signals"] = temporal_signals
            path_params["hybrid"]["temporal_signals"] = temporal_signals
        if probe_signals.get("market_recency_query"):
            recency_hint = {
                "market_recency_query": True,
                "recent_days_hint": int(probe_signals.get("recent_days_hint", 7) or 7),
                "desired_doc_types": probe_signals.get("desired_doc_types", ["trading_desk", "tmtb_wrap", "flow_show"]),
            }
            path_params["vector"]["recency_signals"] = recency_hint
            path_params["hybrid"]["recency_signals"] = recency_hint
            path_params["graph"]["recency_signals"] = recency_hint
        hyperedge_hint = self._infer_hyperedge_hint(clean_query, entities)
        if hyperedge_hint:
            path_params["graph"]["hyperedge_hint"] = hyperedge_hint
            path_params["hybrid"]["hyperedge_hint"] = hyperedge_hint

        route_target = self._map_primary_to_route_target(effective_primary)
        if route_target == "global":
            query_type = "global"
        elif route_target == STRUCTURED_ROUTE_TARGET:
            query_type = STRUCTURED_ROUTE_TARGET
        else:
            query_type = "local"
        if effective_primary == "fts5" and fts5_rewrite and fts5_rewrite not in rewritten_queries:
            rewritten_queries = [fts5_rewrite] + rewritten_queries

        if route_target == "global":
            strategy = "global_search"
        else:
            strategy = f"{effective_primary}_routed"
            if strategy == "hybrid_routed":
                strategy = intent_result.get("strategy", strategy)

        fallback_policy = " -> ".join([effective_primary] + fallback_plan)
        trace.append(f"route:{route_target}/{effective_primary}")
        decision = RouterDecision(
            primary_path=effective_primary,
            candidate_paths=self._build_candidate_paths(final_weights),
            weights=final_weights,
            path_params=path_params,
            confidence=confidence,
            fallback_plan=fallback_plan,
            decision_trace=trace,
            trace_id=trace_id,
            mode=self.mode,
            probe_signals=probe_signals,
            abstain=abstain,
            should_retry=should_retry,
            retry_reason=retry_reason,
            shadow_primary_path=shadow_primary_path,
            route_target=route_target,
            strategy=strategy,
            clean_query=clean_query,
            query_type=query_type,
            rewritten_queries=rewritten_queries,
            classification=classification,
            fallback_policy=fallback_policy,
            execution_plan=execution_plan,
            cascade_layer_hit=cascade_layer_hit,
            canary_enabled=self.canary_enabled,
            canary_bucket=canary_bucket,
            canary_percent=self.canary_percent,
            canary_hash_key=canary_hash_key,
            effective_k=(path_params.get(effective_primary, {}) or {}).get("top_k")
                if isinstance(path_params, dict) else None,
        )
        self._emit_trace(decision, query)
        return decision

    # ------------------------------------------------------------------
    # self-reflection
    # ------------------------------------------------------------------

    def evaluate_retrieval_feedback(
        self,
        primary_path: str,
        retrieved_doc_count: int,
        has_structured_facts: bool = False,
    ) -> Dict[str, Any]:
        """
        可选的 self-reflection 钩子：
        根据首轮检索反馈给出是否建议重路由。
        """
        if retrieved_doc_count <= 0:
            fallback_plan = self._fallback_plan(primary_path)
            return {
                "retry_recommended": True,
                "reason": "empty_retrieval",
                "next_path": fallback_plan[0] if fallback_plan else "hybrid",
            }
        if retrieved_doc_count <= 2 and not has_structured_facts:
            fallback_plan = self._fallback_plan(primary_path)
            return {
                "retry_recommended": True,
                "reason": "low_retrieval_coverage",
                "next_path": fallback_plan[0] if fallback_plan else "hybrid",
            }
        return {
            "retry_recommended": False,
            "reason": "sufficient_retrieval",
            "next_path": None,
        }

    # ------------------------------------------------------------------
    # Global tool 后置决策
    # ------------------------------------------------------------------

    def decide_after_global_tool(self, tool_output: str) -> GlobalRouteDecision:
        """
        判定 global_search 工具输出是否应降级到 local 检索。
        """
        try:
            parsed = json.loads(tool_output or "{}")
        except json.JSONDecodeError:
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason="global_search 返回非 JSON，触发降级",
            )

        if not isinstance(parsed, dict):
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason="global_search 返回格式异常，触发降级",
            )

        if parsed.get("error") or parsed.get("fallback"):
            reason = parsed.get("error") or parsed.get("fallback") or "global_search 结果要求降级"
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason=str(reason),
            )

        metadata = parsed.get("metadata", {}) or {}
        cluster_count = metadata.get("cluster_count")
        if isinstance(cluster_count, int) and cluster_count <= 0:
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason="cluster_count=0，触发降级",
            )
        if not parsed.get("clusters"):
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason="clusters为空，触发降级",
            )
        if not parsed.get("report"):
            return GlobalRouteDecision(
                fallback_to_local=True,
                reason="report为空，触发降级",
            )

        return GlobalRouteDecision(
            fallback_to_local=False,
            reason="global_search 成功",
            global_report=parsed.get("report", ""),
            global_clusters=parsed.get("clusters", []) or [],
            global_metadata=metadata,
        )


__all__ = [
    "DEFAULT_GLOBAL_FORCE_PATTERNS",
    "GlobalRouteDecision",
    "QueryRouter",
    "RouterDecision",
]
