#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.harness.sidecars import emit_chat_turn, import_transcript
from rag.harness.store import DEFAULT_DB_PATH
from rag.harness.ucb.classifier import WriteClass
from rag.harness.ucb.retriever import ContextBus
from rag.harness.ucb.watcher import ContextWatcher


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def default_workspace() -> str:
    return str(Path.cwd().resolve())


def default_state_dir() -> Path:
    return PROJECT_ROOT / "artifacts" / "context_bus" / "export" / "session_hooks"


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def state_file_of(state_dir: Path, session_id: str) -> Path:
    safe = session_id.replace("/", "_").replace("\\", "_")
    return state_dir / f"{safe}.state.json"


def bootstrap_file_of(state_dir: Path, session_id: str) -> Path:
    safe = session_id.replace("/", "_").replace("\\", "_")
    return state_dir / f"{safe}.bootstrap.md"


def read_text(path: str | None) -> str:
    if not path:
        return ""
    return Path(path).read_text(encoding="utf-8")


def load_state(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_state(path: Path, payload: Dict[str, Any]) -> None:
    ensure_dir(path.parent)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Zero-friction UCB session bridge: start=bootstrap, end=publish."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    start = sub.add_parser("start", help="Session start hook: bootstrap + state cache")
    start.add_argument("--session", required=True, help="Stable session id from Codex/Claude")
    start.add_argument("--workspace", help="Workspace id/path (default: current cwd)")
    start.add_argument("--source-app", choices=["codex", "claude"], default="codex")
    start.add_argument("--task")
    start.add_argument("--query")
    start.add_argument("--need-raw", action="store_true")
    start.add_argument("--db-path", default=DEFAULT_DB_PATH)
    start.add_argument("--state-dir", default=str(default_state_dir()))
    start.add_argument("--bootstrap-file", help="Optional path to write bootstrap brief")
    start.add_argument("--json", action="store_true", help="Print JSON payload instead of plain brief")

    end = sub.add_parser("end", help="Session end hook: publish + watch-once + compact")
    end.add_argument("--session", required=True, help="Stable session id from Codex/Claude")
    end.add_argument("--workspace", help="Workspace id/path (default: state value or cwd)")
    end.add_argument("--source-app", choices=["codex", "claude"], help="Default: state value or codex")
    end.add_argument("--task", help="Default: state value")
    end.add_argument("--thread")
    end.add_argument("--run-id")
    end.add_argument("--topic-tag", action="append", default=[])
    end.add_argument("--transcript-file", help="Preferred: transcript file to import")
    end.add_argument("--format", choices=["auto", "markdown", "jsonl", "json"], default="auto")
    end.add_argument("--user-text", default="")
    end.add_argument("--assistant-text", default="")
    end.add_argument("--user-file")
    end.add_argument("--assistant-file")
    end.add_argument("--summary-text", default="Session ended. Summary imported by bridge end hook.")
    end.add_argument(
        "--write-class",
        choices=[cls.value for cls in WriteClass],
        default=WriteClass.AUTO.value,
        help="auto | must_full_write | summary_only | ignore",
    )
    end.add_argument("--db-path", default=DEFAULT_DB_PATH)
    end.add_argument("--state-dir", default=str(default_state_dir()))
    end.add_argument("--skip-watch", action="store_true", help="Skip watcher ingestion and compaction")
    end.add_argument("--json", action="store_true", help="Print JSON payload instead of plain summary")

    return parser


def cmd_start(args: argparse.Namespace) -> int:
    workspace = str(Path(args.workspace).expanduser().resolve()) if args.workspace else default_workspace()
    state_dir = Path(args.state_dir).expanduser().resolve()
    ensure_dir(state_dir)
    state_path = state_file_of(state_dir, args.session)
    bootstrap_path = (
        Path(args.bootstrap_file).expanduser().resolve()
        if args.bootstrap_file
        else bootstrap_file_of(state_dir, args.session)
    )

    bus = ContextBus(db_path=args.db_path)
    brief = bus.bootstrap(
        workspace_id=workspace,
        task_id=args.task,
        query=args.query,
        source_app=args.source_app,
        need_raw=bool(args.need_raw),
    )
    ensure_dir(bootstrap_path.parent)
    bootstrap_path.write_text(brief, encoding="utf-8")

    state_payload = {
        "session_id": args.session,
        "workspace_id": workspace,
        "source_app": args.source_app,
        "task_id": args.task,
        "query": args.query,
        "started_at": utc_now(),
        "bootstrap_file": str(bootstrap_path),
        "db_path": str(Path(args.db_path).expanduser().resolve()),
        "status": "started",
    }
    save_state(state_path, state_payload)

    if args.json:
        print(
            json.dumps(
                {
                    "state_file": str(state_path),
                    "bootstrap_file": str(bootstrap_path),
                    "bootstrap_brief": brief,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(brief)
    return 0


def cmd_end(args: argparse.Namespace) -> int:
    state_dir = Path(args.state_dir).expanduser().resolve()
    state_path = state_file_of(state_dir, args.session)
    state = load_state(state_path)

    workspace = (
        str(Path(args.workspace).expanduser().resolve())
        if args.workspace
        else str(state.get("workspace_id") or default_workspace())
    )
    source_app = str(args.source_app or state.get("source_app") or "codex")
    task_id = args.task if args.task is not None else state.get("task_id")
    topic_tags: List[str] = list(args.topic_tag or [])
    if "session_end" not in topic_tags:
        topic_tags.append("session_end")

    published_turns = 0
    mode = ""
    if args.transcript_file:
        transcript = Path(args.transcript_file).expanduser().resolve()
        published_turns = import_transcript(
            workspace_id=workspace,
            session_id=args.session,
            source_app=source_app,
            file_path=str(transcript),
            thread_id=args.thread,
            task_id=task_id,
            run_id=args.run_id,
            topic_tags=topic_tags,
            format_hint=args.format,
            write_class=args.write_class,
            db_path=args.db_path,
        )
        mode = "transcript"
    else:
        user_text = (args.user_text or "").strip()
        assistant_text = (args.assistant_text or "").strip()
        if args.user_file:
            user_text = read_text(args.user_file).strip()
        if args.assistant_file:
            assistant_text = read_text(args.assistant_file).strip()
        if not user_text:
            user_text = "Session end marker"
        if not assistant_text:
            assistant_text = str(args.summary_text or "").strip() or "Session ended."
        emit_chat_turn(
            workspace_id=workspace,
            session_id=args.session,
            source_app=source_app,
            user_text=user_text,
            assistant_text=assistant_text,
            thread_id=args.thread,
            task_id=task_id,
            run_id=args.run_id,
            topic_tags=topic_tags,
            write_class=args.write_class,
            db_path=args.db_path,
        )
        published_turns = 1
        mode = "single_turn"

    watcher_result = {"ingested": 0, "failed": 0}
    compacted = ""
    if not args.skip_watch:
        watcher = ContextWatcher(db_path=args.db_path)
        watcher_result = watcher.poll_once()
        bus = ContextBus(db_path=args.db_path)
        compacted = bus.compact(session_id=args.session, workspace_id=workspace)

    new_state = dict(state)
    new_state.update(
        {
            "session_id": args.session,
            "workspace_id": workspace,
            "source_app": source_app,
            "task_id": task_id,
            "ended_at": utc_now(),
            "status": "ended",
            "last_publish_mode": mode,
            "last_publish_turns": int(published_turns),
            "last_watcher_result": watcher_result,
            "last_compaction_id": compacted,
        }
    )
    save_state(state_path, new_state)

    output = {
        "session_id": args.session,
        "workspace_id": workspace,
        "mode": mode,
        "published_turns": int(published_turns),
        "watcher_result": watcher_result,
        "compaction_id": compacted,
        "state_file": str(state_path),
    }
    if args.json:
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(output, ensure_ascii=False))
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    if args.command == "start":
        return cmd_start(args)
    if args.command == "end":
        return cmd_end(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
