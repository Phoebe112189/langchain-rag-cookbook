from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict

from .contracts import RunMode, RunSpec
from .core import LongRunHarness
from .sidecars import emit_chat_turn, import_transcript, run_shell_with_context
from .store import DEFAULT_DB_PATH
from .ucb.classifier import WriteClass
from .ucb.contracts import ContextEnvelope
from .ucb.retriever import ContextBus
from .ucb.watcher import ContextWatcher


def _load_json_file(path: str | None) -> Dict[str, Any]:
    if not path:
        return {}
    return json.loads(Path(path).read_text(encoding="utf-8"))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Long-run harness + Unified Context Bus")
    parser.add_argument("--db-path", default=DEFAULT_DB_PATH, help="Path to agent_harness.db")
    sub = parser.add_subparsers(dest="command", required=True)

    submit = sub.add_parser("submit", help="Submit a harness run")
    submit.add_argument("--kind", required=True)
    submit.add_argument("--mode", choices=[mode.value for mode in RunMode], default=RunMode.INTERACTIVE.value)
    submit.add_argument("--entrypoint", default="")
    submit.add_argument("--workspace", default=str(Path.cwd().resolve()))
    submit.add_argument("--task-id")
    submit.add_argument("--payload-file")
    submit.add_argument("--priority", type=int, default=100)

    list_runs = sub.add_parser("list-runs", help="List harness runs")
    list_runs.add_argument("--status")
    list_runs.add_argument("--limit", type=int, default=20)

    claim = sub.add_parser("claim-next", help="Claim next runnable item")

    context = sub.add_parser("context", help="Context bus operations")
    context_sub = context.add_subparsers(dest="context_command", required=True)

    publish = context_sub.add_parser("publish", help="Publish a context envelope to inbox")
    publish.add_argument("--file", required=True, help="Envelope JSON file")

    emit_chat = context_sub.add_parser("emit-chat", help="Emit a single chat_turn event")
    emit_chat.add_argument("--workspace", required=True)
    emit_chat.add_argument("--session", required=True)
    emit_chat.add_argument("--source-app", choices=["codex", "claude", "shell", "harness"], required=True)
    emit_chat.add_argument("--thread")
    emit_chat.add_argument("--task")
    emit_chat.add_argument("--run-id")
    emit_chat.add_argument("--user-file")
    emit_chat.add_argument("--assistant-file")
    emit_chat.add_argument("--user-text", default="")
    emit_chat.add_argument("--assistant-text", default="")
    emit_chat.add_argument("--topic-tag", action="append", default=[])
    emit_chat.add_argument(
        "--write-class",
        choices=[cls.value for cls in WriteClass],
        default=WriteClass.AUTO.value,
    )

    import_transcript_cmd = context_sub.add_parser("import-transcript", help="Import a Markdown/JSONL transcript")
    import_transcript_cmd.add_argument("--workspace", required=True)
    import_transcript_cmd.add_argument("--session", required=True)
    import_transcript_cmd.add_argument("--source-app", choices=["codex", "claude"], required=True)
    import_transcript_cmd.add_argument("--file", required=True)
    import_transcript_cmd.add_argument("--thread")
    import_transcript_cmd.add_argument("--task")
    import_transcript_cmd.add_argument("--run-id")
    import_transcript_cmd.add_argument("--format", choices=["auto", "markdown", "jsonl", "json"], default="auto")
    import_transcript_cmd.add_argument("--topic-tag", action="append", default=[])
    import_transcript_cmd.add_argument(
        "--write-class",
        choices=[cls.value for cls in WriteClass],
        default=WriteClass.AUTO.value,
    )

    shell_run = context_sub.add_parser("shell-run", help="Run a shell command and emit terminal context")
    shell_run.add_argument("--workspace", required=True)
    shell_run.add_argument("--session", required=True)
    shell_run.add_argument("--source-app", default="shell")
    shell_run.add_argument("--cwd")
    shell_run.add_argument("--thread")
    shell_run.add_argument("--task")
    shell_run.add_argument("--run-id")
    shell_run.add_argument("--topic-tag", action="append", default=[])
    shell_run.add_argument(
        "--write-class",
        choices=[cls.value for cls in WriteClass],
        default=WriteClass.AUTO.value,
    )
    shell_run.add_argument("command_args", nargs=argparse.REMAINDER)

    bootstrap = context_sub.add_parser("bootstrap", help="Generate bootstrap brief")
    bootstrap.add_argument("--workspace", required=True)
    bootstrap.add_argument("--task")
    bootstrap.add_argument("--query")
    bootstrap.add_argument("--source-app")
    bootstrap.add_argument("--need-raw", action="store_true")

    compact = context_sub.add_parser("compact", help="Compact a session into a brief")
    compact.add_argument("--workspace", required=True)
    compact.add_argument("--session", required=True)

    gc = context_sub.add_parser("gc", help="Run context GC")
    gc.add_argument("--workspace")

    watch = context_sub.add_parser("watch-once", help="Poll inbox once")

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    harness = LongRunHarness(db_path=args.db_path)
    bus = ContextBus(db_path=args.db_path)

    if args.command == "submit":
        run_id = harness.submit(
            RunSpec(
                kind=args.kind,
                mode=RunMode(args.mode),
                entrypoint=args.entrypoint or args.kind,
                input_payload=_load_json_file(args.payload_file),
                workspace_id=args.workspace,
                task_id=args.task_id,
                priority=args.priority,
            )
        )
        print(run_id)
        return 0

    if args.command == "list-runs":
        print(json.dumps(harness.list_runs(status=args.status, limit=args.limit), ensure_ascii=False, indent=2))
        return 0

    if args.command == "claim-next":
        print(json.dumps(harness.claim_next(), ensure_ascii=False, indent=2))
        return 0

    if args.command == "context":
        if args.context_command == "publish":
            payload = _load_json_file(args.file)
            if {"workspace_id", "session_id", "ts", "event_type", "retention_class"} <= set(payload.keys()):
                envelope = ContextEnvelope.from_dict(payload)
            else:
                raise ValueError("Envelope JSON missing required keys")
            print(bus.publish(envelope))
            return 0
        if args.context_command == "emit-chat":
            user_text = args.user_text
            assistant_text = args.assistant_text
            if args.user_file:
                user_text = Path(args.user_file).read_text(encoding="utf-8")
            if args.assistant_file:
                assistant_text = Path(args.assistant_file).read_text(encoding="utf-8")
            print(
                emit_chat_turn(
                    workspace_id=args.workspace,
                    session_id=args.session,
                    source_app=args.source_app,
                    user_text=user_text,
                    assistant_text=assistant_text,
                    thread_id=args.thread,
                    task_id=args.task,
                    run_id=args.run_id,
                    topic_tags=args.topic_tag,
                    write_class=args.write_class,
                    db_path=args.db_path,
                )
            )
            return 0
        if args.context_command == "import-transcript":
            print(
                import_transcript(
                    workspace_id=args.workspace,
                    session_id=args.session,
                    source_app=args.source_app,
                    file_path=args.file,
                    thread_id=args.thread,
                    task_id=args.task,
                    run_id=args.run_id,
                    topic_tags=args.topic_tag,
                    format_hint=args.format,
                    write_class=args.write_class,
                    db_path=args.db_path,
                )
            )
            return 0
        if args.context_command == "shell-run":
            command_args = list(args.command_args)
            if command_args and command_args[0] == "--":
                command_args = command_args[1:]
            if not command_args:
                raise ValueError("shell-run requires command args after --")
            return run_shell_with_context(
                command=command_args,
                workspace_id=args.workspace,
                session_id=args.session,
                source_app=args.source_app,
                cwd=args.cwd,
                thread_id=args.thread,
                task_id=args.task,
                run_id=args.run_id,
                topic_tags=args.topic_tag,
                write_class=args.write_class,
                db_path=args.db_path,
            )
        if args.context_command == "bootstrap":
            print(
                bus.bootstrap(
                    workspace_id=args.workspace,
                    task_id=args.task,
                    query=args.query,
                    source_app=args.source_app,
                    need_raw=args.need_raw,
                )
            )
            return 0
        if args.context_command == "compact":
            print(bus.compact(session_id=args.session, workspace_id=args.workspace))
            return 0
        if args.context_command == "gc":
            print(json.dumps(bus.gc(workspace_id=args.workspace), ensure_ascii=False, indent=2))
            return 0
        if args.context_command == "watch-once":
            watcher = ContextWatcher(db_path=args.db_path)
            print(json.dumps(watcher.poll_once(), ensure_ascii=False, indent=2))
            return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
