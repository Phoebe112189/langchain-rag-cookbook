#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.harness.sidecars import run_shell_with_context
from rag.harness.ucb.classifier import WriteClass


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a shell command and emit UCB terminal context.")
    parser.add_argument("--workspace", default=str(Path.cwd().resolve()))
    parser.add_argument("--session", required=True)
    parser.add_argument("--source-app", default="shell")
    parser.add_argument("--cwd")
    parser.add_argument("--thread")
    parser.add_argument("--task")
    parser.add_argument("--run-id")
    parser.add_argument("--topic-tag", action="append", default=[])
    parser.add_argument("--write-class", choices=[cls.value for cls in WriteClass], default=WriteClass.AUTO.value)
    parser.add_argument("command_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    command_args = list(args.command_args)
    if command_args and command_args[0] == "--":
        command_args = command_args[1:]
    if not command_args:
        raise SystemExit("ucb_shell_wrapper.py requires command args after --")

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
    )


if __name__ == "__main__":
    raise SystemExit(main())
