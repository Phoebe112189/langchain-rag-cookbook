import json
import os
import time

from rag.query_router import QueryRouter
from rag.router_probes import (
    AtomicProbe,
    AtomicProbeResult,
    CascadingProbeOrchestrator,
    CascadingProbeResult,
    CognitiveProbe,
    EntityMatch,
    SemanticProbe,
    SemanticProbeResult,
)


class FakeIntentEngine:
    def __init__(self, result):
        self._result = result

    def process_query(self, user_input, chat_history, enable_memory=True, enable_rerank=True):
        return dict(self._result)


class FakeSemanticOrchestrator:
    """返回固定 SemanticProbe 信号，用于验证 canary/control 行为差异。"""

    def __init__(self, intent="macro", confidence=0.95, top_intents=None):
        self.intent = intent
        self.confidence = confidence
        self.top_intents = top_intents or [(intent, confidence)]

    def run(self, query, trace):
        trace.append("fake_semantic_orchestrator")
        return CascadingProbeResult(
            atomic=AtomicProbeResult(),
            semantic=SemanticProbeResult(
                intent=self.intent,
                confidence=self.confidence,
                top_intents=list(self.top_intents),
            ),
            cascade_layer_hit=2,
            total_elapsed_ms=1,
        )


# ========================================================================
# 原有测试（保持不变）
# ========================================================================


def test_decide_cache_hit_contract():
    engine = FakeIntentEngine(
        {
            "use_cache": True,
            "cached_answer": "cached answer",
            "clean_query": "台积电营收",
        }
    )
    router = QueryRouter(intent_engine=engine)
    decision = router.decide("台积电营收")

    assert decision.primary_path == "cache"
    assert decision.route_target == "cache"
    assert decision.query_type == "cached"
    assert decision.cached_answer == "cached answer"
    assert decision.trace_id.startswith("qr-")


def test_agentic_probe_graph_dense_boost():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "AAPL 最新季报分析",
            "rewritten_queries": ["AAPL 最新季报分析"],
            "strategy": "step_back",
        }
    )

    def classifier(_):
        return {"query_type": "local", "reasoning": "single stock", "confidence": 0.8}

    def entity_probe(_):
        return {"entities": [{"ticker": "AAPL", "name": "Apple"}]}

    def graph_probe(tickers, window_days):
        assert tickers == ["AAPL"]
        assert window_days == 30
        return {"total_count": 35, "per_ticker": {"AAPL": 35}}

    router = QueryRouter(
        intent_engine=engine,
        classifier=classifier,
        entity_lookup_probe=entity_probe,
        graph_node_count_probe=graph_probe,
    )
    decision = router.decide("AAPL 最新季报分析")

    assert decision.primary_path == "graph"
    assert decision.route_target == "global"
    assert abs(sum(decision.weights.values()) - 1.0) < 1e-6
    assert decision.path_params["graph"]["entity_filter"] == ["AAPL"]
    assert decision.confidence >= 0.55


def test_agentic_probe_graph_sparse_penalty():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "NVDA 供应链变化",
            "rewritten_queries": ["NVDA 供应链变化"],
            "strategy": "step_back",
        }
    )

    def classifier(_):
        return {"query_type": "global", "reasoning": "macro-ish", "confidence": 0.8}

    def entity_probe(_):
        return {"entities": [{"ticker": "NVDA", "name": "NVIDIA"}]}

    def graph_probe(_tickers, _window_days):
        return {"total_count": 0, "per_ticker": {"NVDA": 0}}

    router = QueryRouter(
        intent_engine=engine,
        classifier=classifier,
        entity_lookup_probe=entity_probe,
        graph_node_count_probe=graph_probe,
    )
    decision = router.decide("NVDA 供应链变化")

    assert decision.primary_path in {"hybrid", "vector", "fts5"}
    assert decision.route_target == "local"
    assert decision.probe_signals["graph_total_count"] == 0


def test_probe_timeout_is_guarded():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "高盛下调评级",
            "rewritten_queries": ["高盛下调评级"],
            "strategy": "step_back",
        }
    )

    def slow_entity_probe(_):
        time.sleep(0.1)
        return {"entities": [{"ticker": "GS", "name": "Goldman Sachs"}]}

    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "fact", "confidence": 0.7},
        entity_lookup_probe=slow_entity_probe,
        graph_node_count_probe=None,
        probe_timeout_ms=20,
        max_probe_budget_ms=30,
    )
    decision = router.decide("高盛下调评级")

    assert "entity_lookup" in decision.probe_signals["timed_out_probes"]
    assert decision.route_target == "local"


def test_shadow_mode_override():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "科技股整体估值水平",
            "rewritten_queries": ["科技股整体估值水平"],
            "strategy": "multi_query",
        }
    )
    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "topic research", "confidence": 0.8},
        mode="shadow",
    )
    decision = router.decide("科技股整体估值水平")

    assert decision.mode == "shadow"
    assert decision.shadow_primary_path in {"graph", "vector", "fts5", "hybrid"}
    assert decision.primary_path == "hybrid"
    assert decision.route_target == "local"


def test_decide_after_global_tool_fallback():
    engine = FakeIntentEngine({"use_cache": False, "clean_query": "x"})
    router = QueryRouter(intent_engine=engine)

    payload = json.dumps({"error": "未找到相关主题社区", "fallback": "请使用 Local 检索"}, ensure_ascii=False)
    decision = router.decide_after_global_tool(payload)

    assert decision.fallback_to_local is True
    assert "未找到相关主题社区" in decision.reason


def test_decide_after_global_tool_success():
    engine = FakeIntentEngine({"use_cache": False, "clean_query": "x"})
    router = QueryRouter(intent_engine=engine)

    payload = json.dumps(
        {
            "report": "全局报告",
            "clusters": [{"topic": "AI 芯片"}],
            "metadata": {"cluster_count": 1, "high_sensitivity_count": 0},
        },
        ensure_ascii=False,
    )
    decision = router.decide_after_global_tool(payload)

    assert decision.fallback_to_local is False
    assert decision.global_report == "全局报告"
    assert decision.global_metadata["cluster_count"] == 1


def test_self_reflection_feedback_hook():
    engine = FakeIntentEngine({"use_cache": False, "clean_query": "x"})
    router = QueryRouter(intent_engine=engine)

    feedback = router.evaluate_retrieval_feedback(primary_path="graph", retrieved_doc_count=0)
    assert feedback["retry_recommended"] is True
    assert feedback["next_path"] == "hybrid"


# ========================================================================
# v3 新增测试：级联探测
# ========================================================================


def test_atomic_probe_hash_lookup():
    """AtomicProbe 哈希表查找实体"""
    me = {
        "companies": [
            {"ticker": "AAPL", "name": "Apple", "aliases": ["苹果"], "sector": "Technology"},
            {"ticker": "NVDA", "name": "NVIDIA", "aliases": ["英伟达"], "sector": "Technology"},
        ]
    }
    probe = AtomicProbe(me, db_engine=None)

    # ASCII ticker
    r1 = probe.probe("AAPL 最新季报")
    assert len(r1.entities) == 1
    assert r1.entities[0].ticker == "AAPL"

    # 多实体
    r2 = probe.probe("AAPL vs NVDA 对比分析")
    tickers = sorted([e.ticker for e in r2.entities])
    assert tickers == ["AAPL", "NVDA"]

    # CJK alias
    r3 = probe.probe("英伟达最新季报")
    assert len(r3.entities) == 1
    assert r3.entities[0].ticker == "NVDA"

    # CJK alias 2
    r4 = probe.probe("苹果 2024 年 iPhone 销量")
    assert len(r4.entities) == 1
    assert r4.entities[0].ticker == "AAPL"


def test_atomic_probe_format_id():
    """AtomicProbe 识别格式化 ID"""
    probe = AtomicProbe({"companies": []}, db_engine=None)

    r1 = probe.probe("600519 最新公告")
    assert len(r1.format_ids) >= 1
    assert r1.format_ids[0]["type"] == "a_share"
    assert r1.format_ids[0]["id"] == "600519"
    assert r1.hard_route == "sql_direct"

    r2 = probe.probe("NVDA.US 行情")
    assert any(fid["type"] == "market_suffix" for fid in r2.format_ids)
    assert r2.hard_route == "sql_direct"

    # 中文粘连场景（修复 \b 漏匹配）
    r3 = probe.probe("请查600519公告")
    assert any(fid["type"] == "a_share" and fid["id"] == "600519" for fid in r3.format_ids)
    assert r3.hard_route == "sql_direct"

    r4 = probe.probe("请看NVDA.US公告")
    assert any(fid["type"] == "market_suffix" for fid in r4.format_ids)
    assert r4.hard_route == "sql_direct"


def test_atomic_probe_doc_keyword():
    """AtomicProbe 检测文档关键词"""
    probe = AtomicProbe({"companies": []}, db_engine=None)

    r1 = probe.probe("英伟达 10-K 公告全文")
    assert r1.doc_parser_hint == "doc_parse"
    assert r1.hard_route == "doc_parse"

    r2 = probe.probe("AAPL 季报 PDF 下载")
    assert r2.doc_parser_hint == "doc_parse"


def test_semantic_probe_fallback_no_model():
    """SemanticProbe: 模型缺失时降级到 unknown"""
    probe = SemanticProbe(model_path="/nonexistent/model.bin")
    assert not probe.available
    result = probe.probe("AAPL 最新季报")
    assert result.intent == "unknown"
    assert result.confidence == 0.0


def test_semantic_probe_intent_mapping():
    """SemanticProbe: 意图映射到 global/local"""
    assert SemanticProbe.map_intent_to_main("macro") == "global"
    assert SemanticProbe.map_intent_to_main("single_stock") == "local"
    assert SemanticProbe.map_intent_to_main("compare") == "local"
    assert SemanticProbe.map_intent_to_main("compound") == "local"
    assert SemanticProbe.map_intent_to_main("unknown") == "local"


def test_cascading_orchestrator_runs_layers():
    """Orchestrator: 级联执行 L1 + L2，L3 默认不触发"""
    me = {
        "companies": [
            {"ticker": "AAPL", "name": "Apple", "aliases": ["苹果"], "sector": "Technology"},
        ]
    }
    atomic = AtomicProbe(me, db_engine=None)
    semantic = SemanticProbe(model_path="/nonexistent/model.bin")  # 降级
    cognitive = CognitiveProbe(llm=None, enabled=False)

    orch = CascadingProbeOrchestrator(
        atomic=atomic,
        semantic=semantic,
        cognitive=cognitive,
        budget_ms=120,
    )
    trace = []
    result = orch.run("AAPL 最新季报分析", trace)

    # Layer 1 should find AAPL
    assert len(result.atomic.entities) == 1
    assert result.atomic.entities[0].ticker == "AAPL"

    # Layer 2 should be unknown (no model)
    assert result.semantic.intent == "unknown"

    # Layer 3 should not fire
    assert result.cognitive is None

    # Trace should have L1 and L2 entries
    assert any("cascade.L1" in t for t in trace)
    assert any("cascade.L2" in t for t in trace)


def test_cascading_early_exit_no_orchestrator():
    """QueryRouter: 无 orchestrator 时走旧 probe 路径"""
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "AAPL 最新季报分析",
            "rewritten_queries": ["AAPL 最新季报分析"],
            "strategy": "step_back",
        }
    )

    def entity_probe(_):
        return {"entities": [{"ticker": "AAPL", "name": "Apple"}]}

    def graph_probe(tickers, window_days):
        return {"total_count": 35, "per_ticker": {"AAPL": 35}}

    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "stock", "confidence": 0.8},
        entity_lookup_probe=entity_probe,
        graph_node_count_probe=graph_probe,
        probe_orchestrator=None,  # 显式无 orchestrator
    )
    decision = router.decide("AAPL 最新季报分析")

    assert "run_probes" in decision.decision_trace
    assert "run_cascading_probes" not in decision.decision_trace
    assert decision.cascade_layer_hit == 0


def test_cascading_with_orchestrator():
    """QueryRouter: 有 orchestrator 时走级联路径"""
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "AAPL 最新季报分析",
            "rewritten_queries": ["AAPL 最新季报分析"],
            "strategy": "step_back",
        }
    )

    me = {
        "companies": [
            {"ticker": "AAPL", "name": "Apple", "aliases": ["苹果"], "sector": "Technology"},
        ]
    }
    atomic = AtomicProbe(me, db_engine=None)
    semantic = SemanticProbe(model_path="/nonexistent/model.bin")
    cognitive = CognitiveProbe(llm=None, enabled=False)

    orch = CascadingProbeOrchestrator(
        atomic=atomic,
        semantic=semantic,
        cognitive=cognitive,
        budget_ms=120,
    )

    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "stock", "confidence": 0.8},
        probe_orchestrator=orch,
    )
    decision = router.decide("AAPL 最新季报分析")

    assert "run_cascading_probes" in decision.decision_trace
    assert "run_probes" not in decision.decision_trace
    assert decision.probe_signals["entity_count"] == 1
    assert decision.probe_signals["entities"][0]["ticker"] == "AAPL"
    # 新信号存在
    assert "semantic_intent" in decision.probe_signals
    assert "cascade_layer_hit" in decision.probe_signals


def test_router_decision_to_state_has_router_trace():
    """to_state() 仍输出 router_trace（兼容）"""
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "test",
            "rewritten_queries": ["test"],
            "strategy": "identity",
        }
    )
    router = QueryRouter(intent_engine=engine)
    decision = router.decide("test")
    state = decision.to_state()

    assert "router_trace" in state
    assert state["router_trace"] == state["decision_trace"]
    assert "execution_plan" in state
    assert "cascade_layer_hit" in state
    assert "canary_bucket" in state
    assert state["canary_bucket"] in {"control", "canary"}
    assert "canary_percent" in state


def test_canary_default_enabled_with_5_percent():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "NVDA 最新季报",
            "rewritten_queries": ["NVDA 最新季报"],
            "strategy": "identity",
        }
    )
    old_enabled = os.environ.get("QUERY_ROUTER_CANARY_ENABLED")
    old_percent = os.environ.get("QUERY_ROUTER_CANARY_PERCENT")
    try:
        os.environ.pop("QUERY_ROUTER_CANARY_ENABLED", None)
        os.environ.pop("QUERY_ROUTER_CANARY_PERCENT", None)
        router = QueryRouter(intent_engine=engine)
        decision = router.decide("NVDA 最新季报")
    finally:
        if old_enabled is None:
            os.environ.pop("QUERY_ROUTER_CANARY_ENABLED", None)
        else:
            os.environ["QUERY_ROUTER_CANARY_ENABLED"] = old_enabled
        if old_percent is None:
            os.environ.pop("QUERY_ROUTER_CANARY_PERCENT", None)
        else:
            os.environ["QUERY_ROUTER_CANARY_PERCENT"] = old_percent

    assert decision.canary_enabled is True
    assert decision.canary_percent == 5
    assert decision.canary_bucket in {"control", "canary"}
    assert any(t.startswith("canary:") and t.endswith(":5") for t in decision.decision_trace)


def test_canary_enabled_zero_percent_still_control():
    engine = FakeIntentEngine(
        {
            "use_cache": True,
            "cached_answer": "cached",
            "clean_query": "AAPL 目标价",
        }
    )
    router = QueryRouter(
        intent_engine=engine,
        canary_enabled=True,
        canary_percent=0,
    )
    decision = router.decide("AAPL 目标价")

    assert decision.primary_path == "cache"
    assert decision.canary_enabled is True
    assert decision.canary_percent == 0
    assert decision.canary_bucket == "control"


def test_canary_enabled_full_rollout_marks_canary():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "AAPL 最新季报分析",
            "rewritten_queries": ["AAPL 最新季报分析"],
            "strategy": "step_back",
        }
    )
    router = QueryRouter(
        intent_engine=engine,
        canary_enabled=True,
        canary_percent=100,
    )
    decision = router.decide("AAPL 最新季报分析")
    state = decision.to_state()

    assert decision.canary_bucket == "canary"
    assert state["canary_enabled"] is True
    assert state["canary_bucket"] == "canary"
    assert state["canary_percent"] == 100
    assert isinstance(state["canary_hash_key"], str)
    assert state["canary_hash_key"]


def test_control_bucket_skips_semantic_weight_fusion():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "foo bar baz",
            "rewritten_queries": ["foo bar baz"],
            "strategy": "identity",
        }
    )
    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "local", "confidence": 0.8},
        probe_orchestrator=FakeSemanticOrchestrator(intent="macro", confidence=0.99),
        canary_enabled=True,
        canary_percent=0,  # 强制 control 桶
    )
    decision = router.decide("foo bar baz")

    assert decision.canary_bucket == "control"
    assert decision.primary_path == "vector"
    assert any("canary_semantic:control_skip" == t for t in decision.decision_trace)


def test_canary_bucket_fuses_semantic_weight_into_base():
    engine = FakeIntentEngine(
        {
            "use_cache": False,
            "clean_query": "foo bar baz",
            "rewritten_queries": ["foo bar baz"],
            "strategy": "identity",
        }
    )
    router = QueryRouter(
        intent_engine=engine,
        classifier=lambda _: {"query_type": "local", "reasoning": "local", "confidence": 0.8},
        probe_orchestrator=FakeSemanticOrchestrator(intent="macro", confidence=0.99),
        canary_enabled=True,
        canary_percent=100,  # 强制 canary 桶
    )
    decision = router.decide("foo bar baz")

    assert decision.canary_bucket == "canary"
    assert decision.primary_path == "graph"
    assert any(t.startswith("canary_semantic:fused:alpha=") for t in decision.decision_trace)
    assert decision.weights["graph"] > decision.weights["vector"]


def test_cascading_budget_enforcement():
    """Orchestrator: 总预算耗尽时停止后续层"""

    class SlowAtomicProbe:
        def probe(self, query):
            time.sleep(0.15)  # 150ms > budget
            return AtomicProbeResult(
                entities=[EntityMatch(ticker="AAPL", name="Apple")],
            )

    orch = CascadingProbeOrchestrator(
        atomic=SlowAtomicProbe(),
        semantic=SemanticProbe(model_path="/nonexistent/model.bin"),
        cognitive=CognitiveProbe(llm=None, enabled=False),
        budget_ms=50,
    )
    trace = []
    result = orch.run("AAPL test", trace)

    # L1 should complete (it ran within its own time)
    # L2 should be skipped due to budget
    assert result.budget_exhausted is True or any("budget" in t.lower() for t in trace)
    assert "atomic" in result.timed_out_probes


def test_legacy_signals_format():
    """CascadingProbeResult.to_legacy_signals 格式完整"""
    result = CascadingProbeResult(
        atomic=AtomicProbeResult(
            entities=[EntityMatch(ticker="NVDA", name="NVIDIA", is_m7=True)],
            graph_counts={"NVDA": 30},
            graph_total_count=30,
        ),
        semantic=SemanticProbeResult(intent="single_stock", confidence=0.95),
        cascade_layer_hit=2,
        total_elapsed_ms=5,
    )
    signals = result.to_legacy_signals()

    # 旧字段
    assert signals["entity_count"] == 1
    assert signals["entities"][0]["ticker"] == "NVDA"
    assert signals["graph_total_count"] == 30
    assert isinstance(signals["timed_out_probes"], list)
    assert isinstance(signals["probe_errors"], list)

    # 新字段
    assert signals["semantic_intent"] == "single_stock"
    assert signals["semantic_confidence"] == 0.95
    assert signals["cascade_layer_hit"] == 2
    assert isinstance(signals["execution_plan"], list)
