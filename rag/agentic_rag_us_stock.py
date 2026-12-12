"""
美股投研 Agentic RAG - Phase 4 升级版 (v5.0)
集成 GlobalRetriever 实现宏观/策略型问题的主题社区检索

核心改进：
1. 引入 GlobalRetriever：TopicCluster 层面的主题社区检索
2. 智能意图引擎：判断 Global（宏观/策略）vs Local（细节/事实）
3. 双轨检索架构：
   - Global 路径：global_search_node → 结构化报告（thesis, consensus, divergence）
   - Local 路径：hybrid_retriever → 事实性碎片
4. 自动降级：GlobalRetriever 无结果时降级到 hybrid_retriever
"""
import os
import json
import re
import time
import logging
from typing import List, Dict, Any, Optional
from pathlib import Path
from dotenv import load_dotenv

# 导入 Intent Engine
from rag.intent_engine import create_intent_engine
# 导入 HybridRetriever
from rag.retrievers import (
    init_hybrid_retriever,
    hybrid_retriever,
    hybrid_multi_query_retriever
)
# 导入 Query Router（独立路由决策层）
from rag.query_router import QueryRouter
# 导入运行期 Answer Graders
from rag.answer_graders import grade_answer as run_answer_graders
from rag.harness.integrations import emit_run_summary_event
from rag.router_probes import (
    build_entity_lookup_probe,
    build_graph_node_count_probe,
    # v3 级联探测
    AtomicProbe,
    SemanticProbe,
    CognitiveProbe,
    CascadingProbeOrchestrator,
)
# 【Phase 4】导入 GlobalRetriever
from rag.global_retriever import GlobalRetriever

env_paths = [Path(__file__).parent.parent / ".env", Path(__file__).parent.parent.parent / ".env"]
for env_path in env_paths:
    if env_path.exists():
        try:
            load_dotenv(dotenv_path=env_path, override=False)
        except:
            pass
load_dotenv(override=False)

from langchain.tools import tool
from langchain_core.messages import HumanMessage, AIMessage
from rag.llm_factory import build_primary_llm
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode
from sqlalchemy import create_engine, text

# 针对 LangChain 依赖环境的优化
try:
    from langchain_postgres import PGVector
    USE_LANGCHAIN_POSTGRES = True
except ImportError:
    from langchain_community.vectorstores import PGVector
    USE_LANGCHAIN_POSTGRES = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Embeddings
# 默认仍走 NVIDIA（保持旧部署兼容）；EMBEDDING_PROVIDER=local 切到 OpenAI 兼容的本地服务
# （LM Studio / llama.cpp / vLLM），默认指向 Qwen3-Embedding-0.6B。
EMBEDDING_PROVIDER = (os.getenv("EMBEDDING_PROVIDER", "local") or "local").strip().lower()
if EMBEDDING_PROVIDER in {"local", "lmstudio", "llama_cpp", "openai_compatible"}:
    from rag.embeddings_local import OpenAICompatibleEmbeddings

    embeddings = OpenAICompatibleEmbeddings()
    logger.info(
        "[Embeddings] local provider: model=%s base_url=%s",
        embeddings.model,
        embeddings.base_url,
    )
else:
    embeddings = NVIDIAEmbeddings(
        model=os.getenv("NVIDIA_EMBEDDING_MODEL", "nvidia/nv-embedqa-e5-v5"),
        api_key=os.getenv("NVIDIA_API_KEY"),
        truncate="END"
    )

COLLECTION_NAME = os.getenv("COLLECTION_NAME", "financial-kb-qwen3")
DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

db_engine = create_engine(DATABASE_URL, pool_size=5, max_overflow=10)

# Master Entities 加载
MASTER_ENTITIES_PATH = Path(__file__).parent.parent / "config" / "master_entities.json"
master_entities = {"companies": []}
if MASTER_ENTITIES_PATH.exists():
    with open(MASTER_ENTITIES_PATH, 'r', encoding='utf-8') as f:
        master_entities = json.load(f)

_ambiguous_items = master_entities.get("ambiguous_ticker_contexts", []) or []
AMBIGUOUS_TICKERS = {
    str(item.get("ticker", "")).upper().strip()
    for item in _ambiguous_items
    if isinstance(item, dict) and str(item.get("ticker", "")).strip()
}
AMBIGUOUS_TICKER_KB = {
    str(item.get("ticker", "")).upper().strip(): item
    for item in _ambiguous_items
    if isinstance(item, dict) and str(item.get("ticker", "")).strip()
}

_CN_ALIAS_FALLBACK = {
    "NVDA": ["英伟达", "英偉達"],
    "AAPL": ["苹果", "蘋果"],
    "TSM": ["台积电", "台積電"],
    "MSFT": ["微软", "微軟"],
    "AMZN": ["亚马逊", "亞馬遜"],
    "META": ["脸书", "臉書"],
    "AMD": ["超威", "超微"],
}

entity_lookup = {}
for comp in master_entities.get("companies", []):
    ticker = comp.get("ticker", "").upper()
    name = comp.get("name", "").upper()
    all_names = set([ticker, name] + [a.upper() for a in comp.get("aliases", [])] + [a.upper() for a in _CN_ALIAS_FALLBACK.get(ticker, [])])
    # lookaround 边界，替代 \b，避免中文与英文/数字粘连漏匹配
    pattern = r"(?<![A-Za-z0-9])(" + "|".join([re.escape(n) for n in all_names]) + r")(?![A-Za-z0-9])"
    entity_lookup[ticker] = {"name": comp.get("name"), "regex": re.compile(pattern, re.IGNORECASE)}

def detect_entities_in_query_internal(query: str) -> List[Dict[str, str]]:
    # 优先复用 v3 AtomicProbe（含 CJK alias 修复）
    atomic = globals().get("_atomic_probe")
    if atomic is not None:
        try:
            result = atomic.probe(query)
            return [{"ticker": e.ticker, "name": e.name} for e in result.entities]
        except Exception as exc:
            logger.warning(f"[detect_entities_in_query_internal] AtomicProbe 失败，回退旧逻辑: {exc}")

    # 回退：旧 regex 方案（保持兼容）
    detected = []
    for ticker, info in entity_lookup.items():
        if info["regex"].search(query):
            detected.append({"ticker": ticker, "name": info["name"]})
    return detected

llm = build_primary_llm(
    deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
    deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
    deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
)


def confirm_ambiguous_tickers_with_llm(
    query: str,
    ambiguous_entities: List[Dict[str, Any]],
) -> Dict[str, Any]:
    """
    For ambiguous tickers, ask LLM once whether each mention really refers to listed company.
    Returns:
      {
        "confirmed_tickers": ["ON", ...],
        "reasoning": "..."
      }
    """
    if not ambiguous_entities:
        return {"confirmed_tickers": [], "reasoning": "no_ambiguous_entities"}

    candidates: List[Dict[str, Any]] = []
    for ent in ambiguous_entities:
        ticker = str(ent.get("ticker", "")).upper().strip()
        if not ticker:
            continue
        kb = AMBIGUOUS_TICKER_KB.get(ticker, {})
        candidates.append(
            {
                "ticker": ticker,
                "company_name": kb.get("company_name", ent.get("name", ticker)),
                "industry": kb.get("industry", ""),
                "trap_contexts": kb.get("trap_contexts", []),
            }
        )
    if not candidates:
        return {"confirmed_tickers": [], "reasoning": "no_valid_candidates"}

    prompt = f"""You are a strict financial query disambiguation checker.
Task: determine whether ambiguous ticker-like words in a query are actual listed-company mentions.

Return JSON ONLY:
{{
  "confirmed_tickers": ["TICKER1", "TICKER2"],
  "reasoning": "short reason"
}}

Rules:
1) Confirm only if there is explicit stock intent (ticker/symbol/US equity/company context).
2) If the word is likely plain English usage, do NOT confirm.
3) Be conservative: prefer false negative over false positive.

Query:
{query}

Candidates:
{json.dumps(candidates, ensure_ascii=False)}
"""
    try:
        resp = llm.invoke([HumanMessage(content=prompt)])
        text = (resp.content or "").strip()
        m = re.search(r"\{.*\}", text, re.DOTALL)
        raw = m.group(0) if m else text
        parsed = json.loads(raw)
        confirmed = [
            str(t).upper().strip()
            for t in (parsed.get("confirmed_tickers") or [])
            if str(t).strip()
        ]
        allowed = {
            str(c["ticker"]).upper().strip()
            for c in candidates
        }
        confirmed = [t for t in confirmed if t in allowed]
        return {
            "confirmed_tickers": confirmed,
            "reasoning": str(parsed.get("reasoning", ""))[:300],
        }
    except Exception as exc:
        logger.warning(f"[AmbiguousTickerGuard] LLM confirm failed: {exc}")
        return {"confirmed_tickers": [], "reasoning": f"llm_failed:{exc}"}

# 初始化 Intent Engine（用于查询意图识别和改写）
intent_engine = create_intent_engine()

# 初始化 HybridRetriever（Local 路径：事实性检索）
hybrid_retriever_instance = init_hybrid_retriever(
    llm=llm,
    collection_name=COLLECTION_NAME,
    database_url=DATABASE_URL,
    embeddings=embeddings,
    use_flashrank=True,
    use_llm_rerank=True,
    vector_k=10,
    bm25_k=10,
    final_k=5
)

# 【Phase 4】初始化 GlobalRetriever（Global 路径：主题社区检索）
try:
    global_retriever_instance = GlobalRetriever(
        enable_time_sensitive_update=True,
        time_window_days=14
    )
    logger.info("✅ GlobalRetriever 初始化成功")
except Exception as e:
    logger.warning(f"⚠️  GlobalRetriever 初始化失败: {e}")
    global_retriever_instance = None

# GlobalRetriever 熔断状态（进程内）
_GLOBAL_SEARCH_FAILURE_COUNT = 0
_GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL = 0.0
_GLOBAL_SEARCH_CIRCUIT_REASON = ""


def _is_global_search_circuit_open() -> bool:
    return time.time() < _GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL


def _trip_global_search_circuit(reason: str) -> None:
    global _GLOBAL_SEARCH_FAILURE_COUNT, _GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL, _GLOBAL_SEARCH_CIRCUIT_REASON
    _GLOBAL_SEARCH_FAILURE_COUNT += 1
    if _GLOBAL_SEARCH_FAILURE_COUNT >= GLOBAL_SEARCH_FAILURE_THRESHOLD:
        _GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL = time.time() + GLOBAL_SEARCH_COOLDOWN_SEC
        _GLOBAL_SEARCH_CIRCUIT_REASON = (reason or "unknown")[:300]
        logger.warning(
            "[GlobalRetriever] 熔断开启 %ss，reason=%s",
            GLOBAL_SEARCH_COOLDOWN_SEC,
            _GLOBAL_SEARCH_CIRCUIT_REASON,
        )


def _reset_global_search_circuit() -> None:
    global _GLOBAL_SEARCH_FAILURE_COUNT, _GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL, _GLOBAL_SEARCH_CIRCUIT_REASON
    _GLOBAL_SEARCH_FAILURE_COUNT = 0
    _GLOBAL_SEARCH_CIRCUIT_OPEN_UNTIL = 0.0
    _GLOBAL_SEARCH_CIRCUIT_REASON = ""


# ============================================================================
# 【Phase 4】定义 GlobalRetriever 工具
# ============================================================================

@tool
def global_search(query: str) -> str:
    """
    全局主题社区检索工具（用于宏观/策略型问题）

    适用场景：
    - 行业趋势分析（如"AI 芯片行业未来发展趋势"）
    - 供应链瓶颈研究（如"CoWoS 产能瓶颈对 2026 年的影响"）
    - 竞争格局分析（如"NVIDIA 与 AMD 在 AI 芯片领域的竞争格局"）
    - 投资主题研究（如"HBM 供给短缺的投资机会"）

    返回：结构化投资分析报告（包含 thesis, consensus, divergence, catalysts）
    """
    if _is_global_search_circuit_open():
        return json.dumps({
            "error": f"GlobalRetriever 熔断中: {_GLOBAL_SEARCH_CIRCUIT_REASON or 'temporary_unavailable'}",
            "fallback": "请使用 Local 检索",
            "query": query,
        }, ensure_ascii=False)

    if not global_retriever_instance:
        _trip_global_search_circuit("not_initialized")
        return json.dumps({
            "error": "GlobalRetriever 未初始化",
            "fallback": "请使用 Local 检索"
        }, ensure_ascii=False)

    success = False
    try:
        logger.info(f"[GlobalRetriever] 执行全局检索: {query}")
        result = global_retriever_instance.retrieve(
            query=query,
            top_k_clusters=3,
            enable_time_sensitive=True
        )

        # 检查是否找到相关社区
        if result['metadata']['cluster_count'] == 0:
            logger.warning(f"[GlobalRetriever] 未找到相关社区，建议降级到 Local 检索")
            return json.dumps({
                "error": "未找到相关主题社区",
                "fallback": "请使用 Local 检索",
                "query": query
            }, ensure_ascii=False)

        # 返回结构化结果
        payload = json.dumps({
            "report": result['report'],
            "clusters": result['clusters'],
            "metadata": result['metadata']
        }, ensure_ascii=False)
        success = True
        return payload

    except Exception as e:
        logger.error(f"[GlobalRetriever] 检索失败: {e}")
        _trip_global_search_circuit(str(e))
        return json.dumps({
            "error": str(e),
            "fallback": "请使用 Local 检索"
        }, ensure_ascii=False)

    finally:
        if success:
            _reset_global_search_circuit()


# ============================================================================
# 【Phase 4】查询类型分类（标签 + 正则解析，无 JSON 模式）
# ============================================================================

# 强制 GLOBAL 的关键词/短语：命中则直接返回 GLOBAL，不调用 LLM
GLOBAL_FORCE_PATTERNS = [
    r"2026\s*年\s*(的)?\s*影响",  # 如「2026 年的影响」「2026 年影响」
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
_GLOBAL_FORCE_REGEX = re.compile("|".join(GLOBAL_FORCE_PATTERNS), re.IGNORECASE)


def _parse_classification_from_response(response_text: str) -> Dict[str, Any]:
    """
    从模型返回的字符串中用正则提取 [TYPE: GLOBAL] 或 [TYPE: LOCAL] 及理由。
    不依赖 json.loads。
    """
    if not response_text or not response_text.strip():
        return {"query_type": "local", "reasoning": "模型无返回", "confidence": 0.5}

    text = response_text.strip()
    type_match = re.search(r"\[TYPE:\s*(GLOBAL|LOCAL)\s*\]", text, re.IGNORECASE)
    if type_match:
        query_type = type_match.group(1).lower()
    else:
        if re.search(r"\bGLOBAL\b", text, re.IGNORECASE):
            query_type = "global"
        elif re.search(r"\bLOCAL\b", text, re.IGNORECASE):
            query_type = "local"
        else:
            query_type = "local"

    reasoning = "分类理由未提取到"
    reason_match = re.search(r"(?:理由|原因|说明)\s*[：:]\s*(.+?)(?:\n|$)", text)
    if reason_match:
        reasoning = reason_match.group(1).strip()
    else:
        for line in text.splitlines():
            line = line.strip()
            if line and not re.match(r"\[TYPE:\s*(GLOBAL|LOCAL)\s*\]", line, re.IGNORECASE):
                reasoning = line[:200]
                break

    return {
        "query_type": query_type,
        "reasoning": reasoning,
        "confidence": 0.85,
    }


def classify_query_type(query: str) -> Dict[str, Any]:
    """
    使用 LLM 判断查询类型（标签式输出 + 正则解析，无 response_format/json_object）。

    - 强制对齐：命中「2026 年影响」「行业趋势」等短语时直接返回 GLOBAL。
    - 否则调用 LLM，要求回答中包含 [TYPE: GLOBAL] 或 [TYPE: LOCAL]，用正则解析。
    """
    if _GLOBAL_FORCE_REGEX.search(query):
        logger.info(f"[Query Classifier] 强制 GLOBAL（命中关键词）: {query[:50]}...")
        return {
            "query_type": "global",
            "reasoning": "查询包含宏观/趋势类关键词，强制使用全局检索",
            "confidence": 1.0,
        }

    prompt = f"""你是一位专业的查询分类专家。请判断以下用户查询属于哪种类型，并在回答中**必须**包含以下标签之一（仅选一个）：
- [TYPE: GLOBAL]  或  [TYPE: LOCAL]

**分类标准：**

1. **GLOBAL（宏观/策略型）** - 写 [TYPE: GLOBAL]
   - 关键词：趋势、格局、影响、机会、风险、瓶颈、竞争、供应链、投资逻辑、催化剂、2026年影响、行业趋势
   - 时间维度：未来预测、长期趋势
   - 示例：CoWoS 产能瓶颈对 2026 年的影响、AI 芯片行业竞争格局、HBM 供给短缺投资机会

2. **LOCAL（细节/事实型）** - 写 [TYPE: LOCAL]
   - 关键词：具体公司、财报、评级、目标价、产能数字、技术参数、某季度营收
   - 时间维度：历史数据、当前状态、特定季度
   - 示例：台积电 2024Q3 营收、高盛对英伟达最新评级、CoWoS 产能 2025 年增长多少

**用户查询：**
{query}

请在第一行写出标签 [TYPE: GLOBAL] 或 [TYPE: LOCAL]，下一行写「理由：」加简短说明。不要输出 JSON。
"""

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        raw = (response.content or "").strip()
        result = _parse_classification_from_response(raw)

        logger.info(f"[Query Classifier] 类型: {result['query_type']}, 理由: {result['reasoning'][:80]}...")
        return result
    except Exception as e:
        logger.error(f"[Query Classifier] 分类失败: {e}")
        return {
            "query_type": "local",
            "reasoning": f"分类失败，默认 Local: {e}",
            "confidence": 0.5,
        }


# 初始化 Query Router（将路由逻辑独立化，便于单独测试与验收）
router_mode = os.getenv("QUERY_ROUTER_MODE", "active").strip().lower() or "active"
entity_lookup_probe = build_entity_lookup_probe(master_entities)
graph_node_count_probe = build_graph_node_count_probe(db_engine)
# 检索反馈重路由（默认关闭，仅打标）
ENABLE_RETRIEVAL_FEEDBACK_ROUTING = (
    os.getenv("ENABLE_RETRIEVAL_FEEDBACK_ROUTING", "").strip().lower() in ("1", "true", "yes")
)
MAX_RETRIEVAL_RETRY = max(0, int(os.getenv("MAX_RETRIEVAL_RETRY", "1") or 1))
# 查询缓存开关（默认关闭，避免评估阶段被历史缓存短路）
ENABLE_RUNTIME_QUERY_CACHE = (
    os.getenv("ENABLE_RUNTIME_QUERY_CACHE", "").strip().lower() in ("1", "true", "yes")
)
# Global 检索熔断：失败后短时间内直接走 Local，减少无效 hop
GLOBAL_SEARCH_FAILURE_THRESHOLD = max(1, int(os.getenv("GLOBAL_SEARCH_FAILURE_THRESHOLD", "1") or 1))
GLOBAL_SEARCH_COOLDOWN_SEC = max(60, int(os.getenv("GLOBAL_SEARCH_COOLDOWN_SEC", "300") or 300))

def _safe_float_env(name: str, default: float = 0.0) -> float:
    try:
        return float(os.getenv(name, str(default)) or default)
    except (TypeError, ValueError):
        return default


# ── 运行期 Grader 配置 ──────────────────────────────────────
ENABLE_RUNTIME_GRADING = (
    os.getenv("ENABLE_RUNTIME_GRADING", "true").strip().lower() in ("1", "true", "yes")
)
GRADER_THRESHOLDS = {
    "relevance": _safe_float_env("GRADER_THRESHOLD_RELEVANCE", 0.5),
    "faithfulness": _safe_float_env("GRADER_THRESHOLD_FAITHFULNESS", 0.7),
    "completeness": _safe_float_env("GRADER_THRESHOLD_COMPLETENESS", 0.6),
}
GRADER_RETRY_BUDGET = max(0, int(os.getenv("GRADER_RETRY_BUDGET", "1") or 1))

# 可配置 token 成本（USD / 1K tokens）
TOKEN_COST_INPUT_PER_1K_USD = _safe_float_env("TOKEN_COST_INPUT_PER_1K_USD", 0.0)
TOKEN_COST_OUTPUT_PER_1K_USD = _safe_float_env("TOKEN_COST_OUTPUT_PER_1K_USD", 0.0)

# v3 级联探测初始化（AtomicProbe + SemanticProbe + CognitiveProbe）
_INTENT_MODEL_PATH = str(Path(__file__).parent.parent / "config" / "intent_classifier.bin")
_atomic_probe = AtomicProbe(master_entities, db_engine=db_engine)
_semantic_probe = SemanticProbe(model_path=_INTENT_MODEL_PATH)
_cognitive_probe = CognitiveProbe(
    llm=llm,
    timeout_ms=1000,
    enabled=os.getenv("ENABLE_COGNITIVE_PROBE", "").lower() in ("1", "true", "yes"),
)
_probe_orchestrator = CascadingProbeOrchestrator(
    atomic=_atomic_probe,
    semantic=_semantic_probe,
    cognitive=_cognitive_probe,
    budget_ms=120,
)

query_router = QueryRouter(
    intent_engine=intent_engine,
    classifier=classify_query_type,
    global_force_patterns=GLOBAL_FORCE_PATTERNS,
    # 旧接口保留作为后备
    entity_lookup_probe=entity_lookup_probe,
    graph_node_count_probe=graph_node_count_probe,
    enable_probes=True,
    probe_timeout_ms=50,
    max_probe_budget_ms=120,
    mode=router_mode,
    # v3 注入 orchestrator（优先使用级联探测）
    probe_orchestrator=_probe_orchestrator,
    ambiguous_ticker_validator=confirm_ambiguous_tickers_with_llm,
    ambiguous_tickers=sorted(AMBIGUOUS_TICKERS),
    enable_ambiguous_ticker_guard=os.getenv("ENABLE_AMBIGUOUS_TICKER_GUARD", "true").strip().lower() in ("1", "true", "yes"),
)


# ============================================================================
# 核心节点定义
# ============================================================================

def _init_or_get_metrics(state: Dict[str, Any], trace_id: Optional[str] = None) -> Dict[str, Any]:
    raw = state.get("observability_metrics")
    if isinstance(raw, dict):
        metrics = dict(raw)
        metrics.setdefault("latency_ms", {})
        metrics.setdefault("token_usage", {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "events": [],
        })
        metrics.setdefault("retrieval", {
            "is_empty_retrieval": False,
            "last_doc_count": 0,
            "has_structured_facts": False,
            "retry_count": int(state.get("retry_count", 0) or 0),
        })
        metrics.setdefault("cost", {
            "input_price_per_1k_usd": TOKEN_COST_INPUT_PER_1K_USD,
            "output_price_per_1k_usd": TOKEN_COST_OUTPUT_PER_1K_USD,
            "estimated_total_usd": 0.0,
        })
        return metrics

    return {
        "trace_id": trace_id or state.get("trace_id"),
        "request_start_ms": int(time.time() * 1000),
        "latency_ms": {},
        "token_usage": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "events": [],
        },
        "retrieval": {
            "is_empty_retrieval": False,
            "last_doc_count": 0,
            "has_structured_facts": False,
            "retry_count": int(state.get("retry_count", 0) or 0),
        },
        "cost": {
            "input_price_per_1k_usd": TOKEN_COST_INPUT_PER_1K_USD,
            "output_price_per_1k_usd": TOKEN_COST_OUTPUT_PER_1K_USD,
            "estimated_total_usd": 0.0,
        },
    }


def _record_latency(metrics: Dict[str, Any], key: str, value_ms: int) -> None:
    latency = metrics.setdefault("latency_ms", {})
    latency[key] = int(max(0, value_ms))


def _extract_token_usage(message: Any) -> Dict[str, int]:
    """
    兼容不同 provider 的 token 使用字段：
    - message.usage_metadata: input_tokens/output_tokens/total_tokens
    - message.response_metadata.token_usage: prompt_tokens/completion_tokens/total_tokens
    """
    prompt_tokens = 0
    completion_tokens = 0
    total_tokens = 0

    usage_meta = getattr(message, "usage_metadata", None)
    if isinstance(usage_meta, dict):
        prompt_tokens = int(usage_meta.get("input_tokens", 0) or 0)
        completion_tokens = int(usage_meta.get("output_tokens", 0) or 0)
        total_tokens = int(usage_meta.get("total_tokens", 0) or 0)

    if total_tokens <= 0:
        response_meta = getattr(message, "response_metadata", None)
        if isinstance(response_meta, dict):
            token_usage = response_meta.get("token_usage", {}) or {}
            prompt_tokens = int(token_usage.get("prompt_tokens", prompt_tokens) or prompt_tokens)
            completion_tokens = int(token_usage.get("completion_tokens", completion_tokens) or completion_tokens)
            total_tokens = int(token_usage.get("total_tokens", 0) or 0)

    if total_tokens <= 0:
        total_tokens = max(0, prompt_tokens + completion_tokens)

    return {
        "prompt_tokens": max(0, prompt_tokens),
        "completion_tokens": max(0, completion_tokens),
        "total_tokens": max(0, total_tokens),
    }


def _append_token_usage(metrics: Dict[str, Any], source: str, usage: Dict[str, int]) -> None:
    token_usage = metrics.setdefault("token_usage", {
        "prompt_tokens": 0,
        "completion_tokens": 0,
        "total_tokens": 0,
        "events": [],
    })
    token_usage["prompt_tokens"] = int(token_usage.get("prompt_tokens", 0) or 0) + int(usage.get("prompt_tokens", 0) or 0)
    token_usage["completion_tokens"] = int(token_usage.get("completion_tokens", 0) or 0) + int(usage.get("completion_tokens", 0) or 0)
    token_usage["total_tokens"] = int(token_usage.get("total_tokens", 0) or 0) + int(usage.get("total_tokens", 0) or 0)
    events = token_usage.setdefault("events", [])
    events.append({"source": source, **usage})


def _finalize_metrics(metrics: Dict[str, Any]) -> Dict[str, Any]:
    now_ms = int(time.time() * 1000)
    start_ms = int(metrics.get("request_start_ms", now_ms) or now_ms)
    _record_latency(metrics, "total_ms", now_ms - start_ms)

    token_usage = metrics.get("token_usage", {}) or {}
    prompt_tokens = int(token_usage.get("prompt_tokens", 0) or 0)
    completion_tokens = int(token_usage.get("completion_tokens", 0) or 0)

    est_cost = (prompt_tokens / 1000.0) * TOKEN_COST_INPUT_PER_1K_USD + (
        completion_tokens / 1000.0
    ) * TOKEN_COST_OUTPUT_PER_1K_USD
    metrics["cost"] = {
        "input_price_per_1k_usd": TOKEN_COST_INPUT_PER_1K_USD,
        "output_price_per_1k_usd": TOKEN_COST_OUTPUT_PER_1K_USD,
        "estimated_total_usd": round(est_cost, 8),
    }
    return metrics


def _append_telemetry_record(record: Dict[str, Any]) -> None:
    """将单次请求指标追加写入本地 JSONL。"""
    telemetry_path = Path(__file__).parent.parent / "config" / "rag_telemetry.jsonl"
    try:
        telemetry_path.parent.mkdir(parents=True, exist_ok=True)
        with open(telemetry_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as exc:
        logger.warning(f"[Metrics] 写入 telemetry 失败: {exc}")


def _build_tool_call_message(tool_name: str, args: Dict[str, Any]) -> AIMessage:
    """
    构造可被 ToolNode 消费的 AIMessage，避免依赖 LLM 产出 tool_calls。
    """
    call_id = f"call_{tool_name}_{int(time.time() * 1000)}"
    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": tool_name,
                "args": args,
                "id": call_id,
                "type": "tool_call",
            }
        ],
    )


def _is_invalid_cached_answer(cached_answer: Optional[str]) -> bool:
    """
    过滤明显被污染的缓存（例如把意图 JSON 当成答案写入缓存）。
    """
    text = (cached_answer or "").strip()
    if not text:
        return True
    if text.startswith("{") and text.endswith("}"):
        markers = ["intent_type", "clean_query", "query_type", "confidence"]
        if any(marker in text for marker in markers):
            return True
    return False


def _requires_fresh_retrieval(clean_query: str) -> bool:
    """
    对需要引用证据/时效数据的问题，命中缓存也优先重检索。
    """
    q = (clean_query or "").strip()
    if not q:
        return False
    patterns = [
        r"最新",
        r"load_time",
        r"请引用",
        r"引用具体",
        r"文档中有提到",
        r"过去\s*[一二三四五六七八九十\d]+\s*个?\s*季度",
        r"毛利率",
    ]
    for pattern in patterns:
        if re.search(pattern, q, re.IGNORECASE):
            return True
    return False


def _dedupe_keep_order(items: List[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for item in items:
        key = (item or "").strip()
        if not key:
            continue
        norm = key.lower()
        if norm in seen:
            continue
        seen.add(norm)
        out.append(key)
    return out


def _extract_tickers_from_probe_signals(probe_signals: Optional[Dict[str, Any]]) -> List[str]:
    entities = (probe_signals or {}).get("entities", []) if isinstance(probe_signals, dict) else []
    tickers: List[str] = []
    for ent in entities:
        if not isinstance(ent, dict):
            continue
        ticker = str(ent.get("ticker", "")).upper().strip()
        if ticker:
            tickers.append(ticker)
    return _dedupe_keep_order(tickers)


def _needs_entity_clarification(clean_query: str, probe_signals: Optional[Dict[str, Any]]) -> bool:
    """
    缺主体时优先澄清，不进入检索。
    """
    q = (clean_query or "").strip()
    if not q:
        return False

    # 已有实体则不澄清
    if _extract_tickers_from_probe_signals(probe_signals):
        return False

    # 主语缺失指代词（中文为主）
    pronoun_patterns = [
        r"该公司",
        r"这家公司",
        r"这个公司",
        r"该企业",
        r"这家企业",
        r"该股",
        r"这只股票",
        r"其毛利率",
        r"它的毛利率",
        r"\bthe company\b",
        r"\bthis company\b",
    ]
    if not any(re.search(p, q, re.IGNORECASE) for p in pronoun_patterns):
        return False

    # 只在明显财务/公司问题中触发澄清
    finance_patterns = [
        r"毛利率|净利率|营业利润率|营收|收入|EPS|每股收益|估值|目标价|财报|季度|Q[1-4]",
        r"gross margin|operating margin|revenue|earnings|eps|quarter",
    ]
    return any(re.search(p, q, re.IGNORECASE) for p in finance_patterns)


def _build_entity_clarification_prompt() -> str:
    return (
        "当前问题缺少明确公司主体。请补充公司名称或Ticker（例如：NVDA、AAPL、SNDK），"
        "我再给出过去三个季度的毛利率波动与出处。"
    )


def _is_financial_metric_query(clean_query: str) -> bool:
    q = (clean_query or "").strip()
    if not q:
        return False
    patterns = [
        r"毛利率|净利率|营业利润率|营收|收入|利润|EPS|每股收益|指引|估值|目标价",
        r"gross margin|operating margin|revenue|earnings|eps|guidance|valuation|target price",
    ]
    return any(re.search(p, q, re.IGNORECASE) for p in patterns)


def _extract_time_window_hint(clean_query: str) -> str:
    q = (clean_query or "").strip()
    if re.search(r"过去\s*(三|3)\s*个?\s*季度", q):
        return "过去3个季度"
    if re.search(r"过去\s*(四|4)\s*个?\s*季度", q):
        return "过去4个季度"
    if re.search(r"最新|最近", q):
        return "最近季度"
    return "近3个季度"


def _build_metric_constraint_queries(clean_query: str, tickers: List[str]) -> List[str]:
    if not tickers:
        return []
    q = (clean_query or "").strip()
    time_hint = _extract_time_window_hint(q)
    constrained: List[str] = []
    for ticker in tickers[:2]:
        constrained.append(f"{ticker} {time_hint} 毛利率 营收 EPS 财报 10-Q")
        constrained.append(f"{ticker} gross margin revenue EPS {time_hint} earnings")
    constrained.append(q)
    return _dedupe_keep_order(constrained)

def query_gen(state: "AgenticRAGState"):
    """
    【Phase 4 升级】查询生成节点

    流程：
    1. 调用 intent_engine 进行意图识别和查询改写
    2. 【新增】使用 LLM 判断查询类型（Global vs Local）
    3. 根据类型选择检索工具：
       - Global → global_search_node
       - Local → hybrid_retriever
    4. 如果命中缓存，直接跳过检索
    """
    user_input = state["messages"][-1].content
    chat_history = state["messages"][:-1] if len(state["messages"]) > 1 else []

    logger.info(f"[Query Router] 处理用户查询: {user_input}")
    t_decide = time.perf_counter()
    decision = query_router.decide(
        user_input=user_input,
        chat_history=chat_history,
        enable_memory=ENABLE_RUNTIME_QUERY_CACHE,
        enable_rerank=True,
    )
    decide_ms = int((time.perf_counter() - t_decide) * 1000)
    decision_state = decision.to_state()
    metrics = _init_or_get_metrics(state, trace_id=decision_state.get("trace_id"))
    _record_latency(metrics, "router_decide_ms", decide_ms)

    clean_query = (decision.clean_query or user_input).strip()
    route_target = decision.route_target
    probe_signals = decision_state.get("probe_signals") if isinstance(decision_state, dict) else {}

    if route_target == "cache":
        cache_forced_bypass = not ENABLE_RUNTIME_QUERY_CACHE
        if cache_forced_bypass:
            logger.info("[Query Router] 运行时缓存关闭，绕过缓存进入检索")
        if (
            cache_forced_bypass
            or _is_invalid_cached_answer(decision.cached_answer)
            or _requires_fresh_retrieval(clean_query)
        ):
            logger.warning("[Query Router] 命中缓存但需强制重检索（缓存关闭/缓存污染/时效引用类问题）")
            route_target = "local"
            decision_state.update(
                {
                    "route_target": "local",
                    "query_type": "local",
                    "use_cache": False,
                    "cached_answer": None,
                    "strategy": "cache_bypass_or_freshness_guard",
                    "primary_path": "hybrid",
                }
            )
        else:
            logger.info("[Query Router] 命中缓存，跳过检索")
            return {
                "messages": [AIMessage(content="[CACHE_HIT]")],
                "observability_metrics": metrics,
                **decision_state,
            }

    if _needs_entity_clarification(clean_query, probe_signals):
        clarify_prompt = _build_entity_clarification_prompt()
        logger.info("[Router] 缺少明确实体，触发澄清分支")
        decision_state.update(
            {
                "needs_clarification": True,
                "clarification_prompt": clarify_prompt,
                "route_target": "clarify",
                "query_type": "clarify",
                "use_cache": False,
                "cached_answer": None,
                "strategy": "entity_clarification_required",
            }
        )
        return {
            "messages": [AIMessage(content="[NEED_ENTITY_CLARIFICATION]")],
            "observability_metrics": metrics,
            **decision_state,
        }

    if route_target == "structured":
        # 不构造检索 tool_call：直接交给 structured_query 节点，避免被后面的 local 分支覆盖。
        logger.info("[Router] 查询类型: Structured，走只读 NL→SQL 通道")
        decision_state.update(
            {
                "route_target": "structured",
                "query_type": "structured",
                "primary_path": "structured",
                "strategy": "structured_routed",
            }
        )
        return {
            "observability_metrics": metrics,
            **decision_state,
        }

    if route_target == "global":
        if _is_global_search_circuit_open():
            logger.warning(
                "[Router] GlobalRetriever 熔断中，当前请求直接降级 Local: %s",
                _GLOBAL_SEARCH_CIRCUIT_REASON,
            )
            route_target = "local"
            decision_state.update(
                {
                    "route_target": "local",
                    "query_type": "local",
                    "strategy": "global_circuit_bypass_to_local",
                    "fallback_to_local": True,
                }
            )
        else:
            logger.info("[Router] 查询类型: Global，使用 GlobalRetriever")
            t_dispatch = time.perf_counter()
            tool_call_msg = _build_tool_call_message("global_search", {"query": clean_query})
            _record_latency(metrics, "global_tool_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))
            return {
                "messages": [tool_call_msg],
                "observability_metrics": metrics,
                **decision_state,
            }

    logger.info("[Router] 查询类型: Local，使用 HybridRetriever")
    rewritten_queries = list(decision.rewritten_queries or [clean_query])
    if decision.primary_path == "fts5":
        fts5_rewrite = (
            decision.path_params.get("fts5", {}).get("query_rewrite")
            if isinstance(decision.path_params, dict) else None
        )
        if fts5_rewrite and fts5_rewrite not in rewritten_queries:
            rewritten_queries = [fts5_rewrite] + rewritten_queries

    if _is_financial_metric_query(clean_query):
        tickers = _extract_tickers_from_probe_signals(probe_signals)
        if not tickers:
            detected = detect_entities_in_query_internal(clean_query)
            tickers = _dedupe_keep_order(
                [str(item.get("ticker", "")).upper().strip() for item in detected if isinstance(item, dict)]
            )
        if tickers:
            metric_queries = _build_metric_constraint_queries(clean_query, tickers)
            rewritten_queries = _dedupe_keep_order(metric_queries + rewritten_queries)
            decision_state["retrieval_constraints"] = {
                "mode": "financial_metric",
                "tickers": tickers[:2],
                "time_window_hint": _extract_time_window_hint(clean_query),
            }

    rewritten_queries = _dedupe_keep_order(rewritten_queries)
    decision_state["rewritten_queries"] = rewritten_queries
    decision_state["clean_query"] = clean_query
    decision_state["route_target"] = "local"
    decision_state["query_type"] = "local"

    if len(rewritten_queries) > 1:
        t_dispatch = time.perf_counter()
        tool_call_msg = _build_tool_call_message(
            "hybrid_multi_query_retriever",
            {"queries": rewritten_queries},
        )
        _record_latency(metrics, "local_tool_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))
    else:
        t_dispatch = time.perf_counter()
        tool_call_msg = _build_tool_call_message("hybrid_retriever", {"query": clean_query})
        _record_latency(metrics, "local_tool_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))

    return {
        "messages": [tool_call_msg],
        "observability_metrics": metrics,
        **decision_state,
    }


# ---------------------------------------------------------------------------
# 结构化查询（NL→SQL）节点
#
# 只读、可审计：成功直接出答案；拒答/失败回落 local 检索，不编造数值。
# 规划器默认 rules（确定性），可用 STRUCTURED_PLANNER=llm 切换。
# ---------------------------------------------------------------------------
_STRUCTURED_ENGINE = None

# 出答案前的两道守卫（不改冻结的 nlq_planner，只在路由层拦截可疑答案）：
# 1) 问的是指标值，规划器却走了 count_rows → 形如"记录数：52 条"，明显答非所问；
# 2) 最新交易日的成交额/成交量是 0.0 → 可能是缺数据，不能当"零成交"报出去。
_STRUCTURED_COUNT_HINT = re.compile(r"(多少[条只个家项]|几只|几家|多少个|数量|记录数|条数)")
_STRUCTURED_ZERO_FIELDS = ("amount", "volume", "成交额", "成交量")
_STRUCTURED_LATEST_HINT = re.compile(r"(今天|今日|最新|现在|当前|刚刚)")


def _structured_answer_guard(question: str, answer) -> str:
    """返回可疑原因；空串表示可以出答案。"""
    plan = getattr(answer, "plan", None) or {}
    shape = str(plan.get("shape", "") or "") if isinstance(plan, dict) else ""
    if shape == "count" and not _STRUCTURED_COUNT_HINT.search(question):
        return "planner_shape_mismatch"

    rows = getattr(answer, "rows", None) or []
    if rows and _STRUCTURED_LATEST_HINT.search(question):
        first = rows[0] if isinstance(rows[0], dict) else {}
        for key, value in first.items():
            if not isinstance(key, str):
                continue
            if not any(token in key.lower() for token in _STRUCTURED_ZERO_FIELDS):
                continue
            if isinstance(value, (int, float)) and float(value) == 0.0:
                return "zero_value_suspect"
    return ""


def _get_structured_engine():
    global _STRUCTURED_ENGINE
    if _STRUCTURED_ENGINE is None:
        from rag.nlq_planner import NLQueryEngine

        planner = (os.getenv("STRUCTURED_PLANNER", "rules") or "rules").strip().lower()
        _STRUCTURED_ENGINE = NLQueryEngine(planner=planner if planner in {"rules", "llm", "auto"} else "rules")
    return _STRUCTURED_ENGINE


def structured_query_node(state: "AgenticRAGState"):
    """执行只读 NL→SQL 查询；成功直接出答案，失败回落 local。"""
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    question = (state.get("clean_query") or "").strip()
    if not question:
        messages = state.get("messages") or []
        question = str(getattr(messages[0], "content", "")) if messages else ""

    t0 = time.perf_counter()
    answer = None
    engine_error = ""
    try:
        answer = _get_structured_engine().answer(question)
    except Exception as exc:  # noqa: BLE001 —— 引擎异常不阻断主链路
        engine_error = f"{type(exc).__name__}: {exc}"
        logger.warning("[StructuredQuery] 引擎异常，回落 local: %s", engine_error)
    _record_latency(metrics, "structured_query_ms", int((time.perf_counter() - t0) * 1000))

    guard_reason = ""
    if answer is not None and answer.status == "ok" and answer.answer_text:
        guard_reason = _structured_answer_guard(question, answer)
        if guard_reason:
            logger.warning("[StructuredQuery] 答案可疑（%s），回落 local: %s", guard_reason, answer.answer_text[:80])

    if answer is not None and answer.status == "ok" and answer.answer_text and not guard_reason:
        payload = {
            "status": answer.status,
            "reason": answer.reason,
            "metric": answer.metric,
            "table": answer.table,
            "as_of": answer.as_of,
            "row_count": answer.row_count,
            "sql": answer.sql,
            "attempts": answer.attempts,
            "latency_ms": answer.latency_ms,
        }
        logger.info(
            "[StructuredQuery] 命中 metric=%s table=%s rows=%s",
            answer.metric, answer.table, answer.row_count,
        )
        return {
            "messages": [AIMessage(content=answer.answer_text)],
            "observability_metrics": metrics,
            "structured_answer": payload,
            "route_target": "structured",
            "query_type": "structured",
            "primary_path": "structured",
            "strategy": "structured_sql",
        }

    payload = {
        "status": "guarded" if guard_reason else getattr(answer, "status", "error"),
        "reason": guard_reason or getattr(answer, "reason", "") or engine_error or "unknown",
        "metric": getattr(answer, "metric", ""),
        "table": getattr(answer, "table", ""),
        "attempts": getattr(answer, "attempts", 0),
        "latency_ms": getattr(answer, "latency_ms", 0.0),
    }
    logger.info(
        "[StructuredQuery] 未出答案（%s: %s），回落 local 检索",
        payload["status"], payload["reason"],
    )
    t_dispatch = time.perf_counter()
    tool_call_msg = _build_tool_call_message("hybrid_retriever", {"query": question})
    _record_latency(metrics, "structured_fallback_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))
    return {
        "messages": [tool_call_msg],
        "observability_metrics": metrics,
        "structured_answer": payload,
        "fallback_to_local": True,
        "route_target": "local",
        "query_type": "local",
        "strategy": f"structured_fallback:{payload['status']}",
    }


def route_after_structured(state: "AgenticRAGState") -> str:
    """结构化通道出答案 → 直接发布；拒答/失败 → local 检索。"""
    return "retriever" if state.get("fallback_to_local") else "publish_summary"


def global_search_node(state: "AgenticRAGState"):
    """
    【Phase 4】全局检索节点（执行 global_search 工具）

    处理 GlobalRetriever 的返回结果：
    1. 如果找到相关社区 → 返回结构化报告
    2. 如果未找到（error/fallback）→ 设置降级标记，路由到 hybrid_retriever
    """
    # 从 messages 中提取 global_search 的调用结果
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    t_global_post = time.perf_counter()
    tool_messages = [m for m in state["messages"] if m.type == "tool"]

    if not tool_messages:
        logger.error("[GlobalSearchNode] 未找到工具调用结果")
        return {
            "messages": [],
            "fallback_to_local": True,
            "observability_metrics": metrics,
        }

    result_json = _coerce_tool_content_to_text(tool_messages[-1].content)
    route_decision = query_router.decide_after_global_tool(result_json)

    if route_decision.fallback_to_local:
        logger.warning("[GlobalSearchNode] GlobalRetriever 无结果，降级到 Local 检索")
        logger.warning(f"   原因: {route_decision.reason}")
        clean_query = state.get("clean_query", state["messages"][0].content)
        t_dispatch = time.perf_counter()
        tool_call_msg = _build_tool_call_message("hybrid_retriever", {"query": clean_query})
        _record_latency(metrics, "global_post_route_ms", int((time.perf_counter() - t_global_post) * 1000))
        _record_latency(metrics, "global_fallback_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))
        return {
            "messages": [tool_call_msg],
            "observability_metrics": metrics,
            **route_decision.to_state(),
            "strategy": "global_fallback_to_local",
        }

    logger.info("[GlobalSearchNode] 成功获取全局报告")
    metadata = route_decision.global_metadata
    logger.info(f"   匹配社区数: {metadata.get('cluster_count', 0)}")
    logger.info(f"   高时效性社区: {metadata.get('high_sensitivity_count', 0)}")
    _record_latency(metrics, "global_post_route_ms", int((time.perf_counter() - t_global_post) * 1000))
    return {
        "messages": tool_messages,
        "observability_metrics": metrics,
        **route_decision.to_state(),
    }


def route_after_tools(state: "AgenticRAGState") -> str:
    """
    【Phase 4】工具调用后的路由

    路由逻辑：
    1. 如果 fallback_to_local=True → retriever（降级到 Local 检索）
    2. 否则 → respond（生成最终答案）
    """
    if state.get("fallback_to_local"):
        logger.info("[Router] GlobalRetriever 降级，重新调用 HybridRetriever")
        return "retriever"

    return "respond"


def _coerce_tool_content_to_text(content: Any) -> str:
    """将 ToolMessage.content 统一转换为文本，兼容 list/dict/str。"""
    if content is None:
        return ""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join([_coerce_tool_content_to_text(x) for x in content])
    if isinstance(content, dict):
        try:
            return json.dumps(content, ensure_ascii=False)
        except Exception:
            return str(content)
    return str(content)


def _assess_context_evidence_coverage(context: str) -> Dict[str, Any]:
    text = context or ""
    source_hits = re.findall(r"\[来源:\s*([^\]\n]+)\]", text)
    has_source = len(source_hits) > 0
    has_number = bool(re.search(r"[$¥€]?\d[\d,]*(?:\.\d+)?%?", text))
    has_time = bool(
        re.search(r"\b20\d{2}[-/\.]\d{1,2}[-/\.]\d{1,2}\b", text)
        or re.search(r"\b\d{6,8}\b", text)  # e.g. 260327 / 20260327
        or re.search(r"\b(?:jan|january|feb|february|mar|march|apr|april|may|jun|june|jul|july|aug|august|sep|sept|september|oct|october|nov|november|dec|december)\b", text.lower())
        or ("observation_time" in text)
        or ("publish_date_iso" in text)
    )
    return {
        "has_source": has_source,
        "has_number": has_number,
        "has_time": has_time,
        "source_count": len(source_hits),
        "sample_sources": source_hits[:3],
    }


def _extract_source_time_refs(context: str, limit: int = 3) -> List[str]:
    """
    从检索上下文里抽取最小可引用的“来源+时间锚点”片段。
    """
    text = context or ""
    refs: List[str] = []
    source_matches = re.findall(r"\[来源:\s*([^\]\n]+)\]", text)
    date_matches = re.findall(r"\b20\d{2}[-/\.]\d{1,2}[-/\.]\d{1,2}\b", text)
    if source_matches and date_matches:
        for i, src in enumerate(source_matches[:limit]):
            date = date_matches[min(i, len(date_matches) - 1)]
            refs.append(f"{src.strip()} | {date}")
        return refs

    # 兼容 metadata json 形式
    src2 = re.findall(r'"source"\s*:\s*"([^"]+)"', text)
    pub2 = re.findall(r'"publish_date_iso"\s*:\s*"([^"]+)"', text)
    if src2:
        for i, src in enumerate(src2[:limit]):
            date = pub2[min(i, len(pub2) - 1)] if pub2 else "observation_time"
            refs.append(f"{src.strip()} | {date}")
    return refs


def _has_temporal_untrusted_context(context: str) -> bool:
    text = (context or "").lower()
    return ('"temporal_untrusted": true' in text) or ("temporal_untrusted=true" in text)


def _build_insufficient_evidence_answer(coverage: Dict[str, Any]) -> str:
    missing = []
    if not coverage.get("has_source"):
        missing.append("来源")
    if not coverage.get("has_time"):
        missing.append("时间锚点")
    if not coverage.get("has_number"):
        missing.append("关键数值")
    missing_text = "、".join(missing) if missing else "关键字段"
    sample_sources = coverage.get("sample_sources") or []
    source_hint = f"已检索来源示例：{'; '.join(sample_sources)}" if sample_sources else "未检索到可用来源条目。"
    return (
        "证据不足，暂不输出总结性结论。\n"
        f"缺失字段：{missing_text}。\n"
        f"{source_hint}\n"
        "请补充包含明确来源、时间和数字的上下文后再回答。"
    )


def _append_minimum_citation_note(answer: str, refs: List[str], temporal_untrusted: bool) -> str:
    content = (answer or "").rstrip()
    if refs:
        content += "\n\n引用锚点: " + " ; ".join(refs[:2])
    if temporal_untrusted and "时间可信度受限" not in content:
        content += "\n时间可信度受限：本次证据包含放宽时间窗或缺失 observation_time 的片段。"
    return content


def retrieval_feedback_node(state: "AgenticRAGState"):
    """
    检索反馈节点（Phase 2 第一批）
    - 计算 retrieved_doc_count / has_structured_facts
    - 调用 QueryRouter.evaluate_retrieval_feedback
    - 默认仅记录反馈，不自动重路由
    """
    t_feedback = time.perf_counter()
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    tool_messages = [m for m in state.get("messages", []) if getattr(m, "type", "") == "tool"]
    if not tool_messages:
        feedback = {
            "retry_recommended": True,
            "reason": "no_tool_messages",
            "next_path": "hybrid",
        }
        retrieval = metrics.setdefault("retrieval", {})
        retrieval.update(
            {
                "is_empty_retrieval": True,
                "last_doc_count": 0,
                "has_structured_facts": False,
                "retry_count": int(state.get("retry_count", 0) or 0),
            }
        )
        _record_latency(metrics, "retrieval_feedback_ms", int((time.perf_counter() - t_feedback) * 1000))
        return {
            "retrieval_feedback": feedback,
            "is_empty_retrieval": True,
            "retry_count": int(state.get("retry_count", 0) or 0),
            "observability_metrics": metrics,
        }

    text_content = _coerce_tool_content_to_text(tool_messages[-1].content)
    doc_count = text_content.count("[来源:")
    has_structured_facts = "[结构化事实汇总]" in text_content

    # 若没有来源标签且内容为空，视为 0；若非空但无来源标签，保守记为 1
    if doc_count == 0 and text_content.strip():
        doc_count = 1

    primary_path = state.get("primary_path", "hybrid") or "hybrid"
    feedback = query_router.evaluate_retrieval_feedback(
        primary_path=primary_path,
        retrieved_doc_count=doc_count,
        has_structured_facts=has_structured_facts,
    )
    logger.info(
        "[RetrievalFeedback] docs=%s structured=%s retry=%s next=%s reason=%s",
        doc_count,
        has_structured_facts,
        feedback.get("retry_recommended"),
        feedback.get("next_path"),
        feedback.get("reason"),
    )
    is_empty = bool(doc_count <= 0)
    retrieval = metrics.setdefault("retrieval", {})
    retrieval.update(
        {
            "is_empty_retrieval": is_empty,
            "last_doc_count": int(doc_count),
            "has_structured_facts": bool(has_structured_facts),
            "retry_count": int(state.get("retry_count", 0) or 0),
        }
    )
    _record_latency(metrics, "retrieval_feedback_ms", int((time.perf_counter() - t_feedback) * 1000))
    return {
        "retrieval_feedback": feedback,
        "is_empty_retrieval": is_empty,
        "retry_count": int(state.get("retry_count", 0) or 0),
        "observability_metrics": metrics,
    }


def route_after_retrieval_feedback(state: "AgenticRAGState") -> str:
    """
    retriever 之后路由：
    - 默认：respond
    - 开启 ENABLE_RETRIEVAL_FEEDBACK_ROUTING 且推荐重试时：retry_retriever
    """
    feedback = state.get("retrieval_feedback") or {}
    retry_recommended = bool(feedback.get("retry_recommended"))
    retry_count = int(state.get("retry_count", 0) or 0)

    if (
        ENABLE_RETRIEVAL_FEEDBACK_ROUTING
        and retry_recommended
        and retry_count < MAX_RETRIEVAL_RETRY
    ):
        logger.info(
            "[RetrievalFeedback] 触发重试: retry_count=%s/%s next_path=%s",
            retry_count,
            MAX_RETRIEVAL_RETRY,
            feedback.get("next_path"),
        )
        return "retry_retriever"

    return "respond"


def retry_retriever_node(state: "AgenticRAGState"):
    """
    根据反馈执行一次重试（仍复用现有 retriever 工具节点）。
    注意：不新增图工具类型，仅改写 query 并再次调用 retriever。
    """
    feedback = state.get("retrieval_feedback") or {}
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    next_path = str(feedback.get("next_path") or "hybrid")
    clean_query = state.get("clean_query", state["messages"][-1].content)
    path_params = state.get("path_params") or {}
    rewritten_queries = list(state.get("rewritten_queries") or [clean_query])

    retry_query = clean_query
    if next_path == "fts5":
        fts5_rewrite = (path_params.get("fts5", {}) or {}).get("query_rewrite")
        if fts5_rewrite:
            retry_query = fts5_rewrite
            rewritten_queries = [fts5_rewrite] + [q for q in rewritten_queries if q != fts5_rewrite]

    if next_path in {"vector", "hybrid"} and len(rewritten_queries) > 1:
        t_dispatch = time.perf_counter()
        tool_call_msg = _build_tool_call_message(
            "hybrid_multi_query_retriever",
            {"queries": rewritten_queries},
        )
        _record_latency(metrics, "retry_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))
    else:
        t_dispatch = time.perf_counter()
        tool_call_msg = _build_tool_call_message("hybrid_retriever", {"query": retry_query})
        _record_latency(metrics, "retry_dispatch_ms", int((time.perf_counter() - t_dispatch) * 1000))

    retry_count = int(state.get("retry_count", 0) or 0) + 1
    retrieval = metrics.setdefault("retrieval", {})
    retrieval["retry_count"] = retry_count
    return {
        "messages": [tool_call_msg],
        "strategy": f"retrieval_retry_{next_path}",
        "retry_count": retry_count,
        "observability_metrics": metrics,
    }


def generate_answer(state: "AgenticRAGState"):
    """
    【Phase 4 升级】生成最终答案

    处理两种 Context 来源：
    1. Global Context: 来自 GlobalRetriever 的结构化报告
    2. Local Context: 来自 HybridRetriever 的文档片段
    """
    # 检查缓存答案
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    if state.get("needs_clarification"):
        prompt = state.get("clarification_prompt") or _build_entity_clarification_prompt()
        _record_latency(metrics, "answer_gen_ms", 0)
        metrics = _finalize_metrics(metrics)
        return {
            "messages": [AIMessage(content=prompt)],
            "observability_metrics": metrics,
        }

    if (
        ENABLE_RUNTIME_QUERY_CACHE
        and state.get("route_target") == "cache"
        and state.get("use_cache")
        and state.get("cached_answer")
    ):
        logger.info("[Response Generator] 使用缓存答案")
        _record_latency(metrics, "answer_gen_ms", 0)
        retrieval = metrics.setdefault("retrieval", {})
        retrieval.setdefault("is_empty_retrieval", bool(state.get("is_empty_retrieval", False)))
        retrieval.setdefault("retry_count", int(state.get("retry_count", 0) or 0))
        metrics = _finalize_metrics(metrics)
        _append_telemetry_record(
            {
                "timestamp_ms": int(time.time() * 1000),
                "trace_id": metrics.get("trace_id"),
                "query_type": state.get("query_type"),
                "primary_path": state.get("primary_path"),
                "strategy": state.get("strategy"),
                "canary_enabled": bool(state.get("canary_enabled", False)),
                "canary_bucket": state.get("canary_bucket", "control"),
                "canary_percent": int(state.get("canary_percent", 0) or 0),
                "canary_hash_key": state.get("canary_hash_key", ""),
                "latency_ms": metrics.get("latency_ms"),
                "token_usage": metrics.get("token_usage"),
                "cost": metrics.get("cost"),
                "retrieval": metrics.get("retrieval"),
                "fallback_to_local": bool(state.get("fallback_to_local", False)),
                "cache_hit": True,
            }
        )
        logger.info(
            "[Metrics] trace=%s total_ms=%s is_empty=%s retry_count=%s tokens=%s est_cost_usd=%s",
            metrics.get("trace_id"),
            (metrics.get("latency_ms") or {}).get("total_ms"),
            ((metrics.get("retrieval") or {}).get("is_empty_retrieval")),
            ((metrics.get("retrieval") or {}).get("retry_count")),
            ((metrics.get("token_usage") or {}).get("total_tokens")),
            ((metrics.get("cost") or {}).get("estimated_total_usd")),
        )
        return {
            "messages": [AIMessage(content=state["cached_answer"])],
            "observability_metrics": metrics,
        }

    # 提取 Context
    query_type = state.get("query_type", "local")
    clean_query = state.get("clean_query", state["messages"][0].content)
    semantic_intent = str(
        state.get("semantic_intent")
        or (state.get("probe_signals") or {}).get("semantic_intent")
        or "vague"
    ).lower()
    source_time_refs: List[str] = []
    has_temporal_untrusted = False

    if query_type == "global" and not state.get("fallback_to_local"):
        # 使用 GlobalRetriever 的报告
        global_report = state.get("global_report", "")
        global_clusters = state.get("global_clusters", [])
        global_metadata = state.get("global_metadata", {})

        logger.info("[Response Generator] 使用 Global Context（结构化报告）")

        # 构建 Global Context Prompt
        prompt = f"""你是一位资深华尔街对冲基金分析师。

**用户问题：**
{clean_query}

**全局分析报告：**
{global_report}

**匹配的主题社区：**
{json.dumps([{'topic': c.get('topic'), 'thesis': c.get('thesis'), 'time_sensitivity': c.get('time_sensitivity')} for c in global_clusters], ensure_ascii=False, indent=2)}

**报告元数据：**
- 匹配社区数: {global_metadata.get('cluster_count', 0)}
- 共识点总数: {global_metadata.get('total_consensus_points', 0)}
- 高时效性社区: {global_metadata.get('high_sensitivity_count', 0)}

**任务要求：**
1. 基于全局分析报告，用专业、简洁的语言回答用户问题
2. 保持报告的核心结构（执行摘要、核心逻辑、共识、分歧、催化剂）
3. 如果报告中有具体数据（如"CoWoS 产能 2026Q1 增长 30%"），请务必引用
4. 在答案末尾注明 "（基于 TopicCluster 全局分析）"

请用中文回答。
"""
    else:
        # 使用 HybridRetriever 的碎片化文档
        context = "\n\n".join(
            [_coerce_tool_content_to_text(m.content) for m in state["messages"] if m.type == "tool"]
        )

        if state.get("fallback_to_local"):
            logger.info("[Response Generator] 使用 Local Context（Global 降级）")
        else:
            logger.info("[Response Generator] 使用 Local Context（细节检索）")

        if "[结构化事实汇总]" in context:
            logger.info("[Knowledge-Aware] 检测到结构化事实")

        source_time_refs = _extract_source_time_refs(context)
        has_temporal_untrusted = _has_temporal_untrusted_context(context)

        if semantic_intent in {"vague", "macro"}:
            coverage = _assess_context_evidence_coverage(context)
            if not (coverage["has_source"] and coverage["has_time"] and coverage["has_number"]):
                logger.warning(
                    "[Response Generator] evidence gate blocked summary for intent=%s, coverage=%s",
                    semantic_intent,
                    coverage,
                )
                response = AIMessage(content=_build_insufficient_evidence_answer(coverage))
                _record_latency(metrics, "answer_gen_ms", 0)
                retrieval = metrics.setdefault("retrieval", {})
                retrieval["is_empty_retrieval"] = bool(
                    state.get("is_empty_retrieval", retrieval.get("is_empty_retrieval", False))
                )
                retrieval["retry_count"] = int(state.get("retry_count", retrieval.get("retry_count", 0)) or 0)
                metrics = _finalize_metrics(metrics)
                _append_telemetry_record(
                    {
                        "timestamp_ms": int(time.time() * 1000),
                        "trace_id": metrics.get("trace_id"),
                        "query_type": state.get("query_type"),
                        "primary_path": state.get("primary_path"),
                        "strategy": state.get("strategy"),
                        "canary_enabled": bool(state.get("canary_enabled", False)),
                        "canary_bucket": state.get("canary_bucket", "control"),
                        "canary_percent": int(state.get("canary_percent", 0) or 0),
                        "canary_hash_key": state.get("canary_hash_key", ""),
                        "latency_ms": metrics.get("latency_ms"),
                        "token_usage": metrics.get("token_usage"),
                        "cost": metrics.get("cost"),
                        "retrieval": metrics.get("retrieval"),
                        "fallback_to_local": bool(state.get("fallback_to_local", False)),
                        "cache_hit": False,
                        "grader_scores": state.get("grader_scores"),
                        "grader_verdict": state.get("grader_verdict"),
                        "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
                    }
                )
                try:
                    intent_engine.save_answer_to_memory(
                        query=clean_query,
                        answer=response.content,
                        confidence=0.8,
                        metadata={"strategy": state.get("strategy", "unknown"), "query_type": query_type},
                    )
                except Exception as e:
                    logger.warning(f"保存答案到记忆失败: {e}")
                tool_messages = [m for m in state["messages"] if m.type == "tool"]
                latest_context = _coerce_tool_content_to_text(tool_messages[-1].content) if tool_messages else ""
                return {
                    "messages": [response],
                    "observability_metrics": metrics,
                    "generated_answer_text": response.content,
                    "retrieval_context_text": latest_context[:5000],
                }

        hard_template = (
            "You are a professional equity research analyst.\n"
            "【重要指令】\n"
            "1. Context 中有 '[结构化事实汇总]'，其优先级最高。请务必完整回答问题中涉及的所有细节。\n"
            "2. **格式要求**：在引用数值（如 $212,782M）和逻辑名称时，**请保持 Context 中的原始格式和单位**，不要进行翻译（例如不要将 $M 翻译为百万美元）。\n"
            "3. **溯源标签**：引用结构化事实结论时，请在句末附加 '(基于结构化元数据)'。\n"
            "4. **证据约束**：数值只能来自 Context 中可逐字对照的内容；若 Context 未给出具体数值，"
            "只能给出趋势或区间性判断，并明确标注为 '估计/推断/区间'。\n"
            "5. **时间语义**：若 Context 出现“原本/此前/最初/原预测”与“最新/上修/下修/如今预期”"
            "等对比表述，必须同时输出两者并明确归属（原本 vs 最新），禁止混用。\n"
            "6. **禁止误表述**：不得将“原本预计”写成“当前预期”。\n\n"
            "【输出格式】\n"
            "证据摘要: 列出支持关键结论的原文要点（逐条）。\n"
            "结论: 明确回答问题，区分“原本预计/最新预期”。\n"
            "不确定性: 若缺证据或仅能推断，说明推断依据并标注为估计/推断。\n\n"
        )
        intent_prompt_map = {
            "single_stock": (
                "You are a professional equity research analyst.\n"
                "直接回答该股票问题，优先给出最关键结论，再给证据。\n"
                "引用数值时保持 Context 原始格式和单位；引用结构化事实时标注 '(基于结构化元数据)'。\n"
                "若出现前后对比表述（如此前/原本 vs 最新/当前），必须区分时间口径并明确归属。\n"
                "若证据不足，明确说明无法确认的点。\n\n"
            ),
            "compare": (
                "You are a professional equity research analyst.\n"
                "围绕用户问题做并列对比，先给结论，再按维度比较。\n"
                "每个维度尽量引用 Context 原文或数值，并保持原始单位。\n"
                "若某维度证据缺失，要明确标注。\n\n"
            ),
            "macro": (
                "You are a professional equity research analyst.\n"
                "围绕宏观/板块主题回答，区分共识与分歧，并标注时间口径。\n"
                "仅基于 Context 证据作答，避免超出证据范围的推断。\n\n"
            ),
            "event": (
                "You are a professional equity research analyst.\n"
                "围绕事件时间线作答，必须区分“此前/原本”与“最新/当前”。\n"
                "禁止混淆时间语义；若时间信息不完整，明确说明。\n\n"
            ),
        }
        base_prompt = intent_prompt_map.get(semantic_intent, hard_template)
        citation_guard = (
            "【最小引用约束】答案末尾至少提供 1 条“来源 + 时间锚点（publish_date_iso 或 observation_time）”。\n"
            "若无法给出来源+时间锚点，必须改为'证据不足'，禁止下结论。\n"
        )
        temporal_guard = (
            "【时间可信度提示】若 Context 包含 temporal_untrusted=true，必须明确写出“时间可信度受限”。\n"
            if has_temporal_untrusted
            else ""
        )
        prompt = (
            f"{base_prompt}"
            f"{citation_guard}{temporal_guard}"
            f"Context: {context}\n"
            f"Question: {clean_query}\n"
            "Answer in Chinese."
        )

    t_answer = time.perf_counter()
    response = llm.invoke([HumanMessage(content=prompt)])
    if semantic_intent in {"vague", "macro"}:
        response = AIMessage(
            content=_append_minimum_citation_note(
                response.content if hasattr(response, "content") else str(response),
                source_time_refs,
                has_temporal_untrusted,
            )
        )
    _record_latency(metrics, "answer_gen_ms", int((time.perf_counter() - t_answer) * 1000))
    _append_token_usage(metrics, "generate_answer", _extract_token_usage(response))
    retrieval = metrics.setdefault("retrieval", {})
    retrieval["is_empty_retrieval"] = bool(state.get("is_empty_retrieval", retrieval.get("is_empty_retrieval", False)))
    retrieval["retry_count"] = int(state.get("retry_count", retrieval.get("retry_count", 0)) or 0)
    metrics = _finalize_metrics(metrics)
    _append_telemetry_record(
        {
            "timestamp_ms": int(time.time() * 1000),
            "trace_id": metrics.get("trace_id"),
            "query_type": state.get("query_type"),
            "primary_path": state.get("primary_path"),
            "strategy": state.get("strategy"),
            "canary_enabled": bool(state.get("canary_enabled", False)),
            "canary_bucket": state.get("canary_bucket", "control"),
            "canary_percent": int(state.get("canary_percent", 0) or 0),
            "canary_hash_key": state.get("canary_hash_key", ""),
            "latency_ms": metrics.get("latency_ms"),
            "token_usage": metrics.get("token_usage"),
            "cost": metrics.get("cost"),
            "retrieval": metrics.get("retrieval"),
            "fallback_to_local": bool(state.get("fallback_to_local", False)),
            "cache_hit": False,
            "grader_scores": state.get("grader_scores"),
            "grader_verdict": state.get("grader_verdict"),
            "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
        }
    )
    logger.info(
        "[Metrics] trace=%s total_ms=%s is_empty=%s retry_count=%s docs=%s tokens=%s est_cost_usd=%s",
        metrics.get("trace_id"),
        (metrics.get("latency_ms") or {}).get("total_ms"),
        ((metrics.get("retrieval") or {}).get("is_empty_retrieval")),
        ((metrics.get("retrieval") or {}).get("retry_count")),
        ((metrics.get("retrieval") or {}).get("last_doc_count")),
        ((metrics.get("token_usage") or {}).get("total_tokens")),
        ((metrics.get("cost") or {}).get("estimated_total_usd")),
    )

    # 保存答案到记忆
    try:
        intent_engine.save_answer_to_memory(
            query=clean_query,
            answer=response.content,
            confidence=0.85,
            metadata={"strategy": state.get("strategy", "unknown"), "query_type": query_type}
        )
    except Exception as e:
        logger.warning(f"保存答案到记忆失败: {e}")

    # 存储回答文本和上下文，供 grader 节点使用
    # 仅取最近一次检索输出（最后一个 tool message），避免重试后旧证据干扰评分
    tool_messages = [m for m in state["messages"] if m.type == "tool"]
    latest_context = _coerce_tool_content_to_text(tool_messages[-1].content) if tool_messages else ""
    return {
        "messages": [response],
        "observability_metrics": metrics,
        "generated_answer_text": response.content,
        "retrieval_context_text": latest_context[:5000],
    }


# ============================================================================
# 运行期 Grader 节点
# ============================================================================

def grade_answer_node(state: "AgenticRAGState"):
    """
    运行期评分节点：对 generate_answer 的输出进行三维度评分。
    若 ENABLE_RUNTIME_GRADING=false，直接 pass。
    """
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))

    if not ENABLE_RUNTIME_GRADING:
        return {
            "grader_scores": {"relevance": 1.0, "faithfulness": 1.0, "completeness": 1.0},
            "grader_verdict": {"overall_passed": True, "failed_dimensions": []},
            "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
            "observability_metrics": metrics,
        }

    answer_text = state.get("generated_answer_text", "")
    context_text = state.get("retrieval_context_text", "")
    clean_query = state.get("clean_query", "")

    # 缓存命中或澄清分支不评分
    if not answer_text or state.get("needs_clarification") or (
        state.get("route_target") == "cache" and state.get("use_cache")
    ):
        return {
            "grader_scores": {"relevance": 1.0, "faithfulness": 1.0, "completeness": 1.0},
            "grader_verdict": {"overall_passed": True, "failed_dimensions": []},
            "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
            "observability_metrics": metrics,
        }

    t0 = time.perf_counter()
    result = run_answer_graders(
        llm=llm,
        question=clean_query,
        answer=answer_text,
        context=context_text,
        thresholds=GRADER_THRESHOLDS,
    )
    grader_ms = int((time.perf_counter() - t0) * 1000)
    _record_latency(metrics, "grader_ms", grader_ms)

    grader_dict = result.to_dict()
    metrics["grader"] = grader_dict

    return {
        "grader_scores": grader_dict["grader_scores"],
        "grader_verdict": grader_dict["grader_verdict"],
        "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
        "observability_metrics": metrics,
    }


def route_after_grade(state: "AgenticRAGState") -> str:
    """
    评分后路由：
    - 若通过 → end（输出当前回答）
    - 若未通过且 grader_retry_count < GRADER_RETRY_BUDGET → retry_after_grade
    - 否则 → conservative_answer（保守回答）
    """
    verdict = state.get("grader_verdict") or {}
    passed = bool(verdict.get("overall_passed", True))
    retry_count = int(state.get("grader_retry_count", 0) or 0)

    if passed:
        return "publish_summary"

    if retry_count < GRADER_RETRY_BUDGET:
        failed = verdict.get("failed_dimensions", [])
        logger.info(
            "[GraderRoute] 评分未通过 (%s)，触发重试 %d/%d",
            failed, retry_count + 1, GRADER_RETRY_BUDGET,
        )
        return "retry_after_grade"

    logger.info("[GraderRoute] 评分未通过且重试预算用尽，输出保守回答")
    return "conservative_answer"


def retry_after_grade_node(state: "AgenticRAGState"):
    """
    Grader 未通过后的重试：提高 k 重新检索，然后进入 respond。
    通过工具调用 args 显式传 k，不修改 instance 全局状态。
    """
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    clean_query = state.get("clean_query", state["messages"][0].content)
    rewritten_queries = list(state.get("rewritten_queries") or [clean_query])

    # 计算提升后的 k，通过工具 args 显式传递，不改全局 instance
    base_k = hybrid_retriever_instance.final_k if hybrid_retriever_instance else 5
    boosted_k = min(base_k + 3, 15)
    logger.info("[RetryAfterGrade] 提高检索 k=%d (base=%d)", boosted_k, base_k)

    if len(rewritten_queries) > 1:
        tool_call_msg = _build_tool_call_message(
            "hybrid_multi_query_retriever",
            {"queries": rewritten_queries, "k": boosted_k},
        )
    else:
        tool_call_msg = _build_tool_call_message(
            "hybrid_retriever", {"query": clean_query, "k": boosted_k},
        )

    grader_retry = int(state.get("grader_retry_count", 0) or 0) + 1
    return {
        "messages": [tool_call_msg],
        "grader_retry_count": grader_retry,
        "strategy": f"grader_retry_{grader_retry}",
        "observability_metrics": metrics,
    }


def conservative_answer_node(state: "AgenticRAGState"):
    """
    当 grader 重试后仍未通过时，返回保守回答，不编造信息。
    """
    metrics = _init_or_get_metrics(state, trace_id=state.get("trace_id"))
    clean_query = state.get("clean_query", "")
    verdict = state.get("grader_verdict") or {}
    failed = verdict.get("failed_dimensions", [])
    original_answer = state.get("generated_answer_text", "")

    caveat_parts = []
    if "faithfulness" in failed:
        caveat_parts.append("部分内容可能缺乏充分的文档证据支持")
    if "relevance" in failed:
        caveat_parts.append("回答可能未完全切中问题核心")
    if "completeness" in failed:
        caveat_parts.append("回答可能未覆盖所有关键要点")

    caveat = "；".join(caveat_parts) if caveat_parts else "回答质量未达到预期"
    conservative_text = (
        f"⚠️ 质量提示：{caveat}。建议结合更多资料验证。\n\n"
        f"{original_answer}"
    )

    _record_latency(metrics, "conservative_answer_ms", 0)
    metrics = _finalize_metrics(metrics)

    # 写入 telemetry 含 grader 信息
    _append_telemetry_record({
        "timestamp_ms": int(time.time() * 1000),
        "trace_id": metrics.get("trace_id"),
        "query_type": state.get("query_type"),
        "primary_path": state.get("primary_path"),
        "strategy": "conservative_answer",
        "latency_ms": metrics.get("latency_ms"),
        "token_usage": metrics.get("token_usage"),
        "cost": metrics.get("cost"),
        "retrieval": metrics.get("retrieval"),
        "grader_scores": state.get("grader_scores"),
        "grader_verdict": verdict,
        "grader_retry_count": int(state.get("grader_retry_count", 0) or 0),
    })

    return {
        "messages": [AIMessage(content=conservative_text)],
        "observability_metrics": metrics,
    }


def publish_summary_node(state: "AgenticRAGState"):
    """Emit a compact run_summary event to the Unified Context Bus."""
    messages = state.get("messages", [])
    final_text = ""
    if messages:
        last = messages[-1]
        final_text = _coerce_tool_content_to_text(getattr(last, "content", ""))

    clean_query = state.get("clean_query", "")
    trace_id = state.get("trace_id")
    query_type = state.get("query_type")
    primary_path = state.get("primary_path")
    grader_verdict = state.get("grader_verdict")
    retrieval = (state.get("observability_metrics") or {}).get("retrieval", {})
    topic_tags = [
        "agentic_rag_us_stock",
        query_type or "unknown",
        primary_path or "unknown",
    ]
    probe_signals = state.get("probe_signals") or {}
    for entity in probe_signals.get("entities", [])[:3] if isinstance(probe_signals, dict) else []:
        if isinstance(entity, dict):
            ticker = str(entity.get("ticker", "")).strip()
            if ticker:
                topic_tags.append(ticker)

    summary_path = emit_run_summary_event(
        session_id=f"agentic_rag_us_stock:{state.get('route_target') or 'session'}",
        source_app="agentic_rag_us_stock",
        excerpt=final_text[:1500],
        summary=(
            f"query={clean_query}\n"
            f"trace_id={trace_id}\n"
            f"query_type={query_type}\n"
            f"primary_path={primary_path}\n"
            f"strategy={state.get('strategy')}\n"
            f"grader_verdict={grader_verdict}\n"
            f"retrieval={retrieval}\n"
            f"answer_excerpt={final_text[:3000]}"
        ),
        payload={
            "trace_id": trace_id,
            "query": clean_query,
            "query_type": query_type,
            "primary_path": primary_path,
            "route_target": state.get("route_target"),
            "strategy": state.get("strategy"),
            "grader_verdict": grader_verdict,
            "retrieval": retrieval,
            "fallback_to_local": bool(state.get("fallback_to_local", False)),
        },
        thread_id=trace_id,
        task_id="interactive_research",
        run_id=trace_id,
        topic_tags=topic_tags,
    )
    return {"summary_publish_path": summary_path or ""}


# ============================================================================
# 【Phase 4】扩展状态定义
# ============================================================================

from typing import TypedDict
class AgenticRAGState(MessagesState):
    """
    【Phase 4】扩展的状态，支持 GlobalRetriever

    新增字段：
    - query_type: "global" | "local" | "cached"
    - classification: 查询分类详情
    - fallback_to_local: GlobalRetriever 降级标记
    - global_report: GlobalRetriever 返回的完整报告
    - global_clusters: 匹配的 TopicCluster 列表
    - global_metadata: 全局检索元数据
    """
    use_cache: Optional[bool]
    cached_answer: Optional[str]
    clean_query: Optional[str]
    strategy: Optional[str]
    # Phase 4 新增
    query_type: Optional[str]
    needs_clarification: Optional[bool]
    clarification_prompt: Optional[str]
    classification: Optional[Dict[str, Any]]
    rewritten_queries: Optional[List[str]]
    primary_path: Optional[str]
    candidate_paths: Optional[List[Dict[str, Any]]]
    weights: Optional[Dict[str, float]]
    path_params: Optional[Dict[str, Dict[str, Any]]]
    confidence: Optional[float]
    fallback_plan: Optional[List[str]]
    decision_trace: Optional[List[str]]
    trace_id: Optional[str]
    router_mode: Optional[str]
    probe_signals: Optional[Dict[str, Any]]
    abstain: Optional[bool]
    should_retry: Optional[bool]
    retry_reason: Optional[str]
    shadow_primary_path: Optional[str]
    route_target: Optional[str]
    fallback_policy: Optional[str]
    router_trace: Optional[List[str]]  # deprecated, 保留兼容
    # v3 级联探测
    execution_plan: Optional[List[Dict[str, Any]]]
    cascade_layer_hit: Optional[int]
    # Canary 打标
    canary_enabled: Optional[bool]
    canary_bucket: Optional[str]
    canary_percent: Optional[int]
    canary_hash_key: Optional[str]
    fallback_to_local: Optional[bool]
    global_report: Optional[str]
    global_clusters: Optional[List[Dict]]
    global_metadata: Optional[Dict]
    global_router_reason: Optional[str]
    retrieval_constraints: Optional[Dict[str, Any]]
    # 结构化查询（NL→SQL）
    structured_answer: Optional[Dict[str, Any]]
    # 检索反馈
    retrieval_feedback: Optional[Dict[str, Any]]
    is_empty_retrieval: Optional[bool]
    retry_count: Optional[int]
    # 运行期 Grader
    grader_scores: Optional[Dict[str, float]]
    grader_verdict: Optional[Dict[str, Any]]
    grader_retry_count: Optional[int]
    generated_answer_text: Optional[str]
    retrieval_context_text: Optional[str]
    # 业务指标
    observability_metrics: Optional[Dict[str, Any]]
    summary_publish_path: Optional[str]


# ============================================================================
# 【Phase 4】构建 LangGraph
# ============================================================================

builder = StateGraph(AgenticRAGState)

# 节点定义
builder.add_node("query_gen", query_gen)
builder.add_node("structured_query", structured_query_node)
builder.add_node("retriever", ToolNode(tools=[hybrid_retriever, hybrid_multi_query_retriever]))
builder.add_node("global_search_tools", ToolNode(tools=[global_search]))
builder.add_node("global_search_postprocess", global_search_node)
builder.add_node("retrieval_feedback", retrieval_feedback_node)
builder.add_node("retry_retriever", retry_retriever_node)
builder.add_node("respond", generate_answer)
builder.add_node("grade_answer", grade_answer_node)
builder.add_node("retry_after_grade", retry_after_grade_node)
builder.add_node("conservative_answer", conservative_answer_node)
builder.add_node("publish_summary", publish_summary_node)

# 路由定义
builder.add_edge(START, "query_gen")

def route_tools_selection(state: "AgenticRAGState") -> str:
    """区分 global_search 和 hybrid_retriever"""
    route_target = state.get("route_target")
    if state.get("needs_clarification") or route_target == "clarify":
        return "respond"
    if ENABLE_RUNTIME_QUERY_CACHE and route_target == "cache":
        return "respond"
    if state.get("use_cache") and not ENABLE_RUNTIME_QUERY_CACHE:
        logger.info("[Router] 缓存已关闭，忽略 use_cache 标记")
    elif state.get("use_cache"):
        logger.warning("[Router] use_cache=True 但 route_target!=cache，忽略缓存继续检索")

    # 优先使用 route_target，兼容旧 query_type
    if route_target == "structured" or state.get("query_type") == "structured":
        return "structured_query"
    if route_target == "global" or state.get("query_type") == "global":
        return "global_search_tools"
    if route_target == "local" or state.get("query_type") == "local":
        return "retriever"

    # 兜底：若上游状态缺失，尽量按 tool_call 名称判断；仍无法判断则走 local
    last_message = state["messages"][-1]
    tool_calls = getattr(last_message, "tool_calls", None) or []
    if tool_calls:
        tool_name = str(tool_calls[0].get("name", "")).strip()
        if tool_name == "global_search":
            return "global_search_tools"
        return "retriever"
    logger.warning("[Router] 未检测到 route_target/tool_calls，兜底走 retriever")
    return "retriever"

# 重新定义路由
builder.add_conditional_edges(
    "query_gen",
    route_tools_selection,
    {
        "global_search_tools": "global_search_tools",
        "retriever": "retriever",
        "respond": "respond",
        "structured_query": "structured_query",
    }
)

# structured_query -> (publish_summary | retriever)
builder.add_conditional_edges(
    "structured_query",
    route_after_structured,
    {"publish_summary": "publish_summary", "retriever": "retriever"},
)

# global_search_tools -> global_search_postprocess
builder.add_edge("global_search_tools", "global_search_postprocess")

# global_search_postprocess 后的路由：
# - fallback_to_local=True → retriever（降级）
# - 否则 → respond
builder.add_conditional_edges(
    "global_search_postprocess",
    route_after_tools,
    {"retriever": "retriever", "respond": "respond"}
)

# retriever -> retrieval_feedback -> (retry_retriever | respond)
builder.add_edge("retriever", "retrieval_feedback")
builder.add_conditional_edges(
    "retrieval_feedback",
    route_after_retrieval_feedback,
    {"retry_retriever": "retry_retriever", "respond": "respond"}
)

# retry_retriever -> retriever（执行一次重试）
builder.add_edge("retry_retriever", "retriever")

# respond → grade_answer → (end | retry_after_grade | conservative_answer)
builder.add_edge("respond", "grade_answer")
builder.add_conditional_edges(
    "grade_answer",
    route_after_grade,
    {"publish_summary": "publish_summary", "retry_after_grade": "retry_after_grade", "conservative_answer": "conservative_answer"},
)

# retry_after_grade → retriever（提高 k 重新检索 → feedback → respond → grade_answer）
builder.add_edge("retry_after_grade", "retriever")

# conservative_answer / publish_summary → END
builder.add_edge("conservative_answer", "publish_summary")
builder.add_edge("publish_summary", END)

graph = builder.compile()
# Backward compatibility for ad-hoc debug commands expecting `agent`.
agent = graph

# 为了兼容脚本
def detect_entities_in_query(query: str):
    return detect_entities_in_query_internal(query)


# ============================================================================
# 【Phase 4】CLI 测试接口
# ============================================================================

if __name__ == "__main__":
    """
    CLI 测试接口

    用法：
    python rag/agentic_rag_us_stock.py

    示例查询：
    - Global: "CoWoS 产能瓶颈对 2026 年的影响"
    - Global: "AI 芯片行业的竞争格局分析"
    - Local: "台积电 2024Q3 的营收是多少"
    - Local: "高盛对英伟达的最新评级"
    """
    print("\n" + "="*80)
    print("🚀 Agentic RAG - Phase 4 测试界面")
    print("="*80)
    print("\n支持两种检索模式：")
    print("  1. Global（宏观/策略）: TopicCluster 主题社区检索")
    print("  2. Local（细节/事实）: HybridRetriever 混合检索")
    print("\n输入 'exit' 退出\n")

    while True:
        query = input("请输入查询: ").strip()

        if query.lower() in ['exit', 'quit', 'q']:
            print("\n再见！")
            break

        if not query:
            continue

        try:
            # 调用 graph
            result = graph.invoke({"messages": [HumanMessage(content=query)]})

            # 提取最终答案
            final_answer = result["messages"][-1].content

            # 显示元数据
            query_type = result.get("query_type", "unknown")
            strategy = result.get("strategy", "unknown")

            print("\n" + "-"*80)
            print(f"查询类型: {query_type.upper()}")
            print(f"检索策略: {strategy}")

            if query_type == "global" and not result.get("fallback_to_local"):
                metadata = result.get("global_metadata", {})
                print(f"匹配社区: {metadata.get('cluster_count', 0)}")
                print(f"高时效性: {metadata.get('high_sensitivity_count', 0)}")

            print("-"*80)
            print("\n答案:")
            print(final_answer)
            print("\n" + "="*80 + "\n")

        except Exception as e:
            print(f"\n❌ 执行失败: {e}")
            import traceback
            traceback.print_exc()
            print()
