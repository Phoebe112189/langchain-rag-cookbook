#!/usr/bin/env python3
"""
Import Claude Code conversation history into UCB.

Parses Claude Code's native JSONL format (from ~/.claude/projects/)
and emits chat_turn events to the Unified Context Bus.

Usage:
    # Import a single session
    python scripts/import_claude_session.py /path/to/session.jsonl

    # Import all sessions for this project
    python scripts/import_claude_session.py --all

    # Dry-run (show what would be imported)
    python scripts/import_claude_session.py --all --dry-run

    # Called by Stop hook (reads transcript_path from stdin)
    python scripts/import_claude_session.py --from-hook
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Encoded project path used by Claude Code
_CLAUDE_PROJECTS_DIR = Path.home() / ".claude" / "projects"
_PROJECT_PATH_ENCODED = (
    str(PROJECT_ROOT).replace("/", "-").lstrip("-")
)
_PROJECT_SESSIONS_DIR = _CLAUDE_PROJECTS_DIR / f"-{_PROJECT_PATH_ENCODED}"


def extract_text_from_content(content: Any) -> str:
    """Extract human-readable text from Claude message content.

    Content can be a plain string or an array of content blocks.
    For arrays, we extract only 'text' blocks — ignoring 'thinking',
    'tool_use', and 'tool_result' which are implementation details.
    """
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        texts = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                texts.append(block.get("text", ""))
        return "\n".join(texts)
    return ""


def parse_claude_jsonl(path: Path) -> Tuple[str, str, List[Dict[str, str]]]:
    """Parse a Claude Code session JSONL file.

    Returns:
        (session_id, slug, turns) where each turn is
        {"role": "user"|"assistant", "text": str, "timestamp": str}
    """
    session_id = ""
    slug = ""
    turns: List[Dict[str, str]] = []

    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue

            msg_type = obj.get("type", "")

            # Skip non-conversation events
            if msg_type not in ("user", "assistant"):
                continue

            # Extract session metadata from first message
            if not session_id:
                session_id = obj.get("sessionId", path.stem)
                slug = obj.get("slug", "")

            message = obj.get("message", {})
            role = message.get("role", msg_type)
            content = message.get("content", "")
            text = extract_text_from_content(content)
            timestamp = obj.get("timestamp", "")

            if text.strip():
                turns.append({
                    "role": role,
                    "text": text,
                    "timestamp": timestamp,
                })

    return session_id, slug, turns


def pair_turns(turns: List[Dict[str, str]]) -> List[Tuple[str, str]]:
    """Pair user/assistant turns into (user_text, assistant_text) tuples.

    Handles consecutive same-role messages by concatenating them.
    """
    pairs: List[Tuple[str, str]] = []
    current_user = ""
    current_assistant = ""

    for turn in turns:
        if turn["role"] == "user":
            # If we have a pending pair, flush it
            if current_user and current_assistant:
                pairs.append((current_user, current_assistant))
                current_user = ""
                current_assistant = ""
            if current_user:
                current_user += "\n" + turn["text"]
            else:
                current_user = turn["text"]
        elif turn["role"] == "assistant":
            current_assistant += ("\n" + turn["text"]) if current_assistant else turn["text"]

    # Flush last pair
    if current_user or current_assistant:
        pairs.append((current_user or "(no user message)", current_assistant or "(no response)"))

    return pairs


def import_session(
    path: Path,
    workspace_id: str,
    task_id: Optional[str] = None,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """Import a single Claude session JSONL file into UCB.

    Returns stats dict.
    """
    session_id, slug, turns = parse_claude_jsonl(path)

    if not turns:
        return {"file": str(path), "session_id": session_id, "turns": 0, "pairs": 0, "status": "empty"}

    pairs = pair_turns(turns)
    label = slug or session_id[:12]

    if dry_run:
        return {
            "file": str(path),
            "session_id": session_id,
            "slug": slug,
            "turns": len(turns),
            "pairs": len(pairs),
            "status": "dry-run",
        }

    from rag.harness.sidecars import emit_chat_turn
    from rag.harness.ucb.watcher import ContextWatcher
    from rag.harness.ucb.retriever import ContextBus

    published = 0
    for user_text, assistant_text in pairs:
        try:
            emit_chat_turn(
                workspace_id=workspace_id,
                session_id=session_id,
                source_app="claude",
                user_text=user_text,
                assistant_text=assistant_text,
                task_id=task_id,
                topic_tags=["claude", "auto-import", label],
            )
            published += 1
        except Exception as e:
            print(f"  Warning: failed to emit turn: {e}", file=sys.stderr)

    # Ingest inbox files and compact
    try:
        watcher = ContextWatcher()
        watcher.poll_once()
        bus = ContextBus()
        bus.compact(session_id=session_id, workspace_id=workspace_id)
    except Exception:
        pass

    return {
        "file": str(path),
        "session_id": session_id,
        "slug": slug,
        "turns": len(turns),
        "pairs": len(pairs),
        "published": published,
        "status": "imported",
    }


def discover_session_files() -> List[Path]:
    """Find all Claude session JSONL files for this project."""
    if not _PROJECT_SESSIONS_DIR.exists():
        return []
    files = sorted(_PROJECT_SESSIONS_DIR.glob("*.jsonl"))
    # Exclude .meta.json companion files (they have different extension anyway)
    return [f for f in files if not f.name.endswith(".meta.json")]


def cmd_from_hook() -> None:
    """Called by Stop hook — reads transcript_path from stdin JSON."""
    try:
        hook_input = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    # Prevent infinite loops
    if hook_input.get("stop_hook_active"):
        sys.exit(0)

    transcript_path = hook_input.get("transcript_path", "")
    if not transcript_path:
        sys.exit(0)

    path = Path(transcript_path).expanduser()
    if not path.exists():
        sys.exit(0)

    workspace_id = hook_input.get("cwd", str(PROJECT_ROOT))

    try:
        result = import_session(path, workspace_id=workspace_id)
        if result.get("published", 0) > 0:
            # Emit a system message so the user knows it worked
            print(json.dumps({
                "systemMessage": f"[UCB] Auto-imported {result['published']} chat turns from this session."
            }))
    except Exception:
        pass  # Best-effort, never block session exit


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Import Claude Code conversations into UCB",
    )
    parser.add_argument("file", nargs="?", help="Path to a Claude session JSONL file")
    parser.add_argument("--all", action="store_true", help="Import all sessions for this project")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be imported")
    parser.add_argument("--task", help="Task ID to associate with imported sessions")
    parser.add_argument("--from-hook", action="store_true", help="Read transcript_path from stdin (Stop hook mode)")
    parser.add_argument("--workspace", default=str(PROJECT_ROOT), help="Workspace ID")

    args = parser.parse_args()

    if args.from_hook:
        cmd_from_hook()
        return

    if args.all:
        files = discover_session_files()
        if not files:
            print(f"No Claude session files found in {_PROJECT_SESSIONS_DIR}")
            return

        print(f"Found {len(files)} Claude session files")
        total_published = 0
        for f in files:
            result = import_session(f, workspace_id=args.workspace, task_id=args.task, dry_run=args.dry_run)
            status = result["status"]
            pairs = result.get("pairs", 0)
            slug = result.get("slug", "")
            sid = result.get("session_id", "?")[:12]
            pub = result.get("published", 0)
            total_published += pub

            if status == "empty":
                print(f"  SKIP  {sid} (empty)")
            elif status == "dry-run":
                print(f"  FOUND {sid} [{slug}] — {pairs} pairs")
            else:
                print(f"  OK    {sid} [{slug}] — {pub}/{pairs} pairs published")

        if args.dry_run:
            print(f"\nDry-run complete. Would import from {len(files)} files.")
        else:
            print(f"\nDone. Published {total_published} chat turns total.")
        return

    if args.file:
        path = Path(args.file)
        if not path.exists():
            print(f"File not found: {path}", file=sys.stderr)
            sys.exit(1)
        result = import_session(path, workspace_id=args.workspace, task_id=args.task, dry_run=args.dry_run)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    parser.print_help()


if __name__ == "__main__":
    main()
