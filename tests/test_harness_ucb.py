from __future__ import annotations

import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.harness.contracts import RunMode, RunSpec
from rag.harness.core import LongRunHarness
from rag.harness.sidecars import import_transcript, run_shell_with_context
from rag.harness.ucb.contracts import ContextEnvelope, ContextEventType, ContextScope, RetentionClass
from rag.harness.ucb.retriever import ContextBus
from rag.harness.ucb.store import ContextBusStore
from rag.harness.ucb.watcher import ContextWatcher


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def test_harness_run_lifecycle(tmp_path):
    db_path = str(tmp_path / "agent_harness.db")
    harness = LongRunHarness(db_path=db_path)

    run_id = harness.submit(
        RunSpec(
            kind="nightly_eval",
            mode=RunMode.SCHEDULED,
            entrypoint="scripts/eval_agent.py",
            workspace_id=str(tmp_path),
            task_id="nightly_eval_task",
        )
    )
    claimed = harness.claim_next()
    assert claimed is not None
    assert claimed["run_id"] == run_id
    assert claimed["status"] == "running"

    harness.record_step(run_id, "eval_agent", status="completed", checkpoint={"report": "ok"})
    harness.complete(run_id)
    final = harness.get_run(run_id)
    assert final is not None
    assert final["status"] == "completed"


def test_ucb_publish_watch_bootstrap_and_dedupe(tmp_path):
    db_path = str(tmp_path / "agent_harness.db")
    root_dir = str(tmp_path / "artifacts" / "context_bus")
    bus = ContextBus(db_path=db_path, root_dir=root_dir)
    watcher = ContextWatcher(db_path=db_path, root_dir=root_dir)
    store = ContextBusStore(db_path)

    envelope = ContextEnvelope(
        scope=ContextScope(
            workspace_id="ws-1",
            session_id="sess-1",
            task_id="task-1",
            source_app="shell",
        ),
        ts=_now(),
        event_type=ContextEventType.TERMINAL_COMMAND,
        retention_class=RetentionClass.SHORT,
        topic_tags=["ingest", "nvda"],
        summary="build failed with Bearer secret",
        payload={"cmd": "python scripts/run_streaming_ingestion.py"},
        raw_text=(
            "python scripts/run_streaming_ingestion.py\n"
            "Bearer SUPERSECRET1234567890\n"
            "/Users/tester/Library/Caches/example\n"
            "Traceback (most recent call last):\nValueError: failed\n"
        ),
    )

    bus.publish(envelope)
    result = watcher.poll_once()
    assert result["ingested"] == 1

    # Duplicate event should increment duplicate_count instead of creating a new row.
    bus.publish(envelope)
    watcher.poll_once()

    rows = store.list_recent_events(workspace_id="ws-1", task_id="task-1", limit=10)
    terminal_rows = [row for row in rows if row["event_type"] == "terminal_command"]
    assert len(terminal_rows) == 1
    assert terminal_rows[0]["duplicate_count"] == 2
    assert "[REDACTED]" in terminal_rows[0]["excerpt"]
    assert "[PATH]" in terminal_rows[0]["excerpt"]

    brief = bus.bootstrap(workspace_id="ws-1", task_id="task-1", query="ingestion failure")
    assert "Bootstrap Brief" in brief
    assert "Recent Briefs:" in brief or "Task-Scoped Events:" in brief
    assert "failed" in brief.lower()


def test_ucb_gc_removes_expired_blob_and_event(tmp_path):
    db_path = str(tmp_path / "agent_harness.db")
    root_dir = str(tmp_path / "artifacts" / "context_bus")
    bus = ContextBus(db_path=db_path, root_dir=root_dir)
    watcher = ContextWatcher(db_path=db_path, root_dir=root_dir)
    store = ContextBusStore(db_path)

    envelope = ContextEnvelope(
        scope=ContextScope(
            workspace_id="ws-2",
            session_id="sess-blob",
            source_app="codex",
        ),
        ts=_now(),
        event_type=ContextEventType.CHAT_TURN,
        retention_class=RetentionClass.SHORT,
        topic_tags=["context", "blob"],
        summary="large chat turn",
        raw_text="A" * 12000,
        need_raw=True,
    )
    bus.publish(envelope)
    watcher.poll_once()

    rows = store.list_recent_events(workspace_id="ws-2", session_id="sess-blob", limit=10)
    chat_rows = [row for row in rows if row["event_type"] == "chat_turn"]
    assert len(chat_rows) == 1
    blob_ref = chat_rows[0]["blob_ref"]
    assert blob_ref
    assert Path(blob_ref).exists()

    expired_at = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
    store._conn.execute(
        "UPDATE context_events SET ttl_at=? WHERE event_id=?",
        (expired_at, chat_rows[0]["event_id"]),
    )
    store._conn.commit()

    result = bus.gc(workspace_id="ws-2")
    assert result["deleted_events"] >= 1
    assert not Path(blob_ref).exists()


def test_shell_sidecar_emits_terminal_events(tmp_path):
    db_path = str(tmp_path / "agent_harness.db")
    root_dir = str(tmp_path / "artifacts" / "context_bus")
    watcher = ContextWatcher(db_path=db_path, root_dir=root_dir)
    store = ContextBusStore(db_path)

    rc = run_shell_with_context(
        command=[sys.executable, "-c", "print('hello'); print('warn', file=__import__('sys').stderr)"],
        workspace_id="ws-shell",
        session_id="shell-session",
        source_app="shell",
        cwd=str(tmp_path),
        task_id="task-shell",
        topic_tags=["smoke", "wrapper"],
        db_path=db_path,
    )
    assert rc == 0
    watcher.poll_once()

    rows = store.list_recent_events(workspace_id="ws-shell", task_id="task-shell", limit=10)
    assert any(row["event_type"] == "terminal_command" for row in rows)


def test_import_markdown_transcript_creates_chat_turns(tmp_path):
    db_path = str(tmp_path / "agent_harness.db")
    root_dir = str(tmp_path / "artifacts" / "context_bus")
    watcher = ContextWatcher(db_path=db_path, root_dir=root_dir)
    store = ContextBusStore(db_path)
    transcript = tmp_path / "transcript.md"
    transcript.write_text(
        "\n".join(
            [
                "## User",
                "How do I resume the last task?",
                "## Claude",
                "Use the bootstrap brief and resume from the last failed step.",
                "## User",
                "What command should I run?",
                "## Claude",
                "Run python -m rag.harness.cli context bootstrap --workspace ...",
            ]
        ),
        encoding="utf-8",
    )

    count = import_transcript(
        workspace_id="ws-chat",
        session_id="claude-session",
        source_app="claude",
        file_path=str(transcript),
        task_id="task-chat",
        topic_tags=["transcript"],
        db_path=db_path,
    )
    assert count == 2
    watcher.poll_once()
    rows = store.list_recent_events(workspace_id="ws-chat", task_id="task-chat", limit=10)
    chat_rows = [row for row in rows if row["event_type"] == "chat_turn"]
    assert len(chat_rows) == 2
