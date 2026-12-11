"""NL → QueryPlan 规划器（P1-1）。

两条通道，共用同一套校验与执行：

  RulePlanner  确定性规则。离线、可复现，作为兜底与回归基线。
  LLMPlanner   把命中指标与候选表 DDL 塞进提示词，让模型填 QueryPlan JSON；
               校验失败把错误回喂重试（≤2 次），仍失败就回落检索。

共同约束（不放松）：
  - 只允许 catalog 里的表和真实存在的列
  - 指标不在 catalog（text_only / absent / 未命中）一律拒答，不猜列名
  - 口径必须显式：market_trade_daily 不给 variant 就拒，不替用户默认（除非 catalog 有 default_variant 且用户未提歧义）
  - 生成的 SQL 仍要过 SqlExecutor 的三道 AST 门

用法：
  python -m rag.nlq_planner --question "行业市值最高的五个行业"
  python -m rag.nlq_planner --question "..." --planner llm --json
  python -m rag.nlq_planner --eval eval/structured_sql_golden_set_v1.json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import unicodedata
from dataclasses import asdict, dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any, Optional

ROOT = Path(__file__).resolve().parent.parent

from rag.entity_linker import EntityLinker  # noqa: E402
from rag.sql_executor import SqlExecutor, SqlRejected  # noqa: E402
from rag.structured_catalog import Metric, StructuredCatalog  # noqa: E402
from rag.structured_query import (  # noqa: E402
    ALLOWED_SHAPES,
    PlanError,
    QueryPlan,
    run_plan,
    validate,
)

MAX_LIMIT = 200
DEFAULT_TOP_N = 5

ENTITY_TABLES: dict[str, list[str]] = {
    "etf": ["etf_snapshot_daily", "etf_momentum_factor_daily"],
    "行业": ["industry_valuation_l4", "industry_trade_l4_daily", "industry_heat_factor_daily"],
    "公司": ["company_valuation_snapshot"],
    "市场": ["market_trade_daily", "market_valuation_daily"],
}

ENTITY_WORDS: dict[str, tuple[str, ...]] = {
    "etf": ("etf", "基金"),
    "行业": ("行业", "板块"),
    "公司": ("公司", "个股", "上市公司"),
    "市场": ("全市场", "大盘", "市场"),
}

# 维度词 -> 可拼接的前缀（用于「行业 + 市值」这类维度前缀回查）
DIM_PREFIXES: dict[str, tuple[str, ...]] = {
    "行业": ("行业", "板块"),
    "公司": ("公司",),
    "etf": ("etf", "基金"),
}

_COUNT_RE = re.compile(r"多少(?:只|个|家|名|位|项|条)|几(?:只|个|家)|数量|总数|一共|有多少")
_SUM_RE = re.compile(r"合计|总计|总和|加起来|汇总")
_AVG_RE = re.compile(r"平均|均值")

# 模型有时直接把符号当操作符（">"，">="），统一映射回枚举
OP_ALIASES = {
    ">": "gt", ">=": "gte", "<": "lt", "<=": "lte",
    "=": "eq", "==": "eq", "!=": "ne", "<>": "ne",
}
_SERIES_RE = re.compile(r"走势|趋势|每日|逐日|变化|序列|近\d+[日天]|\d+月\d+日到\d+月\d+日")
_DESC_RE = re.compile(r"最高|最大|最多|最强|最热|最贵|前列|排名前|top")
_ASC_RE = re.compile(r"最低|最小|最少|最弱|最差|最便宜|垫底")
_LATEST_RE = re.compile(r"最新|当前|现在|当日|当天|今天")
_TOP_N_RE = re.compile(r"(?:前|top)(\d+)|(\d+)(?:个|只|家|名|大|位)")
_DATE_RE = re.compile(r"(\d{1,2})月(\d{1,2})日")
_VARIANT_IFIND_RE = re.compile(r"同花顺|ifind|iflnd|iwind")
_VARIANT_EXCHANGE_RE = re.compile(r"交易所|exchange|纽交所|纳斯达克")
_VARIANT_AMBIGUOUS_RE = re.compile(r"不分口径|混合口径|所有口径|各口径|口径不分|不区分口径")
_BULK_RE = re.compile(r"整[个张]?.{0,6}表|全表|全量|所有记录|全部拉出|导出")

CN_DIGITS = {"一": "1", "二": "2", "两": "2", "三": "3", "四": "4", "五": "5",
             "六": "6", "七": "7", "八": "8", "九": "9", "十": "10"}


def normalize_text(text: str) -> str:
    """统一大小写、全半角、空白与中文数字，便于匹配别名。"""
    t = unicodedata.normalize("NFKC", str(text)).lower()
    t = re.sub(r"[\s，。？！、；：\"'“”‘’（）()《》<>\-_/\\|]+", "", t)
    t = re.sub(r"([一二两三四五六七八九十])(?=[日个只家名位大强])",
               lambda m: CN_DIGITS[m.group(1)], t)
    return t


def _linker_type(table: str) -> str:
    """表 → 实体链接器用的类型（company / etf / industry）。"""
    if table.startswith("etf"):
        return "etf"
    if table.startswith("industry"):
        return "industry"
    if table.startswith(("company", "solvency", "quality")):
        return "company"
    return ""


def _table_entity(table: str) -> str:
    if table.startswith("etf"):
        return "etf"
    if table.startswith("industry"):
        return "行业"
    if table.startswith("company") or table.startswith("solvency") or table.startswith("quality"):
        return "公司"
    if table.startswith("market"):
        return "市场"
    return ""


def _coverage(sentence: str, alias: str) -> float:
    """别名的字有多少比例按顺序出现在句子里。"""
    if not alias:
        return 0.0
    matcher = SequenceMatcher(None, sentence, alias, autojunk=False)
    covered = sum(block.size for block in matcher.get_matching_blocks())
    return covered / len(alias)


def _match_score(sentence: str, alias: str) -> float:
    """覆盖度 × 长度权重。长别名更具体，同等覆盖度下优先。"""
    coverage = _coverage(sentence, alias)
    weight = 1.0 + min(0.5, len(alias) / 20.0)
    return coverage * weight


class MetricMatcher:
    """把自然语言问题落到一个可查指标上。

    先走 catalog.scan 的精确别名（高精度），再用 difflib 的覆盖度兜住语序变化
    （"ETF 五日涨幅" vs "ETF近5日涨幅"）。两者都不够就返回 None，交给拒答路径。
    """

    MIN_SCORE = 0.55
    MIN_COVERAGE = 0.6

    def __init__(self, catalog: StructuredCatalog) -> None:
        self.catalog = catalog
        self.metrics: list[Metric] = [m for m in catalog.metrics if m.state == "mapped"]
        self._aliases: list[tuple[str, Metric]] = []
        for metric in self.metrics:
            for alias in [metric.zh, *metric.synonyms]:
                norm = normalize_text(alias)
                if len(norm) >= 2:
                    self._aliases.append((norm, metric))

    def entities(self, question: str) -> list[str]:
        q = normalize_text(question)
        return [key for key, words in ENTITY_WORDS.items() if any(w in q for w in words)]

    def candidates(self, question: str, k: int = 5) -> list[tuple[float, Metric, str]]:
        q = normalize_text(question)
        scores: dict[str, tuple[float, Metric, str]] = {}
        for alias, metric in self._aliases:
            if alias in q:
                score = _match_score(q, alias)
            else:
                if _coverage(q, alias) < self.MIN_COVERAGE:
                    continue
                score = _match_score(q, alias)
                if score < self.MIN_SCORE:
                    continue
            current = scores.get(metric.id)
            if current is None or score > current[0]:
                scores[metric.id] = (score, metric, alias)

        ents = set(self.entities(question))

        # 维度前缀扩展：「行业 + 市值」这类问法里，通用词只在公司表命中，
        # 但目录里本来就有「行业市值」这条指标。按 zh/别名做一次前缀拼接回查，
        # 不硬编码表名，也不给通用词加会污染别处的裸别名。
        for dim, prefixes in DIM_PREFIXES.items():
            if dim not in ents:
                continue
            for prefix in prefixes:
                if prefix not in q:
                    continue
                for score, metric, alias in list(scores.values()):
                    if _table_entity(metric.table) == dim:
                        continue
                    for token in (alias, metric.zh):
                        wanted = normalize_text(prefix + token)
                        for cand_metric in self.catalog.metrics:
                            if cand_metric.state != "mapped" or _table_entity(cand_metric.table) != dim:
                                continue
                            names = [normalize_text(cand_metric.zh)] + [
                                normalize_text(x) for x in cand_metric.synonyms
                            ]
                            if wanted in names:
                                key = cand_metric.id
                                if key not in scores or scores[key][0] < score:
                                    scores[key] = (score, cand_metric, wanted)

        boosted: list[tuple[float, Metric, str]] = []
        for score, metric, alias in scores.values():
            if _table_entity(metric.table) in ents:
                score += 0.15
            boosted.append((score, metric, alias))
        boosted.sort(key=lambda x: (-x[0], x[1].id))
        return boosted[:k]

    def best(self, question: str) -> tuple[Optional[Metric], float, str]:
        cands = self.candidates(question, k=1)
        if not cands:
            return None, 0.0, ""
        score, metric, alias = cands[0]
        return metric, score, alias

    def blocked_metrics(self, question: str, strong_only: bool = False) -> list[Metric]:
        """text_only / absent 指标命中。

        strong_only=True 时只认 ≥3 字的整词命中（毛利率、营业收入…），
        用于在规划前就拦掉"根本没有这一列"的问题，避免它被别的指标顶替掉。
        """
        q = normalize_text(question)
        out = []
        for metric in self.catalog.metrics:
            if metric.state == "mapped":
                continue
            for alias in [metric.zh, *metric.synonyms]:
                norm = normalize_text(alias)
                if len(norm) < 2:
                    continue
                if norm in q:
                    if strong_only and len(norm) < 3:
                        continue
                    out.append(metric)
                    break
                if not strong_only and _coverage(q, norm) >= 0.7:
                    out.append(metric)
                    break
        return out


def _time_column(catalog: StructuredCatalog, table: str) -> Optional[str]:
    spec = catalog.tables.get(table)
    if spec and spec.time_column:
        return spec.time_column
    for name in ("trade_date", "snapshot_date", "as_of_date", "date"):
        if name in (catalog.db_columns.get(table) or []):
            return name
    return None


def _dimension(catalog: StructuredCatalog, table: str) -> Optional[str]:
    cols = catalog.db_columns.get(table) or []
    for name in ("industry_name", "ticker"):
        if name in cols:
            return name
    return None


def _label_column(catalog: StructuredCatalog, table: str) -> Optional[str]:
    cols = catalog.db_columns.get(table) or []
    for name in ("security_name", "industry_name", "name"):
        if name in cols:
            return name
    return None


@dataclass
class Answer:
    status: str  # ok | refused | fallback | error
    question: str
    planner: str = ""
    reason: str = ""
    metric: str = ""
    table: str = ""
    unit: str = ""
    as_of: str = ""
    plan: Optional[dict[str, Any]] = None
    sql: str = ""
    params: list[Any] = field(default_factory=list)
    rows: list[dict[str, Any]] = field(default_factory=list)
    row_count: int = 0
    answer_text: str = ""
    attempts: int = 0
    latency_ms: float = 0.0
    caveats: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------- rule planner
class RulePlanner:
    """确定性规划：意图词 + 指标匹配 + catalog 元数据拼 QueryPlan。"""

    name = "rules"

    def __init__(
        self,
        catalog: StructuredCatalog,
        matcher: Optional[MetricMatcher] = None,
        executor: Optional[SqlExecutor] = None,
        linker: Optional[EntityLinker] = None,
    ) -> None:
        self.catalog = catalog
        self.matcher = matcher or MetricMatcher(catalog)
        self.executor = executor
        self.linker = linker or EntityLinker()
        self._null_cache: dict[tuple[str, str], bool] = {}

    # -- 意图
    def _intent(self, question: str) -> dict[str, Any]:
        q = normalize_text(question)
        intent: dict[str, Any] = {"kind": "lookup", "direction": "desc", "limit": DEFAULT_TOP_N}
        if _AVG_RE.search(q):
            # "多少家"会被 _COUNT_RE 抢走，但"平均多少家"问的是均值
            intent["kind"] = "aggregate_avg"
        elif _COUNT_RE.search(q):
            intent["kind"] = "count"
        elif _SUM_RE.search(q):
            intent["kind"] = "aggregate_sum"
        elif _SERIES_RE.search(q):
            intent["kind"] = "series"
        elif _DESC_RE.search(q) or _ASC_RE.search(q):
            intent["kind"] = "rank"
            intent["direction"] = "asc" if (_ASC_RE.search(q) and not _DESC_RE.search(q)) else "desc"
        elif _LATEST_RE.search(q):
            intent["kind"] = "latest"

        match = _TOP_N_RE.search(q)
        if match:
            value = int(match.group(1) or match.group(2))
            if 0 < value <= MAX_LIMIT:
                intent["limit"] = value
        if intent["kind"] in ("latest", "count", "aggregate_sum", "aggregate_avg"):
            intent["limit"] = 1
        if intent["kind"] == "series":
            intent["limit"] = MAX_LIMIT
        return intent

    def _variant(self, question: str, table: str) -> tuple[Optional[str], str]:
        """返回 (variant, 拒绝原因)。"""
        spec = self.catalog.tables.get(table)
        if not spec or spec.grain != "series_by_variant":
            return None, ""
        q = normalize_text(question)
        if _VARIANT_AMBIGUOUS_RE.search(q):
            return None, "variant_required: 问题显式不分口径，ifind 与 exchange 单位差 100 倍"
        if _VARIANT_EXCHANGE_RE.search(q):
            return "exchange", ""
        if _VARIANT_IFIND_RE.search(q):
            return "ifind", ""
        if spec.default_variant:
            return spec.default_variant, ""
        return None, "variant_required: 问题未指定口径，且该表无默认口径"

    def _dates(self, question: str, table: str) -> Optional[tuple[str, str]]:
        q = normalize_text(question)
        found = _DATE_RE.findall(q)
        if len(found) >= 2:
            year = self._table_year(table)
            (m1, d1), (m2, d2) = found[0], found[1]
            return f"{year}-{int(m1):02d}-{int(d1):02d}", f"{year}-{int(m2):02d}-{int(d2):02d}"
        return None

    def _table_year(self, table: str) -> str:
        col = _time_column(self.catalog, table)
        if not col or self.executor is None:
            return "2026"
        try:
            result = self.executor.run(f"SELECT {col} AS m FROM {table} ORDER BY {col} DESC LIMIT 1")
            latest = str(result.rows[0]["m"]) if result.ok and result.rows else ""
        except Exception:  # noqa: BLE001
            return "2026"
        return latest[:4] if len(latest) >= 4 else "2026"

    def _has_nulls(self, table: str, column: str) -> bool:
        """排序列有没有空值。SQLite 升序会把 NULL 排最前，"最小的 N 个"不问就错。"""
        key = (table, column)
        if key in self._null_cache:
            return self._null_cache[key]
        if self.executor is None:
            self._null_cache[key] = False
            return False
        try:
            result = self.executor.run(
                f"SELECT COUNT(1) AS n FROM {table} WHERE {column} IS NULL LIMIT 1"
            )
            has = bool(result.ok and result.rows and result.rows[0]["n"])
        except Exception:  # noqa: BLE001
            has = False
        self._null_cache[key] = has
        return has

    def propose(self, question: str, last_error: Optional[list[str]] = None) -> dict[str, Any]:
        if _BULK_RE.search(normalize_text(question)):
            raise PlanError(["bulk_dump_not_allowed: 整表导出不走结构化查询，请指定指标与范围"])
        intent = self._intent(question)
        ents = self.matcher.entities(question)

        if intent["kind"] == "count" and not self.matcher.best(question)[0]:
            for ent in ents:
                for table in ENTITY_TABLES.get(ent, []):
                    return {
                        "table": table,
                        "aggregate": {"func": "count", "column": "1", "alias": "n"},
                        "limit": 1,
                        "shape": "count",
                    }

        metric, score, alias = self.matcher.best(question)
        if metric is None:
            raise PlanError(["no_metric_matched"])

        table = metric.table
        spec = self.catalog.tables[table]
        time_col = _time_column(self.catalog, table)
        dim = _dimension(self.catalog, table)

        variant, reason = self._variant(question, table)
        if reason:
            raise PlanError([reason])

        filters: dict[str, Any] = {}
        if variant:
            filters["source_variant"] = variant

        # 实体链接：跨实体排名（前N/最高）不加实体过滤，否则会把排序范围缩成一行
        entity = None
        ent_type = _linker_type(table)
        if ent_type in ("company", "etf", "industry") and not (
            intent["kind"] == "rank" and intent.get("limit", 0) > 1
        ):
            hit, tied = self.linker.link_best(question, ent_type)
            if tied:
                raise PlanError(
                    ["ambiguous_entity: " + " / ".join(f"{h.label}({h.key})" for h in tied)]
                )
            if hit is not None:
                entity = hit
                filters["ticker" if ent_type in ("company", "etf") else "industry_name"] = hit.key

        entity_cols: list[str] = []
        if entity is not None and dim:
            entity_cols = [dim]
            label_col = _label_column(self.catalog, table)
            if label_col and label_col != dim:
                entity_cols.append(label_col)
            entity_cols.append(metric.column)

        predicates: list[dict[str, Any]] = []
        q = normalize_text(question)
        if "正" in q and metric.column.endswith("pe_ttm"):
            predicates.append({"column": metric.column, "op": "gt", "value": 0})

        plan: dict[str, Any] = {
            "table": table,
            "filters": filters,
            "predicates": predicates,
            "variant": variant,
        }

        if intent["kind"] == "count":
            plan.update(
                {
                    "aggregate": {"func": "count", "column": "1", "alias": "n"},
                    "limit": 1,
                    "shape": "count",
                }
            )
            return plan

        if intent["kind"] == "aggregate_avg":
            ann = spec.column(metric.column)
            if not ann or "avg" not in (ann.agg or []):
                raise PlanError([f"aggregate_not_allowed: {table}.{metric.column}"])
            plan.update(
                {
                    "aggregate": {"func": "avg", "column": metric.column, "alias": f"avg_{metric.column}"},
                    "limit": 1,
                    "shape": "aggregate",
                }
            )
            return plan

        if intent["kind"] == "aggregate_sum":
            ann = spec.column(metric.column)
            if not ann or "sum" not in (ann.agg or []):
                raise PlanError([f"aggregate_not_allowed: {table}.{metric.column}"])
            plan.update(
                {
                    "aggregate": {"func": "sum", "column": metric.column, "alias": "total"},
                    "limit": 1,
                    "shape": "aggregate",
                }
            )
            return plan

        if intent["kind"] == "series":
            if not time_col:
                raise PlanError([f"no_time_column: {table}"])
            date_range = self._dates(question, table)
            plan.update(
                {
                    "select": [time_col, metric.column],
                    "time_range": date_range,
                    "order": [[time_col, "asc"]],
                    "limit": MAX_LIMIT,
                    "shape": "series",
                }
            )
            return plan

        if intent["kind"] == "latest":
            if not time_col:
                raise PlanError([f"no_time_column: {table}"])
            plan.update(
                {
                    "select": entity_cols or [time_col, metric.column],
                    "order": [[time_col, "desc"]],
                    "limit": 1,
                    "shape": "latest",
                }
            )
            return plan

        if intent["kind"] == "rank":
            if not dim:
                raise PlanError([f"no_dimension: {table}"])
            columns = [dim]
            label = _label_column(self.catalog, table)
            if label and label != dim:
                columns.append(label)
            columns.append(metric.column)
            if self._has_nulls(table, metric.column):
                predicates.append({"column": metric.column, "op": "ne", "value": None})
                plan["predicates"] = predicates
            plan.update(
                {
                    "select": columns,
                    "order": [[metric.column, intent["direction"]]],
                    "limit": intent["limit"],
                    "shape": "rank",
                }
            )
            return plan

        # lookup: 单点取值
        if entity_cols:
            plan.update(
                {
                    "select": entity_cols,
                    "limit": 1,
                    "shape": "lookup",
                }
            )
            return plan

        if time_col:
            plan.update(
                {
                    "select": [time_col, metric.column],
                    "order": [[time_col, "desc"]],
                    "limit": 1,
                    "shape": "latest",
                }
            )
        else:
            plan.update({"select": [metric.column], "limit": 1, "shape": "lookup"})
        return plan


# ---------------------------------------------------------------- llm planner
PLAN_SCHEMA_HINT = """{"plan": {"table": "表名", "select": ["列A", "列B"],
 "aggregate": null, "filters": {}, "predicates": [], "time_range": null,
 "order": [["列A", "desc"]], "limit": 5, "variant": null, "shape": "rank"}}
或 {"refuse": "一句话原因"}"""

SYSTEM_PROMPT = """你是结构化 SQL 查询规划器。你只输出 JSON，不输出解释、不输出 SQL、不输出 markdown 代码块。
你只能使用给定的表和列。指标不在给定列表里，就输出 {"refuse": "原因"}，绝不允许编造列名。"""

FEW_SHOT = """示例：
问题：行业市值最高的五个行业
输出：{"plan": {"table": "industry_valuation_l4", "select": ["industry_name", "market_cap_bil_usd"], "aggregate": null, "filters": {}, "predicates": [], "time_range": null, "order": [["market_cap_bil_usd", "desc"]], "limit": 5, "variant": null, "shape": "rank"}}"""


class LLMPlanner:
    """catalog-grounded 提示词 + JSON 解析。模型可注入，便于离线测试。"""

    name = "llm"

    def __init__(
        self,
        catalog: StructuredCatalog,
        matcher: Optional[MetricMatcher] = None,
        llm: Any = None,
        linker: Optional[EntityLinker] = None,
    ) -> None:
        self.catalog = catalog
        self.matcher = matcher or MetricMatcher(catalog)
        self._llm = llm
        self.linker = linker or EntityLinker()

    def available(self) -> bool:
        if self._llm is not None:
            return True
        provider = os.getenv("STRUCTURED_PLANNER_PROVIDER", "deepseek").lower()
        if provider in ("lmstudio", "local"):
            return True  # 本地服务，不需要 key，连不上会在调用时回落
        if provider == "openrouter":
            return bool(os.getenv("OPENROUTER_API_KEY"))
        return bool(os.getenv("DEEPSEEK_API_KEY"))

    def _build_llm(self) -> Any:
        provider = os.getenv("STRUCTURED_PLANNER_PROVIDER", "deepseek").lower()
        if provider in ("lmstudio", "local"):
            from langchain_openai import ChatOpenAI

            return ChatOpenAI(
                model=os.getenv("STRUCTURED_PLANNER_MODEL", "qwen/qwen4-35b-a3b"),
                api_key=os.getenv("STRUCTURED_PLANNER_API_KEY", "lm-studio"),
                base_url=os.getenv(
                    "STRUCTURED_PLANNER_BASE_URL", "http://127.0.0.1:1234/v1"
                ),
                temperature=0.0,
                timeout=float(os.getenv("STRUCTURED_PLANNER_TIMEOUT", "240")),
                max_tokens=int(os.getenv("STRUCTURED_PLANNER_MAX_TOKENS", "2000")),
            )
        if provider == "openrouter":
            from langchain_openai import ChatOpenAI

            return ChatOpenAI(
                model=os.getenv("STRUCTURED_PLANNER_MODEL", "deepseek/deepseek-chat"),
                api_key=os.getenv("OPENROUTER_API_KEY"),
                base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
                temperature=0.0,
                timeout=45,
            )
        from rag.llm_factory import build_primary_llm

        return build_primary_llm(
            temperature=0.0,
            request_timeout_s=45,
            json_mode_for_deepseek=True,
            deepseek_model=os.getenv("STRUCTURED_PLANNER_MODEL") or None,
        )

    def _prompt(self, question: str, error: Optional[list[str]] = None) -> str:
        cands = self.matcher.candidates(question, k=4)
        metrics_block = "\n".join(
            f"- {m.id} | {m.zh} | 表 {m.table} | 列 {m.column} | 单位 {m.unit} | 别名 {'/'.join(m.synonyms[:4])}"
            for _, m, _ in cands
        ) or "- （无命中指标，应 refuse）"
        entity_block = ""
        for ent_type in ("company", "industry", "etf"):
            hits = self.linker.link(question, ent_type, limit=3) if self.linker else []
            if hits:
                entity_block = "\n".join(
                    f"- {h.label} → {h.type} key={h.key}（匹配 {h.matched}）" for h in hits
                )
                break
        tables: list[str] = []
        for _, metric, _ in cands:
            if metric.table not in tables:
                tables.append(metric.table)
        blocks = []
        for name in tables[:4]:
            spec = self.catalog.tables.get(name)
            latest = (spec.coverage or {}).get("max") if spec else ""
            block = self.catalog.prompt_context(name)
            if latest:
                block += f"\n-- 该表最新截面：{latest}（不要自己猜日期）"
            blocks.append(block)
        ddl_block = "\n\n".join(blocks)
        parts = [
            f"问题：{question}",
            f"【命中指标】\n{metrics_block}",
            f"【命中实体】\n{entity_block}" if entity_block else "",
            f"【候选表结构】\n{ddl_block}" if ddl_block else "",
            "【硬约束】\n"
            "- table 必须是候选表之一；select/order/filters 里的列必须真实存在\n"
            "- limit ≤ 200，排名题缺省 5\n"
            "- market_trade_daily 必须给 variant 且 filters.source_variant 同值（ifind=亿美元，exchange=百万美元）\n"
            "- 问题点名了某公司/ETF，请加 filters.ticker；点名了某行业，请加 filters.industry_name（只能用在给定的候选表上）\n"

            "- 排名题的排序列若可能为空，请加 {\"column\": \"列\", \"op\": \"ne\", \"value\": null}（SQLite 升序会把 NULL 排最前）\n"
            "- 时间列用 time_range: [\"YYYY-MM-DD\", \"YYYY-MM-DD\"]；区间题 order 用时间列升序\n"
            "- 问题里没有可查指标、或要求跨口径混算，输出 refuse",
            FEW_SHOT,
        ]
        if error:
            parts.append("【上一次输出被拒】\n" + "\n".join(f"- {e}" for e in error) + "\n请修正后重新输出 JSON。")
        parts.append(f"【输出格式】\n{PLAN_SCHEMA_HINT}")
        return "\n\n".join(p for p in parts if p)

    @staticmethod
    def _parse(text: str) -> dict[str, Any]:
        raw = str(text).strip()
        raw = re.sub(r"^```(?:json)?|```$", "", raw, flags=re.MULTILINE).strip()
        start, end = raw.find("{"), raw.rfind("}")
        if start < 0 or end <= start:
            raise PlanError(["llm_response_not_json"])
        try:
            payload = json.loads(raw[start : end + 1])
        except json.JSONDecodeError as exc:
            raise PlanError([f"llm_response_not_json: {exc.msg}"]) from exc
        if not isinstance(payload, dict):
            raise PlanError(["llm_response_not_object"])
        if "refuse" in payload:
            raise PlanError([f"llm_refused: {payload['refuse']}"])
        plan = payload.get("plan", payload)
        if not isinstance(plan, dict):
            raise PlanError(["llm_plan_not_object"])
        return plan

    def propose(self, question: str, last_error: Optional[list[str]] = None) -> dict[str, Any]:
        if self._llm is None:
            self._llm = self._build_llm()
        prompt = self._prompt(question, last_error)
        response = self._llm.invoke(
            [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": prompt}]
        )
        content = getattr(response, "content", response)
        return self._parse(content)


# ---------------------------------------------------------------- engine
class NLQueryEngine:
    def __init__(
        self,
        catalog: Optional[StructuredCatalog] = None,
        executor: Optional[SqlExecutor] = None,
        planner: str = "auto",
        max_retries: int = 2,
        llm: Any = None,
    ) -> None:
        self.catalog = catalog or StructuredCatalog.load()
        self.executor = executor or SqlExecutor(catalog=self.catalog)
        self.matcher = MetricMatcher(self.catalog)
        self.linker = EntityLinker()
        self.rules = RulePlanner(self.catalog, self.matcher, executor=self.executor, linker=self.linker)
        self.llm = LLMPlanner(self.catalog, self.matcher, llm=llm, linker=self.linker)
        self.planner_pref = planner
        self.max_retries = max_retries
        self._max_date_cache: dict[str, str] = {}

    # -- helpers
    def _pick_planner(self) -> Any:
        if self.planner_pref == "rules":
            return self.rules
        if self.planner_pref == "llm":
            return self.llm
        return self.llm if self.llm.available() else self.rules

    def _normalize_time_range(self, plan: QueryPlan) -> None:
        """单截面表上的时间区间：区间覆盖该截面就忽略，不覆盖就明说没数据。

        LLM 经常对"当天"这种词加 time_range，而 cross_section 表只有一个日期，
        直接报 time_series_on_cross_section 会让它反复重试同一个错。
        """
        spec = self.catalog.tables.get(plan.table)
        if not plan.time_range or not spec or spec.grain != "cross_section":
            return
        latest = str((spec.coverage or {}).get("max") or "")
        if not latest:
            return
        start, end = (str(x) for x in plan.time_range)
        if start <= latest <= end:
            plan.time_range = None
            plan.filters.pop(spec.time_column or "", None)

    def _max_date(self, table: str) -> str:
        if table in self._max_date_cache:
            return self._max_date_cache[table]
        col = _time_column(self.catalog, table)
        value = ""
        if col:
            spec = self.catalog.tables.get(table)
            where = ""
            if spec and spec.grain == "series_by_variant" and spec.default_variant:
                where = f" WHERE source_variant = '{spec.default_variant}'"
            try:
                result = self.executor.run(
                    f"SELECT {col} AS m FROM {table}{where} ORDER BY {col} DESC LIMIT 1"
                )
                value = str(result.rows[0]["m"]) if result.ok and result.rows else ""
            except (SqlRejected, Exception):  # noqa: BLE001
                value = ""
        self._max_date_cache[table] = value
        return value

    def _zero_at_latest(
        self, table: str, column: str, latest: str, variant: Optional[str]
    ) -> bool:
        """最新交易日该列是不是 0.0（用于识别"跳过缺值日"这种走法）。"""
        time_col = _time_column(self.catalog, table)
        if not time_col or column not in ("total_amount", "total_volume"):
            return False
        spec = self.catalog.tables.get(table)
        where = f"{time_col} = ?"
        params: list[Any] = [latest]
        if spec and spec.default_variant:
            # 执行器的门禁要求 source_variant 以字面量出现，占位符会被判 variant_required；
            # 取值先过白名单再拼，不存在注入面。
            chosen = variant or spec.default_variant
            if chosen not in ("ifind", "exchange"):
                return False
            where += f" AND source_variant = '{chosen}'"
        try:
            res = self.executor.run(
                f"SELECT {column} AS v FROM {table} WHERE {where} LIMIT 1", params
            )
        except Exception:  # noqa: BLE001
            return False
        return bool(res.ok and res.rows and res.rows[0].get("v") == 0)

    def _format(self, plan: QueryPlan, result: Any, metric: Optional[Metric]) -> tuple[str, str]:
        rows = result.rows
        unit = (metric.unit if metric else "") or ""
        if metric:
            spec = self.catalog.tables.get(metric.table)
            ann = spec.column(metric.column) if spec else None
            if ann and plan.variant and ann.unit_by_variant:
                unit = ann.unit_by_variant.get(plan.variant, unit) or unit
        shape = plan.shape
        as_of = ""
        time_col = _time_column(self.catalog, plan.table)

        if shape == "count":
            value = rows[0].get("n") if rows else 0
            label = metric.zh if metric else "记录数"
            return f"{label}：{value} 条", as_of

        if shape == "aggregate":
            key = next(iter(rows[0])) if rows else ""
            value = rows[0].get(key) if rows else None
            func = str((plan.aggregate or {}).get("func", "")).lower()
            if func == "count":
                label, verb = (metric.zh if metric else "记录数"), ""
            else:
                label = metric.zh if metric else key
                verb = {"sum": "合计", "avg": "平均", "min": "最小值", "max": "最大值"}.get(func, "")
            as_of = self._max_date(plan.table)
            return f"{label}{verb}：{_fmt_num(value)} {unit}".strip(), as_of

        if not rows:
            return "没有匹配的数据。", as_of

        if shape in ("latest", "series") and time_col:
            as_of = str(rows[-1].get(time_col, "")) if shape == "series" else str(rows[0].get(time_col, ""))
            value_col = plan.select[-1] if plan.select else ""
            if shape == "latest":
                return f"{metric.zh if metric else value_col}：{_fmt_num(rows[0].get(value_col))} {unit}".strip(), as_of
            first, last = rows[0], rows[-1]
            return (
                f"{metric.zh if metric else value_col}：{first.get(time_col)} 至 {last.get(time_col)} "
                f"共 {len(rows)} 个交易日，从 {_fmt_num(first.get(value_col))} 到 {_fmt_num(last.get(value_col))} {unit}".strip(),
                as_of,
            )

        # rank / lookup
        lines = []
        dim = plan.select[0] if plan.select else ""
        value_col = plan.select[-1] if plan.select else ""
        as_of = self._max_date(plan.table)
        for i, row in enumerate(rows, 1):
            name = row.get(dim, "")
            lines.append(f"{i}. {name}  {_fmt_num(row.get(value_col))} {unit}".strip())
        return "\n".join(lines), as_of

    def answer(self, question: str) -> Answer:
        started = time.time()
        answer = Answer(status="fallback", question=question)
        blocked = self.matcher.blocked_metrics(question)
        strong_blocked = self.matcher.blocked_metrics(question, strong_only=True)
        if strong_blocked:
            metric = strong_blocked[0]
            answer.status = "refused"
            answer.metric = metric.id
            answer.reason = f"metric_not_in_structured: {metric.id} ({metric.state}) {metric.reason}".strip()
            answer.answer_text = f"「{metric.zh}」不在结构化库里（{metric.state}），已拒答并转文本检索。"
            return answer

        planner = self._pick_planner()
        answer.planner = planner.name
        attempts = 0
        last_error: Optional[list[str]] = None
        plan: Optional[QueryPlan] = None
        result = None

        while attempts <= self.max_retries:
            attempts += 1
            try:
                payload = coerce_payload(planner.propose(question, last_error))
                candidate = QueryPlan(
                    **{k: v for k, v in payload.items() if k in QueryPlan.__dataclass_fields__}
                )
                self._normalize_time_range(candidate)
                validate(candidate, self.catalog)
                result = run_plan(candidate, executor=self.executor, catalog=self.catalog)
                plan = candidate
                break
            except PlanError as exc:
                last_error = list(exc.errors)
                if any(e.startswith("llm_refused") for e in last_error):
                    break  # 模型说"库里没有"，重试只会重复拒答
                if planner.name == "rules" or not self.llm.available():
                    break
            except SqlRejected as exc:
                last_error = [f"{exc.reason}: {exc.detail}"]
                if planner.name == "rules":
                    break
            except Exception as exc:  # noqa: BLE001 —— 网络/模型侧异常一律回落
                last_error = [f"planner_error: {type(exc).__name__}: {exc}"]
                if planner.name == "rules":
                    break

        answer.attempts = attempts
        answer.latency_ms = round((time.time() - started) * 1000, 1)

        if plan is None or result is None:
            errors = last_error or ["unknown"]
            if any(e.startswith("no_metric_matched") for e in errors) and not blocked:
                answer.status = "fallback"
                answer.reason = "no_metric_matched: 问题里没有可查的结构化指标，应走文本检索"
            elif blocked:
                metric = blocked[0]
                answer.status = "refused"
                answer.metric = metric.id
                answer.reason = f"metric_not_in_structured: {metric.id} ({metric.state}) {metric.reason}".strip()
                answer.answer_text = (
                    f"「{metric.zh}」不在结构化库里（{metric.state}），已拒答并转文本检索。"
                )
            else:
                answer.status = "refused"
                answer.reason = "; ".join(errors)
                answer.answer_text = f"无法生成可执行查询：{errors[0]}"
            return answer

        metric = None
        for m in self.catalog.metrics:
            if m.table == plan.table and m.column == (plan.aggregate or {}).get("column", ""):
                metric = m
                break
        if metric is None:
            cols = set(plan.select) | {c for _, c in plan.order}
            for m in self.catalog.metrics:
                if m.table == plan.table and m.column in cols:
                    metric = m
                    break

        text, as_of = self._format(plan, result, metric)
        answer.status = "ok"
        answer.metric = metric.id if metric else ""
        answer.table = plan.table
        answer.unit = (metric.unit if metric else "") or ""
        answer.as_of = as_of
        answer.plan = {
            "table": plan.table,
            "select": plan.select,
            "aggregate": plan.aggregate,
            "filters": plan.filters,
            "predicates": plan.predicates,
            "time_range": list(plan.time_range) if plan.time_range else None,
            "order": [list(o) for o in plan.order],
            "limit": plan.limit,
            "variant": plan.variant,
            "shape": plan.shape,
        }
        answer.sql = result.sql_executed
        answer.params = list(result.params) if hasattr(result, "params") else []
        answer.rows = result.rows
        answer.row_count = result.row_count
        answer.answer_text = text
        caveats = list(metric.caveats) if metric else []
        live: list[str] = []  # 只放这一题真实触发的告警，静态口径说明不进正文
        zero_columns = ("total_amount", "total_volume")
        time_col = _time_column(self.catalog, plan.table)

        # 口径约定：行情汇总列上的 0.0 一律按「缺值」处理，不按「零成交」。
        # 命中 0.0 就返回该行并在答案里显式告警——不替用户把缺值换成前一天。
        if (
            metric is not None
            and metric.column in zero_columns
            and any(row.get(metric.column) == 0 for row in result.rows)
        ):
            live.append(
                f"{plan.variant or '默认'} 口径该日 {metric.column} 为 0.0，是缺值不是零成交，不能当行情结论"
            )

        # 另一种走法：规划器主动跳过了 0.0 那一行。这时也必须说清跳过了哪天，
        # 否则用户会以为拿到的就是最新交易日。
        if (
            metric is not None
            and metric.column in zero_columns
            and plan.table.startswith("market")
            and result.rows
            and time_col
        ):
            returned = str(result.rows[0].get(time_col) or "")
            latest = self._max_date(plan.table)
            if returned and latest and returned < latest:
                skipped = self._zero_at_latest(plan.table, metric.column, latest, plan.variant)
                if skipped:
                    live.append(
                        f"已跳过 {latest}（该日 {metric.column} 为 0.0，按缺值处理），返回的是 {returned}"
                    )

        if live:
            answer.answer_text = f"{text}（{'；'.join(live)}）" if text else "；".join(live)
        answer.caveats = live + caveats
        return answer


SHAPE_ALIASES = {
    "scalar": "aggregate",
    "single_value": "aggregate",
    "single": "lookup",
    "point": "lookup",
    "filter": "lookup",
    "list": "lookup",
    "table": "lookup",
    "top_n": "rank",
    "topn": "rank",
    "ranking": "rank",
    "top": "rank",
    "time_series": "series",
    "trend": "series",
    "count_rows": "count",
}

AGG_ALIASES = {
    "count_distinct": "count",
    "distinct_count": "count",
    "total": "sum",
    "average": "avg",
    "mean": "avg",
}

_AGG_STR_RE = re.compile(r"^\s*(sum|avg|min|max|count)\s*\(\s*([\w\*]+)\s*\)\s*$", re.I)


def coerce_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """模型输出常见走样：aggregate 写成 "SUM(x)"、order 写成 "col desc"。

    只做**无损**纠正；纠正不了就抛 PlanError，让上层带着原因重试，
    而不是让 to_sql 在更深的地方抛 AttributeError。
    """
    out = dict(payload)
    errors: list[str] = []

    shape = out.get("shape")
    if isinstance(shape, str):
        resolved = SHAPE_ALIASES.get(shape.strip().lower(), shape.strip().lower())
        # shape 只作文档用途，不参与 SQL 生成；模型编出来的怪值不该让整题失败
        if resolved in ALLOWED_SHAPES:
            out["shape"] = resolved
        else:
            out.pop("shape", None)

    agg = out.get("aggregate")
    if isinstance(agg, str) and agg.strip().lower() in ("sum", "avg", "min", "max", "count", "count_distinct"):
        # 模型只给了函数名：若 select 恰好一列，就把它当聚合列
        select_cols = [c for c in (out.get("select") or []) if isinstance(c, str)]
        if len(select_cols) == 1:
            out["aggregate"] = {
                "func": AGG_ALIASES.get(agg.strip().lower(), agg.strip().lower()),
                "column": select_cols[0],
                "alias": "total",
            }
            out["select"] = []
            agg = out["aggregate"]
        else:
            errors.append(
                f"invalid_aggregate_type: 只给了函数名 {agg!r}，但 select 不是单列，无法确定聚合列"
            )
            agg = None
    if isinstance(agg, dict) and isinstance(agg.get("func"), str):
        agg = dict(agg)
        agg["func"] = AGG_ALIASES.get(agg["func"].strip().lower(), agg["func"].strip().lower())
        out["aggregate"] = agg
    if isinstance(agg, str):
        match = _AGG_STR_RE.match(agg)
        if match:
            func, column = match.group(1).lower(), match.group(2)
            func = AGG_ALIASES.get(func, func)
            out["aggregate"] = {"func": func, "column": column, "alias": f"{func}_{column}"}
        else:
            errors.append(f"invalid_aggregate_type: string {agg!r} 无法解析成 {{func, column}}")
    elif agg is not None and not isinstance(agg, dict):
        errors.append(f"invalid_aggregate_type: {type(agg).__name__}")

    agg_now = out.get("aggregate")
    if isinstance(agg_now, dict) and not out.get("group_by"):
        agg_col = str(agg_now.get("column") or "")
        before = [c for c in (out.get("select") or []) if isinstance(c, str)]
        kept = [c for c in before if c != agg_col]
        if kept != before:
            out["select"] = kept

    if out.get("predicates") is not None:
        preds = out["predicates"]
        if isinstance(preds, dict):
            preds = [preds]
        if not isinstance(preds, list) or any(not isinstance(p, dict) for p in preds):
            errors.append("invalid_predicates: 必须是 [{column, op, value}]")
        else:
            for pred in preds:
                op = str(pred.get("op", "")).strip()
                pred["op"] = OP_ALIASES.get(op, OP_ALIASES.get(op.lower(), op))
            out["predicates"] = preds

    if out.get("filters") is not None and not isinstance(out["filters"], dict):
        errors.append("invalid_filters: 必须是对象")
    elif isinstance(out.get("filters"), dict):
        # 模型常把比较写成 filters: {"pe_ttm": {"gt": 0}}，转成 predicates
        plain: dict[str, Any] = {}
        extra: list[dict[str, Any]] = list(out.get("predicates") or [])
        ops = ("gt", "gte", "lt", "lte", "ne", "eq", "in")
        for key, value in out["filters"].items():
            if isinstance(value, dict):
                # 两种写法：{"gt": 0} 和 {"op": "ne", "value": null}
                if set(str(k).lower() for k in value) == {"op", "value"}:
                    op = str(value.get("op", "")).lower()
                    op = OP_ALIASES.get(op, op)
                    if op in ops:
                        extra.append({"column": key, "op": op, "value": value.get("value")})
                        continue
                elif len(value) == 1:
                    op, operand = next(iter(value.items()))
                    op = OP_ALIASES.get(str(op).lower(), str(op).lower())
                    if op in ops:
                        extra.append({"column": key, "op": str(op).lower(), "value": operand})
                        continue
            plain[key] = value
        out["filters"] = plain
        deduped, seen = [], set()
        for pred in extra:
            sig = (pred.get("column"), pred.get("op"), repr(pred.get("value")))
            if sig not in seen:
                seen.add(sig)
                deduped.append(pred)
        out["predicates"] = deduped

    agg_dict = out.get("aggregate")
    if isinstance(agg_dict, dict) and str(agg_dict.get("func", "")).lower() == "count":
        out["aggregate"] = {**agg_dict, "alias": "n"}

    order = out.get("order")
    if order is not None:
        if not isinstance(order, list):
            errors.append("invalid_order: 必须是 [[列, 方向]]")
        else:
            fixed = []
            for item in order:
                if isinstance(item, str):
                    parts = item.replace(",", " ").split()
                    if len(parts) == 1:
                        fixed.append([parts[0], "asc"])
                    elif len(parts) == 2:
                        fixed.append([parts[0], parts[1].lower()])
                    else:
                        fixed.append(item)
                else:
                    fixed.append(item)
            if any(not isinstance(o, (list, tuple)) or len(o) != 2 for o in fixed):
                errors.append("invalid_order: 元素必须是 [列, 方向]")
            out["order"] = fixed

    tr = out.get("time_range")
    if tr is not None and (not isinstance(tr, (list, tuple)) or len(tr) != 2):
        errors.append("invalid_time_range: 必须是 [起, 止]")

    select = out.get("select")
    if select is not None and (
        not isinstance(select, list) or any(not isinstance(c, str) for c in select)
    ):
        errors.append("invalid_select: 必须是列名数组")

    if errors:
        raise PlanError(errors)
    return out


def _fmt_num(value: Any) -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        if abs(value) >= 1000:
            return f"{value:,.2f}"
        return f"{value:.4f}".rstrip("0").rstrip(".")
    return str(value)


# ---------------------------------------------------------------- evaluation
def evaluate(
    gold_path: Path,
    planner: str = "rules",
    verbose: bool = True,
    max_retries: int = 2,
    progress: bool = False,
) -> dict[str, Any]:
    gold = json.loads(Path(gold_path).read_text(encoding="utf-8"))
    engine = NLQueryEngine(planner=planner, max_retries=max_retries)
    results = []
    passed = 0
    for case in gold["cases"]:
        ok = False
        detail = ""
        answer = Answer(status="skipped", question=case["question"])

        if case["kind"] == "invariant":
            # 对账题不经过规划器：直接执行独立 SQL，验的是数据一致性
            try:
                result = engine.executor.run(case["independent_sql"])
                row = result.rows[0]
                bad = []
                for spec in case["assertions"]:
                    if spec["op"] != "ratio_between":
                        bad.append(f"未知断言 {spec['op']}")
                        continue
                    a, b = float(row[spec["a"]]), float(row[spec["b"]])
                    ratio = a / b if b else float("inf")
                    if not (spec["min"] <= ratio <= spec["max"]):
                        bad.append(f"{spec['a']}/{spec['b']}={ratio:.4f} 超出区间")
                ok = not bad
                detail = "; ".join(bad)
            except Exception as exc:  # noqa: BLE001
                detail = f"{type(exc).__name__}: {exc}"
        elif case["kind"] == "refusal":
            answer = engine.answer(case["question"])
            expected = case.get("planner_refuse") or case["must_refuse"]
            refused_ok = answer.status == "refused" and answer.reason.startswith(expected)
            llm_refused_ok = (
                planner == "llm"
                and answer.status == "refused"
                and answer.reason.startswith("llm_refused")
            )
            if refused_ok or llm_refused_ok:
                ok = True
            detail = f"{answer.status}: {answer.reason}" if not ok else answer.reason
        else:
            answer = engine.answer(case["question"])
            if answer.status != "ok":
                detail = f"{answer.status}: {answer.reason}"
            else:
                expected = case["expected_rows"]
                if answer.row_count != len(expected):
                    detail = f"行数 {answer.row_count} != {len(expected)}"
                else:
                    bad = []
                    for i, (got, want) in enumerate(zip(answer.rows, expected)):
                        # 单值聚合行：别名是模型随手起的标签，比数值即可
                        if len(want) == 1 and len(got) == 1:
                            want_value = next(iter(want.values()))
                            got_value = next(iter(got.values()))
                            if not _close(got_value, want_value):
                                bad.append(f"r{i}={got_value!r}≠{want_value!r}")
                            continue
                        for key, value in want.items():
                            if key not in got or not _close(got[key], value):
                                bad.append(f"r{i}.{key}={got.get(key)!r}≠{value!r}")
                    ok = not bad
                    detail = "; ".join(bad[:3])

        passed += 1 if ok else 0
        results.append(
            {
                "id": case["id"],
                "question": case["question"],
                "kind": case["kind"],
                "passed": ok,
                "detail": detail,
                "status": answer.status,
                "planner": answer.planner,
                "attempts": answer.attempts,
                "latency_ms": answer.latency_ms,
            }
        )
        if verbose:
            print(f"{'PASS' if ok else 'FAIL'}  {case['id']:38s} {detail[:80]}", flush=True)
        if progress:
            print(f"      累计 {passed}/{len(results)}  用时 {answer.latency_ms/1000:.1f}s", flush=True)

    total = len(results)
    return {
        "planner": planner,
        "total": total,
        "passed": passed,
        "pass_rate": round(passed / total, 4) if total else 0.0,
        "results": results,
    }


def _close(a: Any, b: Any, tol: float = 1e-6) -> bool:
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(float(a) - float(b)) <= max(1e-9, tol * max(1.0, abs(float(b))))
        except (TypeError, ValueError):
            return False
    return a == b


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="NL → QueryPlan")
    parser.add_argument("--question", "-q", help="自然语言问题")
    parser.add_argument("--planner", default="auto", choices=["auto", "rules", "llm"])
    parser.add_argument("--eval", help="金标题集路径")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--max-retries", type=int, default=2)
    parser.add_argument("--out", help="把评估明细写到这个 JSON 文件")
    args = parser.parse_args(argv)

    if args.eval:
        report = evaluate(
            Path(args.eval),
            planner=args.planner,
            max_retries=args.max_retries,
            progress=True,
        )
        if args.out:
            Path(args.out).write_text(
                json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
            )
        print(
            json.dumps(
                {k: v for k, v in report.items() if k != "results"}, ensure_ascii=False
            )
        )
        return 0 if report["passed"] == report["total"] else 1

    if not args.question:
        parser.error("需要 --question 或 --eval")

    answer = NLQueryEngine(planner=args.planner).answer(args.question)
    if args.json:
        print(json.dumps(answer.to_dict(), ensure_ascii=False, indent=2))
        return 0
    print(f"[{answer.status}] {answer.answer_text}")
    if answer.sql:
        print(f"\nSQL: {answer.sql}")
        if answer.params:
            print(f"参数: {answer.params}")
    if answer.reason:
        print(f"原因: {answer.reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
