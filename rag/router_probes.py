"""
Router probes — Cascading Probe Architecture

三层级联探测：
  Layer 1  AtomicProbe       哈希表 + 格式 ID + 关键词 (≤5ms)
  Layer 2  SemanticProbe     FastText 意图分类         (≤15ms)
  Layer 3  CognitiveProbe    LLM 复合查询拆解          (≤1000ms, 条件触发)

编排器  CascadingProbeOrchestrator  级联调用 + 预算护栏

向后兼容：旧公共函数 build_entity_lookup_probe / build_graph_node_count_probe
          仍然导出，内部委托新类实现。
"""
from __future__ import annotations

import logging
import os
import re
import time
import unicodedata
import concurrent.futures
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

_AMBIGUOUS_TICKERS_HARD_DEFAULT = {
    "A", "IT", "ON", "ALL", "HAS", "KEY", "TEAM", "TECH", "J", "L", "V", "Q",
    "DAY", "MAR",
}
_AMBIGUOUS_TICKERS_SOFT_DEFAULT = {
    # Soft ambiguous: do not hard-block in AtomicProbe.
    # Leave to QueryRouter LLM ambiguous-ticker guard for final confirmation.
    "NOW", "APP",
}
_STOCK_CONTEXT_HINTS = (
    "TICKER", "SYMBOL", "STOCK", "NASDAQ", "NYSE", "US EQUITY", "财报", "美股",
    "股票", "估值", "指引", "收益", "EPS",
)

# ---------------------------------------------------------------------------
# fasttext 可选导入：缺库不影响运行
# ---------------------------------------------------------------------------
try:
    import fasttext as _fasttext  # type: ignore
    _HAS_FASTTEXT = True
except ImportError:
    _fasttext = None  # type: ignore
    _HAS_FASTTEXT = False

# sqlalchemy 可选导入（仅 graph_node_count 需要）
try:
    from sqlalchemy import text as sa_text
except ImportError:  # pragma: no cover
    sa_text = None  # type: ignore

# ---------------------------------------------------------------------------
# 数据结构
# ---------------------------------------------------------------------------

@dataclass
class EntityMatch:
    ticker: str
    name: str
    sector: Optional[str] = None
    matched_text: str = ""
    is_m7: bool = False


@dataclass
class AtomicProbeResult:
    """Layer 1 输出"""
    entities: List[EntityMatch] = field(default_factory=list)
    format_ids: List[Dict[str, str]] = field(default_factory=list)
    doc_parser_hint: Optional[str] = None
    graph_counts: Dict[str, int] = field(default_factory=dict)
    graph_total_count: int = 0
    hard_route: Optional[str] = None  # 仅落到 trace/state，不驱动图执行
    elapsed_ms: int = 0


@dataclass
class SemanticProbeResult:
    """Layer 2 输出"""
    intent: str = "unknown"        # 细分意图标签
    confidence: float = 0.0
    top_intents: List[Tuple[str, float]] = field(default_factory=list)
    elapsed_ms: int = 0


@dataclass
class ExecutionStep:
    """复合查询拆解的单步"""
    path: str               # sql | vector | graph | fts5 | doc_parse
    query_rewrite: str
    params: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CognitiveProbeResult:
    """Layer 3 输出"""
    is_compound: bool = False
    execution_plan: List[ExecutionStep] = field(default_factory=list)
    reasoning: str = ""
    elapsed_ms: int = 0


@dataclass
class CascadingProbeResult:
    """编排器汇总输出"""
    atomic: AtomicProbeResult = field(default_factory=AtomicProbeResult)
    semantic: SemanticProbeResult = field(default_factory=SemanticProbeResult)
    cognitive: Optional[CognitiveProbeResult] = None
    cascade_layer_hit: int = 1
    total_elapsed_ms: int = 0
    budget_exhausted: bool = False
    timed_out_probes: List[str] = field(default_factory=list)
    probe_errors: List[str] = field(default_factory=list)

    # ---- 转换为旧 probe_signals 格式，保持 QueryRouter 兼容 ----
    def to_legacy_signals(self) -> Dict[str, Any]:
        entities_legacy = [
            {
                "ticker": e.ticker,
                "name": e.name,
                "sector": e.sector,
                "matched_text": e.matched_text,
                "is_m7": e.is_m7,
            }
            for e in self.atomic.entities
        ]
        return {
            "entities": entities_legacy,
            "entity_count": len(entities_legacy),
            "graph_total_count": self.atomic.graph_total_count,
            "graph_counts": dict(self.atomic.graph_counts),
            "timed_out_probes": list(self.timed_out_probes),
            "probe_errors": list(self.probe_errors),
            "elapsed_ms": self.total_elapsed_ms,
            "budget_exhausted": self.budget_exhausted,
            # ---- 新增级联信号 ----
            "format_ids": list(self.atomic.format_ids),
            "doc_parser_hint": self.atomic.doc_parser_hint,
            "hard_route_hint": self.atomic.hard_route,
            "semantic_intent": self.semantic.intent,
            "semantic_confidence": self.semantic.confidence,
            "semantic_top_intents": list(self.semantic.top_intents),
            "cascade_layer_hit": self.cascade_layer_hit,
            "execution_plan": (
                [{"path": s.path, "query_rewrite": s.query_rewrite, "params": s.params}
                 for s in self.cognitive.execution_plan]
                if self.cognitive else []
            ),
        }


# ====================================================================
# Layer 1: AtomicProbe
# ====================================================================

_M7 = frozenset({"AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA"})
_CN_ALIAS_FALLBACK: Dict[str, List[str]] = {
    "NVDA": ["英伟达", "英偉達"],
    "AAPL": ["苹果", "蘋果"],
    "TSM": ["台积电", "台積電"],
    "MSFT": ["微软", "微軟"],
    "GOOGL": ["谷歌", "Google", "Alphabet"],
    "META": ["脸书", "臉書", "元宇宙平台"],
    "AMZN": ["亚马逊", "亞馬遜"],
    "AMD": ["超威", "超微"],
}

# 格式化 ID 正则
_RE_A_SHARE = re.compile(r"(?<!\d)(\d{6})(?!\d)")
_RE_MKT_SUFFIX = re.compile(r"(?<![A-Z0-9])([A-Z]{1,5})\.(US|HK|SH|SZ)(?![A-Z0-9])", re.IGNORECASE)
# 文档关键词
_DOC_KEYWORDS = frozenset({
    "PDF", "公告", "年报", "季报", "10-K", "10-Q",
    "pdf", "公告全文", "招股书", "招股说明书",
})


def _is_cjk(ch: str) -> bool:
    """判断字符是否为 CJK 统一汉字。"""
    try:
        return "CJK" in unicodedata.name(ch, "")
    except ValueError:
        return False


def _tokenize_for_lookup(text: str) -> List[str]:
    """
    对查询做简单分词，用于哈希表查找：
    - 英文/数字按空格和标点切分
    - CJK 字符按 1~4 gram 滑窗（覆盖二字简称到四字全称）
    """
    tokens: List[str] = []
    # 先按非字母数字非CJK分隔
    parts = re.split(r"[^\w\u4e00-\u9fff]+", text)
    for part in parts:
        if not part:
            continue
        # 纯 ASCII token 整体加入
        if part.isascii():
            tokens.append(part.upper())
            continue
        # 含 CJK：提取连续 CJK 段做 n-gram
        cjk_buf = []
        for ch in part:
            if _is_cjk(ch):
                cjk_buf.append(ch)
            else:
                if cjk_buf:
                    _emit_cjk_ngrams(cjk_buf, tokens)
                    cjk_buf = []
                if ch.isalnum():
                    tokens.append(ch.upper())
        if cjk_buf:
            _emit_cjk_ngrams(cjk_buf, tokens)
    return tokens


def _emit_cjk_ngrams(chars: List[str], out: List[str]) -> None:
    """将 CJK 字符列表生成 1~4 gram 并大写后追加到 out。"""
    s = "".join(chars).upper()
    # 完整串
    if len(s) <= 4:
        out.append(s)
    # n-gram
    for n in range(2, min(5, len(s) + 1)):
        for i in range(len(s) - n + 1):
            out.append(s[i:i + n])
    # 单字
    for ch in s:
        out.append(ch)


class AtomicProbe:
    """
    Layer 1: 原子特征探测
    - 哈希表实体查找 (O(1) per token)
    - 格式化 ID 识别 (A 股代码、市场后缀)
    - 文档关键词检测
    - graph_node_count 批量 SQL
    """

    def __init__(
        self,
        master_entities: Dict[str, Any],
        db_engine: Any = None,
    ) -> None:
        self.db_engine = db_engine
        # ticker_map: TICKER -> EntityInfo dict
        self.ticker_map: Dict[str, Dict[str, Any]] = {}
        # alias_map: UPPER(alias) -> TICKER
        self.alias_map: Dict[str, str] = {}
        # regex 回退：每个 ticker 一条 lookaround 边界表达式
        self.alias_regex_by_ticker: Dict[str, Any] = {}
        self.hard_ambiguous_tickers, self.soft_ambiguous_tickers = self._load_ambiguous_tickers()
        self._build_maps(master_entities)

    def _load_ambiguous_tickers(self) -> Tuple[set[str], set[str]]:
        raw_hard = os.getenv("ROUTER_AMBIGUOUS_TICKERS_HARD", "")
        raw_soft = os.getenv("ROUTER_AMBIGUOUS_TICKERS_SOFT", "")
        if raw_hard.strip():
            hard = {x.strip().upper() for x in raw_hard.split(",") if x.strip()}
        else:
            hard = set(_AMBIGUOUS_TICKERS_HARD_DEFAULT)
        if raw_soft.strip():
            soft = {x.strip().upper() for x in raw_soft.split(",") if x.strip()}
        else:
            soft = set(_AMBIGUOUS_TICKERS_SOFT_DEFAULT)
        # soft 覆盖 hard，避免重复策略冲突
        hard = {t for t in hard if t not in soft}
        return hard, soft

    @staticmethod
    def _has_explicit_ticker_signal(text_q: str, ticker: str) -> bool:
        if not text_q or not ticker:
            return False
        t = re.escape(ticker.upper())
        patterns = [
            rf"\${t}\b",
            rf"\b{t}\s+(US|UW|OQ|N|NYSE|NASDAQ)\b",
            rf"\b(TICKER|SYMBOL)\s*[:：]\s*{t}\b",
        ]
        q = text_q.upper()
        return any(re.search(p, q) for p in patterns)

    @staticmethod
    def _has_stock_context(text_q: str) -> bool:
        q = text_q.upper()
        return any(h in q for h in _STOCK_CONTEXT_HINTS)

    def _should_accept_ticker(self, ticker: str, matched_text: str, text_q: str) -> bool:
        t = (ticker or "").upper().strip()
        if not t:
            return False
        # 长别名（如 "ON SEMICONDUCTOR"）命中时直接放行
        if matched_text and len(matched_text.strip()) > len(t) + 1:
            return True
        explicit = self._has_explicit_ticker_signal(text_q, t)
        if explicit:
            return True
        # 1-2 字母 ticker 默认拦截（除非显式证券信号）
        if len(t) <= 2:
            return False
        # 高歧义硬名单：需要证券语境（否则默认拦截）
        if t in self.hard_ambiguous_tickers and not self._has_stock_context(text_q):
            return False
        # 软名单（NOW/APP）：不在 AtomicProbe 默认阻断，交给 QueryRouter LLM 二次确认
        return True

    def _build_maps(self, master_entities: Dict[str, Any]) -> None:
        companies = (master_entities or {}).get("companies", []) or []
        for comp in companies:
            ticker = str(comp.get("ticker", "")).upper().strip()
            if not ticker:
                continue
            info = {
                "ticker": ticker,
                "name": comp.get("name") or ticker,
                "sector": comp.get("sector"),
                "is_m7": ticker in _M7,
            }
            self.ticker_map[ticker] = info
            # 注册所有别名
            aliases: List[str] = []
            aliases.append(ticker)
            for key in ("name", "full_name"):
                val = str(comp.get(key, "")).strip()
                if val:
                    aliases.append(val)
            for alias in comp.get("aliases", []) or []:
                val = str(alias).strip()
                if val:
                    aliases.append(val)
            # 常见中文别名补齐（不依赖 master_entities 完整性）
            aliases.extend(_CN_ALIAS_FALLBACK.get(ticker, []))
            for alias in aliases:
                self.alias_map[alias.upper()] = ticker

            # lookaround 边界，替代 \b，兼容中文和中英数字粘连
            unique_aliases = sorted({a for a in aliases if a}, key=len, reverse=True)
            if unique_aliases:
                escaped = "|".join([re.escape(a) for a in unique_aliases])
                pattern = rf"(?<![A-Za-z0-9])(?:{escaped})(?![A-Za-z0-9])"
                try:
                    self.alias_regex_by_ticker[ticker] = re.compile(pattern, re.IGNORECASE)
                except re.error:
                    # 兜底：某些异常别名导致正则错误时忽略 regex 回退，不影响 hash 主路径
                    pass

    def probe(self, query: str) -> AtomicProbeResult:
        t0 = time.perf_counter()
        result = AtomicProbeResult()
        text_q = (query or "").strip()
        if not text_q:
            result.elapsed_ms = int((time.perf_counter() - t0) * 1000)
            return result

        # 1. 哈希表实体查找
        tokens = _tokenize_for_lookup(text_q)
        seen_tickers: Dict[str, str] = {}  # ticker -> matched_text
        for token in tokens:
            if token in self.alias_map:
                ticker = self.alias_map[token]
                if not self._should_accept_ticker(ticker, token, text_q):
                    continue
                if ticker not in seen_tickers:
                    seen_tickers[ticker] = token
                    if len(seen_tickers) >= 8:
                        break

        # 1.1 regex 回退：解决中英数字粘连和 hash token 漏网
        if len(seen_tickers) < 8:
            for ticker, alias_re in self.alias_regex_by_ticker.items():
                if ticker in seen_tickers:
                    continue
                m = alias_re.search(text_q)
                if not m:
                    continue
                if not self._should_accept_ticker(ticker, m.group(0), text_q):
                    continue
                seen_tickers[ticker] = m.group(0)
                if len(seen_tickers) >= 8:
                    break

        for ticker, matched in seen_tickers.items():
            info = self.ticker_map.get(ticker, {})
            result.entities.append(EntityMatch(
                ticker=ticker,
                name=info.get("name", ticker),
                sector=info.get("sector"),
                matched_text=matched,
                is_m7=info.get("is_m7", False),
            ))

        # 2. 格式化 ID 识别
        for m in _RE_A_SHARE.finditer(text_q):
            result.format_ids.append({"type": "a_share", "id": m.group(1)})
        for m in _RE_MKT_SUFFIX.finditer(text_q):
            result.format_ids.append({
                "type": "market_suffix",
                "ticker": m.group(1).upper(),
                "market": m.group(2).upper(),
            })

        # 3. 文档关键词
        upper_q = text_q.upper()
        for kw in _DOC_KEYWORDS:
            if kw.upper() in upper_q:
                result.doc_parser_hint = "doc_parse"
                break

        # 4. hard_route 提示（仅写 state/trace，不驱动图执行）
        if result.format_ids:
            result.hard_route = "sql_direct"
        elif result.doc_parser_hint:
            result.hard_route = "doc_parse"

        # 5. graph_node_count 批量 SQL
        entity_tickers = [e.ticker for e in result.entities][:5]
        if entity_tickers and self.db_engine and sa_text is not None:
            try:
                result.graph_counts, result.graph_total_count = (
                    self._batch_graph_count(entity_tickers)
                )
            except Exception as exc:
                logger.warning(f"[AtomicProbe] graph_node_count 失败: {exc}")

        result.elapsed_ms = int((time.perf_counter() - t0) * 1000)
        return result

    def _batch_graph_count(self, tickers: List[str]) -> Tuple[Dict[str, int], int]:
        """批量查询，单条 SQL + GROUP BY。失败回退逐条。"""
        per_ticker: Dict[str, int] = {}
        try:
            with self.db_engine.connect() as conn:
                rows = conn.execute(
                    sa_text(
                        """
                        SELECT UPPER(COALESCE(cmetadata->>'ticker', '')) AS tk,
                               COUNT(*) AS cnt
                        FROM langchain_pg_embedding
                        WHERE UPPER(COALESCE(cmetadata->>'ticker', ''))
                              IN :tickers
                        GROUP BY tk
                        """
                    ),
                    {"tickers": tuple(tickers)},
                ).fetchall()
                for row in rows:
                    per_ticker[row[0]] = int(row[1])
        except Exception:
            # 回退逐条
            per_ticker = self._fallback_per_ticker(tickers)

        # 补零
        for t in tickers:
            per_ticker.setdefault(t, 0)
        total = sum(per_ticker.values())
        return per_ticker, total

    def _fallback_per_ticker(self, tickers: List[str]) -> Dict[str, int]:
        per_ticker: Dict[str, int] = {}
        with self.db_engine.connect() as conn:
            for ticker in tickers:
                try:
                    count = conn.execute(
                        sa_text(
                            """
                            SELECT COUNT(*) AS cnt
                            FROM langchain_pg_embedding
                            WHERE UPPER(COALESCE(cmetadata->>'ticker', '')) = :ticker
                            """
                        ),
                        {"ticker": ticker},
                    ).scalar()
                    per_ticker[ticker] = int(count or 0)
                except Exception:
                    pattern = f'%\\"{ticker}\\"%'
                    count = conn.execute(
                        sa_text(
                            """
                            SELECT COUNT(*) AS cnt
                            FROM langchain_pg_embedding
                            WHERE UPPER(CAST(cmetadata AS TEXT)) LIKE UPPER(:pattern)
                            """
                        ),
                        {"pattern": pattern},
                    ).scalar()
                    per_ticker[ticker] = int(count or 0)
        return per_ticker


# ====================================================================
# Layer 2: SemanticProbe (FastText)
# ====================================================================

# 意图标签 → 主分类映射（始终归一到 global/local）
_INTENT_TO_MAIN: Dict[str, str] = {
    "single_stock": "local",
    "macro": "global",
    "event": "local",
    "compare": "local",
    "vague": "local",
    "compound": "local",
    "doc_parse": "local",
    "unknown": "local",
}


class SemanticProbe:
    """
    Layer 2: 语义边界探测
    - 使用 FastText 小模型进行意图分类
    - 缺库或缺模型文件时自动降级：返回 unknown + 0.0
    """

    def __init__(self, model_path: str = "config/intent_classifier.bin") -> None:
        self.model = None
        self.available = False
        if not _HAS_FASTTEXT:
            logger.info("[SemanticProbe] fasttext 未安装，降级到 unknown")
            return
        try:
            import os
            if os.path.isfile(model_path):
                self.model = _fasttext.load_model(model_path)
                self.available = True
                logger.info(f"[SemanticProbe] 加载模型成功: {model_path}")
            else:
                logger.info(f"[SemanticProbe] 模型文件不存在: {model_path}，降级到 unknown")
        except Exception as exc:
            logger.warning(f"[SemanticProbe] 加载模型失败: {exc}，降级到 unknown")

    def probe(self, query: str) -> SemanticProbeResult:
        t0 = time.perf_counter()
        if not self.available or self.model is None:
            return SemanticProbeResult(
                intent="unknown",
                confidence=0.0,
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )
        try:
            labels, probs = self.model.predict(query, k=3)
            top_intents = [
                (label.replace("__label__", ""), float(prob))
                for label, prob in zip(labels, probs)
            ]
            intent = top_intents[0][0] if top_intents else "unknown"
            confidence = top_intents[0][1] if top_intents else 0.0
            return SemanticProbeResult(
                intent=intent,
                confidence=confidence,
                top_intents=top_intents,
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )
        except Exception as exc:
            logger.warning(f"[SemanticProbe] 推理失败: {exc}")
            return SemanticProbeResult(
                intent="unknown",
                confidence=0.0,
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )

    @staticmethod
    def map_intent_to_main(intent: str) -> str:
        """将细分意图映射到主分类 global/local。"""
        return _INTENT_TO_MAIN.get(intent, "local")


# ====================================================================
# Layer 3: CognitiveProbe (LLM 拆解)
# ====================================================================

class CognitiveProbe:
    """
    Layer 3: 认知解析探测
    - 仅当 SemanticProbe 输出 intent=compound 且 confidence > 0.7 时触发
    - 独立预算 (默认 1000ms)
    - 默认 disabled
    - 输出 execution_plan 仅落 state/trace，不驱动图执行
    """

    def __init__(
        self,
        llm: Any = None,
        timeout_ms: int = 1000,
        enabled: bool = False,
    ) -> None:
        self.llm = llm
        self.timeout_ms = max(100, int(timeout_ms))
        self.enabled = enabled

    def probe(
        self,
        query: str,
        atomic_result: Optional[AtomicProbeResult] = None,
    ) -> CognitiveProbeResult:
        t0 = time.perf_counter()
        if not self.enabled or self.llm is None:
            return CognitiveProbeResult(
                is_compound=False,
                reasoning="cognitive_probe_disabled",
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )

        try:
            entity_context = ""
            if atomic_result and atomic_result.entities:
                tickers = [e.ticker for e in atomic_result.entities]
                entity_context = f"\n已识别实体: {', '.join(tickers)}"

            prompt = (
                "你是查询拆解专家。判断以下查询是否为复合查询（需要多路检索），"
                "如果是，输出 JSON 格式的执行计划。\n"
                f"查询: {query}{entity_context}\n\n"
                "如果是复合查询，输出格式:\n"
                '[{"path":"sql|vector|graph|fts5","query_rewrite":"..."},...]\n'
                "如果是简单查询，输出: SIMPLE\n"
            )
            from langchain_core.messages import HumanMessage
            response = self.llm.invoke([HumanMessage(content=prompt)])
            raw = (response.content or "").strip()

            if raw.upper().startswith("SIMPLE"):
                return CognitiveProbeResult(
                    is_compound=False,
                    reasoning="llm_judged_simple",
                    elapsed_ms=int((time.perf_counter() - t0) * 1000),
                )

            import json
            steps_raw = json.loads(raw)
            steps = []
            if isinstance(steps_raw, list):
                for s in steps_raw[:5]:
                    if isinstance(s, dict):
                        steps.append(ExecutionStep(
                            path=str(s.get("path", "vector")),
                            query_rewrite=str(s.get("query_rewrite", query)),
                            params=s.get("params", {}),
                        ))
            return CognitiveProbeResult(
                is_compound=bool(steps),
                execution_plan=steps,
                reasoning="llm_decomposed",
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )
        except Exception as exc:
            logger.warning(f"[CognitiveProbe] 拆解失败: {exc}")
            return CognitiveProbeResult(
                is_compound=False,
                reasoning=f"cognitive_probe_error:{exc}",
                elapsed_ms=int((time.perf_counter() - t0) * 1000),
            )


# ====================================================================
# Orchestrator: 级联编排器
# ====================================================================

class CascadingProbeOrchestrator:
    """
    级联编排器：依次执行 Layer 1 → 2 → 3，带硬预算护栏。
    Layer 1+2 共享 budget_ms (默认 120ms)。
    Layer 3 有独立预算。
    """

    def __init__(
        self,
        atomic: Optional[AtomicProbe] = None,
        semantic: Optional[SemanticProbe] = None,
        cognitive: Optional[CognitiveProbe] = None,
        budget_ms: int = 120,
        layer_timeout_ms: int = 40,
    ) -> None:
        self.atomic = atomic
        self.semantic = semantic
        self.cognitive = cognitive
        self.budget_ms = max(20, int(budget_ms))
        self.layer_timeout_ms = max(10, int(layer_timeout_ms))

    @staticmethod
    def _run_with_timeout(
        fn: Callable[..., Any],
        timeout_ms: int,
        *args: Any,
    ) -> Tuple[bool, Any, Optional[str]]:
        with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
            future = executor.submit(fn, *args)
            try:
                result = future.result(timeout=max(10, timeout_ms) / 1000.0)
                return True, result, None
            except concurrent.futures.TimeoutError:
                return False, None, "timeout"
            except Exception as exc:
                return False, None, str(exc)

    def run(self, query: str, trace: List[str]) -> CascadingProbeResult:
        t_start = time.perf_counter()
        result = CascadingProbeResult()

        def _remaining() -> int:
            return self.budget_ms - int((time.perf_counter() - t_start) * 1000)

        # ---- Layer 1: Atomic ----
        if self.atomic and _remaining() > 0:
            timeout_ms = min(self.layer_timeout_ms, max(10, _remaining()))
            ok, layer_result, err = self._run_with_timeout(self.atomic.probe, timeout_ms, query)
            if ok:
                result.atomic = layer_result
                n_ent = len(result.atomic.entities)
                trace.append(f"cascade.L1.atomic:entities={n_ent}")
                if result.atomic.format_ids:
                    trace.append(f"cascade.L1.format_ids:{len(result.atomic.format_ids)}")
                if result.atomic.doc_parser_hint:
                    trace.append(f"cascade.L1.doc_hint:{result.atomic.doc_parser_hint}")
                if result.atomic.hard_route:
                    trace.append(f"cascade.L1.hard_route:{result.atomic.hard_route}")
                if result.atomic.graph_total_count > 0:
                    trace.append(f"cascade.L1.graph_count:{result.atomic.graph_total_count}")
            else:
                if err == "timeout":
                    result.timed_out_probes.append("atomic")
                    result.budget_exhausted = True
                    trace.append("cascade.L1.atomic:timeout")
                else:
                    result.probe_errors.append(f"atomic:{err}")
                    trace.append("cascade.L1.atomic:error")
                    logger.warning(f"[Orchestrator] Layer 1 失败: {err}")
        elif self.atomic:
            result.budget_exhausted = True
            trace.append("cascade.L1.budget_exhausted")

        # ---- Layer 2: Semantic ----
        if self.semantic and _remaining() > 0 and not result.budget_exhausted:
            timeout_ms = min(self.layer_timeout_ms, max(10, _remaining()))
            ok, layer_result, err = self._run_with_timeout(self.semantic.probe, timeout_ms, query)
            if ok:
                result.semantic = layer_result
                trace.append(
                    f"cascade.L2.semantic:{result.semantic.intent}"
                    f"@{result.semantic.confidence:.2f}"
                )
                if result.semantic.intent != "unknown" and result.semantic.confidence > 0.5:
                    result.cascade_layer_hit = 2
            else:
                if err == "timeout":
                    result.timed_out_probes.append("semantic")
                    result.budget_exhausted = True
                    trace.append("cascade.L2.semantic:timeout")
                else:
                    result.probe_errors.append(f"semantic:{err}")
                    trace.append("cascade.L2.semantic:error")
                    logger.warning(f"[Orchestrator] Layer 2 失败: {err}")
        elif self.semantic:
            result.budget_exhausted = True
            trace.append("cascade.L2.budget_exhausted")

        # ---- Layer 3: Cognitive (独立预算，条件触发) ----
        if (
            self.cognitive
            and self.cognitive.enabled
            and result.semantic.intent == "compound"
            and result.semantic.confidence > 0.7
        ):
            ok, layer_result, err = self._run_with_timeout(
                self.cognitive.probe,
                self.cognitive.timeout_ms,
                query,
                result.atomic,
            )
            if ok:
                result.cognitive = layer_result
                if result.cognitive.is_compound:
                    result.cascade_layer_hit = 3
                    trace.append(
                        f"cascade.L3.cognitive:steps={len(result.cognitive.execution_plan)}"
                    )
                else:
                    trace.append("cascade.L3.cognitive:simple")
            else:
                if err == "timeout":
                    result.timed_out_probes.append("cognitive")
                    trace.append("cascade.L3.cognitive:timeout")
                else:
                    result.probe_errors.append(f"cognitive:{err}")
                    trace.append("cascade.L3.cognitive:error")
                    logger.warning(f"[Orchestrator] Layer 3 失败: {err}")

        result.total_elapsed_ms = int((time.perf_counter() - t_start) * 1000)
        if result.total_elapsed_ms >= self.budget_ms:
            result.budget_exhausted = True
        return result


# ====================================================================
# 向后兼容：旧公共函数（内部委托新类）
# ====================================================================

def build_entity_lookup_probe(master_entities: Dict[str, Any]) -> Callable[[str], Dict[str, Any]]:
    """
    基于 master_entities 构建轻量实体探针。
    向后兼容：返回一个 callable(query) -> {"entities": [...]}。
    内部委托 AtomicProbe（无 db_engine，仅做实体查找）。
    """
    atomic = AtomicProbe(master_entities, db_engine=None)

    def entity_lookup(query: str) -> Dict[str, Any]:
        probe_result = atomic.probe(query)
        found = [
            {
                "ticker": e.ticker,
                "name": e.name,
                "sector": e.sector,
                "matched_text": e.matched_text,
                "is_m7": e.is_m7,
            }
            for e in probe_result.entities
        ]
        return {"entities": found}

    return entity_lookup


def build_graph_node_count_probe(db_engine: Any) -> Callable[[List[str], int], Dict[str, Any]]:
    """
    基于 PostgreSQL 的轻量计数探针。
    向后兼容：返回一个 callable(tickers, window_days) -> {...}。
    """
    if sa_text is None or db_engine is None:
        def _noop(tickers: List[str], window_days: int = 30) -> Dict[str, Any]:
            return {"total_count": 0, "per_ticker": {}, "time_filtered": False}
        return _noop

    def graph_node_count(tickers: List[str], window_days: int = 30) -> Dict[str, Any]:
        tickers = [str(t).upper().strip() for t in (tickers or []) if str(t).strip()]
        if not tickers:
            return {"total_count": 0, "per_ticker": {}, "time_filtered": False}

        per_ticker: Dict[str, int] = {}
        with db_engine.connect() as conn:
            for ticker in tickers[:5]:
                try:
                    count = conn.execute(
                        sa_text(
                            """
                            SELECT COUNT(*) AS cnt
                            FROM langchain_pg_embedding
                            WHERE UPPER(COALESCE(cmetadata->>'ticker', '')) = :ticker
                            """
                        ),
                        {"ticker": ticker},
                    ).scalar()
                    count = int(count or 0)
                except Exception:
                    pattern = f'%\\"{ticker}\\"%'
                    count = conn.execute(
                        sa_text(
                            """
                            SELECT COUNT(*) AS cnt
                            FROM langchain_pg_embedding
                            WHERE UPPER(CAST(cmetadata AS TEXT)) LIKE UPPER(:pattern)
                            """
                        ),
                        {"pattern": pattern},
                    ).scalar()
                    count = int(count or 0)
                per_ticker[ticker] = count

        total_count = sum(per_ticker.values())
        return {
            "total_count": total_count,
            "per_ticker": per_ticker,
            "time_filtered": False,
            "window_days": window_days,
        }

    return graph_node_count


# ====================================================================
# __all__
# ====================================================================

__all__ = [
    # 旧接口
    "build_entity_lookup_probe",
    "build_graph_node_count_probe",
    # 新类
    "AtomicProbe",
    "AtomicProbeResult",
    "SemanticProbe",
    "SemanticProbeResult",
    "CognitiveProbe",
    "CognitiveProbeResult",
    "CascadingProbeOrchestrator",
    "CascadingProbeResult",
    "EntityMatch",
    "ExecutionStep",
]
