#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.harness.sidecars import emit_chat_turn, import_transcript
from rag.harness.ucb.classifier import WriteClass


def main() -> int:
    parser = argparse.ArgumentParser(description="Emit chat turns or import transcripts into the Unified Context Bus.")
    sub = parser.add_subparsers(dest="command", required=True)

    emit_cmd = sub.add_parser("emit", help="Emit one chat turn")
    emit_cmd.add_argument("--workspace", default=str(Path.cwd().resolve()))
    emit_cmd.add_argument("--session", required=True)
    emit_cmd.add_argument("--source-app", choices=["codex", "claude"], required=True)
    emit_cmd.add_argument("--thread")
    emit_cmd.add_argument("--task")
    emit_cmd.add_argument("--run-id")
    emit_cmd.add_argument("--user-file")
    emit_cmd.add_argument("--assistant-file")
    emit_cmd.add_argument("--user-text", default="")
    emit_cmd.add_argument("--assistant-text", default="")
    emit_cmd.add_argument("--topic-tag", action="append", default=[])
    emit_cmd.add_argument("--write-class", choices=[cls.value for cls in WriteClass], default=WriteClass.AUTO.value)

    import_cmd = sub.add_parser("import", help="Import transcript file")
    import_cmd.add_argument("--workspace", default=str(Path.cwd().resolve()))
    import_cmd.add_argument("--session", required=True)
    import_cmd.add_argument("--source-app", choices=["codex", "claude"], required=True)
    import_cmd.add_argument("--file", required=True)
    import_cmd.add_argument("--thread")
    import_cmd.add_argument("--task")
    import_cmd.add_argument("--run-id")
    import_cmd.add_argument("--format", choices=["auto", "markdown", "jsonl", "json"], default="auto")
    import_cmd.add_argument("--topic-tag", action="append", default=[])
    import_cmd.add_argument("--write-class", choices=[cls.value for cls in WriteClass], default=WriteClass.AUTO.value)

    args = parser.parse_args()
    if args.command == "emit":
        user_text = args.user_text
        assistant_text = args.assistant_text
        if args.user_file:
            user_text = Path(args.user_file).read_text(encoding="utf-8")
        if args.assistant_file:
            assistant_text = Path(args.assistant_file).read_text(encoding="utf-8")
        path = emit_chat_turn(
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
        )
        print(path)
        return 0

    count = import_transcript(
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
    )
    print(count)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
