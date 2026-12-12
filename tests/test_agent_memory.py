"""
Tests for AgentMemoryStore.

Uses in-memory SQLite (`:memory:`) for isolation.
"""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path

import pytest

from rag.agent_memory import AgentMemoryStore


@pytest.fixture
def store():
    """Create an in-memory store for each test."""
    s = AgentMemoryStore(db_path=":memory:")
    yield s
    s.close()


# ── Decision Journal ──────────────────────────────────────


class TestDecisionJournal:
    def test_log_and_retrieve(self, store: AgentMemoryStore):
        row_id = store.log_decision(
            category="eval",
            title="Switched to RAGAS v0.4.3",
            body="Upgraded RAGAS for better faithfulness metrics",
            outcome="success",
            tags=["eval", "ragas"],
        )
        assert row_id is not None
        decisions = store.get_recent_decisions(1)
        assert len(decisions) == 1
        assert decisions[0]["title"] == "Switched to RAGAS v0.4.3"
        assert decisions[0]["outcome"] == "success"
        assert json.loads(decisions[0]["tags"]) == ["eval", "ragas"]

    def test_invalid_category_raises(self, store: AgentMemoryStore):
        with pytest.raises(ValueError, match="category"):
            store.log_decision(category="invalid", title="x", body="y")

    def test_invalid_outcome_raises(self, store: AgentMemoryStore):
        with pytest.raises(ValueError, match="outcome"):
            store.log_decision(category="eval", title="x", body="y", outcome="maybe")

    def test_search(self, store: AgentMemoryStore):
        store.log_decision("eval", "Router accuracy improved", "Hit 95%")
        store.log_decision("bug_fix", "Fixed SSL timeout", "PGVector connection")
        results = store.search_decisions("router")
        assert len(results) == 1
        assert "Router" in results[0]["title"]

    def test_recent_ordering(self, store: AgentMemoryStore):
        store.log_decision("eval", "First", "body1")
        store.log_decision("eval", "Second", "body2")
        store.log_decision("eval", "Third", "body3")
        decisions = store.get_recent_decisions(2)
        assert len(decisions) == 2
        assert decisions[0]["title"] == "Third"
        assert decisions[1]["title"] == "Second"

    def test_parent_id(self, store: AgentMemoryStore):
        parent = store.log_decision("experiment", "Router experiment v1", "baseline")
        child = store.log_decision(
            "experiment", "Router experiment v1 follow-up", "iteration",
            parent_id=parent,
        )
        decisions = store.get_recent_decisions(1)
        assert decisions[0]["parent_id"] == parent


# ── Eval Runs ─────────────────────────────────────────────


class TestEvalRuns:
    def _make_eval_file(self, tmp_path: Path, ts: str = "20260323_203142",
                        faithfulness: float = 0.815) -> str:
        data = {
            "timestamp": ts,
            "summary": {
                "total_tests": 20,
                "average_scores": {
                    "faithfulness": faithfulness,
                    "context_recall": 0.93,
                    "context_precision": 0.606,
                    "answer_relevancy": 0.372,
                    "entity_match": 1.0,
                },
            },
        }
        path = tmp_path / f"evaluation_results_{ts}.json"
        path.write_text(json.dumps(data))
        return str(path)

    def test_ingest_and_retrieve(self, store: AgentMemoryStore, tmp_path: Path):
        path = self._make_eval_file(tmp_path)
        row_id = store.ingest_eval_result(path)
        assert row_id is not None

        latest = store.get_latest_eval()
        assert latest is not None
        assert latest["avg_faithfulness"] == pytest.approx(0.815)
        assert latest["total_tests"] == 20

    def test_dedup_on_source_file(self, store: AgentMemoryStore, tmp_path: Path):
        path = self._make_eval_file(tmp_path)
        r1 = store.ingest_eval_result(path)
        r2 = store.ingest_eval_result(path)
        assert r1 is not None
        assert r2 is None  # duplicate

    def test_eval_trend(self, store: AgentMemoryStore, tmp_path: Path):
        self._make_eval_file(tmp_path, "20260110_184557", 0.70)
        self._make_eval_file(tmp_path, "20260316_120109", 0.78)
        self._make_eval_file(tmp_path, "20260323_203142", 0.815)

        for f in sorted(tmp_path.glob("*.json")):
            store.ingest_eval_result(str(f))

        trend = store.get_eval_trend("faithfulness", last_n=5)
        assert len(trend) == 3
        # Chronological order
        assert trend[0][1] == pytest.approx(0.70)
        assert trend[2][1] == pytest.approx(0.815)

    def test_invalid_metric_raises(self, store: AgentMemoryStore):
        with pytest.raises(ValueError):
            store.get_eval_trend("nonexistent")

    def test_get_all_eval_runs(self, store: AgentMemoryStore, tmp_path: Path):
        self._make_eval_file(tmp_path, "20260110_184557", 0.70)
        self._make_eval_file(tmp_path, "20260323_203142", 0.815)
        for f in sorted(tmp_path.glob("*.json")):
            store.ingest_eval_result(str(f))
        runs = store.get_all_eval_runs()
        assert len(runs) == 2


# ── Task Checkpoints ──────────────────────────────────────


class TestTaskCheckpoints:
    def test_create_and_get(self, store: AgentMemoryStore):
        store.upsert_task(
            task_id="optimize-router-v3",
            description="Improve router accuracy for multi-entity queries",
            current_step="analyzing telemetry",
            next_actions=["Run eval with new probe weights", "Compare against baseline"],
        )
        tasks = store.get_active_tasks()
        assert len(tasks) == 1
        assert tasks[0]["task_id"] == "optimize-router-v3"
        assert tasks[0]["status"] == "in_progress"
        assert json.loads(tasks[0]["next_actions"]) == [
            "Run eval with new probe weights",
            "Compare against baseline",
        ]

    def test_complete_task(self, store: AgentMemoryStore):
        store.upsert_task("task-1", "Test task")
        store.complete_task("task-1")
        tasks = store.get_active_tasks()
        assert len(tasks) == 0

        t = store.get_task("task-1")
        assert t["status"] == "completed"

    def test_update_task(self, store: AgentMemoryStore):
        store.upsert_task("task-1", "Initial desc", current_step="step 1")
        store.upsert_task("task-1", "Updated desc", current_step="step 2")
        t = store.get_task("task-1")
        assert t["description"] == "Updated desc"
        assert t["current_step"] == "step 2"

    def test_invalid_status_raises(self, store: AgentMemoryStore):
        with pytest.raises(ValueError, match="status"):
            store.upsert_task("t", "desc", status="invalid")

    def test_blocked_task_appears_in_active(self, store: AgentMemoryStore):
        store.upsert_task("t1", "desc", status="blocked", blockers=["waiting on API key"])
        tasks = store.get_active_tasks()
        assert len(tasks) == 1
        assert tasks[0]["status"] == "blocked"


# ── Project KV ────────────────────────────────────────────


class TestProjectKV:
    def test_set_and_get(self, store: AgentMemoryStore):
        store.set_kv("current_phase", "phase5-memory")
        assert store.get_kv("current_phase") == "phase5-memory"

    def test_upsert(self, store: AgentMemoryStore):
        store.set_kv("count", 1)
        store.set_kv("count", 2)
        assert store.get_kv("count") == 2

    def test_get_missing_returns_none(self, store: AgentMemoryStore):
        assert store.get_kv("nonexistent") is None

    def test_complex_value(self, store: AgentMemoryStore):
        issues = ["SSL timeout under load", "answer_relevancy trending down"]
        store.set_kv("known_issues", issues)
        assert store.get_kv("known_issues") == issues

    def test_get_all_with_category(self, store: AgentMemoryStore):
        store.set_kv("phase", "5", category="status")
        store.set_kv("baseline", 0.78, category="metric")
        store.set_kv("threshold", 0.5, category="metric")

        metrics = store.get_all_kv("metric")
        assert len(metrics) == 2
        assert metrics["baseline"] == 0.78

        all_kvs = store.get_all_kv()
        assert len(all_kvs) == 3


# ── Session Briefing ──────────────────────────────────────


class TestBriefing:
    def test_empty_store_briefing(self, store: AgentMemoryStore):
        briefing = store.generate_briefing()
        assert "SESSION BRIEFING" in briefing

    def test_full_briefing(self, store: AgentMemoryStore, tmp_path: Path):
        store.set_kv("current_phase", "Phase 5 - Agent Memory Harness")
        store.set_kv("known_issues", ["SSL timeout", "answer_relevancy down"])

        store.upsert_task("optimize-router", "Improve router accuracy", current_step="analyzing")
        store.log_decision("eval", "Disabled ContextEntityRecall", "ragas 0.4.3 issue", outcome="success")

        # Create and ingest a fake eval
        data = {
            "timestamp": "20260323_203142",
            "summary": {
                "total_tests": 20,
                "average_scores": {
                    "faithfulness": 0.815,
                    "context_recall": 0.93,
                    "context_precision": 0.606,
                    "answer_relevancy": 0.372,
                },
            },
        }
        f = tmp_path / "eval.json"
        f.write_text(json.dumps(data))
        store.ingest_eval_result(str(f))

        briefing = store.generate_briefing()
        assert "Phase 5" in briefing
        assert "optimize-router" in briefing
        assert "faithfulness" in briefing
        assert "SSL timeout" in briefing
        assert "Disabled ContextEntityRecall" in briefing


# ── Context Manager ───────────────────────────────────────


class TestContextManager:
    def test_context_manager(self):
        with AgentMemoryStore(db_path=":memory:") as mem:
            mem.set_kv("test", "value")
            assert mem.get_kv("test") == "value"
