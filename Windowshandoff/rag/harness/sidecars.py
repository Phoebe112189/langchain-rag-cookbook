from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple

from .store import DEFAULT_DB_PATH
from .ucb.classifier import WriteClass, classify_event
from .ucb.contracts import ContextEnvelope, ContextEventType, ContextScope
from .ucb.redactor import clip_text, summarize_terminal_output
from .ucb.retriever import ContextBus


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _dedupe_tags(tags: Iterable[str] | None) -> List[str]:
    seen = set()
    out: List[str] = []
    for raw in tags or []:
        tag = str(raw or "").strip().lower()
        if not tag or tag in seen:
            continue
        seen.add(tag)
        out.append(tag)
    return out


def emit_chat_turn(
    *,
    workspace_id: str,
    session_id: str,
    source_app: str,
    user_text: str,
    assistant_text: str,
    thread_id: str | None = None,
    task_id: str | None = None,
    run_id: str | None = None,
    topic_tags: Iterable[str] | None = None,
    write_class: str = "auto",
    db_path: str = DEFAULT_DB_PATH,
) -> str:
    base_tags = _dedupe_tags(topic_tags)
    decision = classify_event(
        event_type=ContextEventType.CHAT_TURN,
        topic_tags=base_tags,
        text_a=user_text,
        text_b=assistant_text,
        requested_write_class=write_class,
    )
    if decision.write_class == WriteClass.IGNORE:
        return ""

    bus = ContextBus(db_path=db_path)
    excerpt_parts = []
    if user_text.strip():
        excerpt_parts.append(f"user: {user_text.strip()[:400]}")
    if assistant_text.strip():
        excerpt_parts.append(f"assistant: {assistant_text.strip()[:800]}")
    summary = "\n".join(excerpt_parts)
    merged_tags = _dedupe_tags(base_tags + decision.extra_tags)
    need_raw = decision.write_class == WriteClass.MUST_FULL_WRITE
    envelope = ContextEnvelope(
        scope=ContextScope(
            workspace_id=workspace_id,
            session_id=session_id,
            thread_id=thread_id,
            task_id=task_id,
            run_id=run_id,
            source_app=source_app,
        ),
        ts=_now(),
        event_type=ContextEventType.CHAT_TURN,
        retention_class=decision.retention_class,
        topic_tags=merged_tags,
        excerpt=summary[:4000],
        summary=summary[:4000],
        payload={
            "user_text_excerpt": user_text[:1200],
            "assistant_text_excerpt": assistant_text[:2000],
            "ucb_write_class": decision.write_class.value,
            "ucb_classification_reason": decision.reason,
        },
        raw_text=((f"[user]\n{user_text}\n\n[assistant]\n{assistant_text}\n").strip() if need_raw else None),
        need_raw=need_raw,
        importance=max(int(decision.importance), 40),
    )
    return bus.publish(envelope)


def run_shell_with_context(
    *,
    command: Sequence[str],
    workspace_id: str,
    session_id: str,
    source_app: str = "shell",
    cwd: str | None = None,
    thread_id: str | None = None,
    task_id: str | None = None,
    run_id: str | None = None,
    topic_tags: Iterable[str] | None = None,
    write_class: str = "auto",
    db_path: str = DEFAULT_DB_PATH,
) -> int:
    proc = subprocess.run(
        list(command),
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.stdout:
        sys.stdout.write(proc.stdout)
    if proc.stderr:
        sys.stderr.write(proc.stderr)

    bus = ContextBus(db_path=db_path)
    cmd_str = " ".join(command)
    combined_output = (
        f"$ {cmd_str}\n"
        f"[cwd] {cwd or str(Path.cwd())}\n"
        f"[exit_code] {proc.returncode}\n\n"
        f"[stdout]\n{proc.stdout or ''}\n\n"
        f"[stderr]\n{proc.stderr or ''}"
    )
    base_tags = _dedupe_tags(list(topic_tags or []) + [Path(command[0]).name])
    decision = classify_event(
        event_type=ContextEventType.TERMINAL_COMMAND,
        topic_tags=base_tags,
        text_a=combined_output,
        command_text=cmd_str,
        exit_code=int(proc.returncode),
        requested_write_class=write_class,
    )
    if decision.write_class == WriteClass.IGNORE:
        return int(proc.returncode)

    need_raw = decision.write_class == WriteClass.MUST_FULL_WRITE
    merged_tags = _dedupe_tags(base_tags + decision.extra_tags)
    summary = f"cmd={cmd_str} exit_code={proc.returncode}"
    terminal_event = ContextEnvelope(
        scope=ContextScope(
            workspace_id=workspace_id,
            session_id=session_id,
            thread_id=thread_id,
            task_id=task_id,
            run_id=run_id,
            source_app=source_app,
        ),
        ts=_now(),
        event_type=ContextEventType.TERMINAL_COMMAND,
        retention_class=decision.retention_class,
        topic_tags=merged_tags,
        excerpt=summarize_terminal_output(combined_output),
        summary=summary,
        payload={
            "command": list(command),
            "cwd": cwd or str(Path.cwd()),
            "exit_code": int(proc.returncode),
            "stdout_excerpt": clip_text(proc.stdout or "", head=800, tail=400),
            "stderr_excerpt": clip_text(proc.stderr or "", head=800, tail=400),
            "ucb_write_class": decision.write_class.value,
            "ucb_classification_reason": decision.reason,
        },
        raw_text=(combined_output if need_raw else None),
        need_raw=need_raw,
        importance=max(int(decision.importance), (60 if proc.returncode else 30)),
    )
    bus.publish(terminal_event)

    if need_raw and len(combined_output.encode("utf-8")) > 8192:
        output_event = ContextEnvelope(
            scope=terminal_event.scope,
            ts=_now(),
            event_type=ContextEventType.TERMINAL_OUTPUT_CHUNK,
            retention_class=decision.retention_class,
            topic_tags=terminal_event.topic_tags,
            excerpt=summarize_terminal_output(combined_output),
            summary=f"terminal output chunk for `{cmd_str}`",
            payload={
                "command": cmd_str,
                "exit_code": int(proc.returncode),
                "ucb_write_class": decision.write_class.value,
                "ucb_classification_reason": decision.reason,
            },
            raw_text=combined_output,
            need_raw=True,
            importance=20,
        )
        bus.publish(output_event)
    return int(proc.returncode)


def import_transcript(
    *,
    workspace_id: str,
    session_id: str,
    source_app: str,
    file_path: str,
    thread_id: str | None = None,
    task_id: str | None = None,
    run_id: str | None = None,
    topic_tags: Iterable[str] | None = None,
    format_hint: str = "auto",
    write_class: str = "auto",
    db_path: str = DEFAULT_DB_PATH,
) -> int:
    path = Path(file_path)
    text = path.read_text(encoding="utf-8")
    turns = parse_transcript_turns(text=text, format_hint=format_hint)
    count = 0
    base_tags = _dedupe_tags(list(topic_tags or []) + [source_app, "transcript"])
    for idx, (user_text, assistant_text) in enumerate(turns, start=1):
        out_path = emit_chat_turn(
            workspace_id=workspace_id,
            session_id=session_id,
            source_app=source_app,
            user_text=user_text,
            assistant_text=assistant_text,
            thread_id=thread_id,
            task_id=task_id,
            run_id=run_id,
            topic_tags=base_tags + [f"turn_{idx}"],
            write_class=write_class,
            db_path=db_path,
        )
        if out_path:
            count += 1
    return count


def parse_transcript_turns(text: str, format_hint: str = "auto") -> List[Tuple[str, str]]:
    hint = (format_hint or "auto").lower()
    if hint in {"jsonl", "json"}:
        return _parse_jsonl_turns(text)
    if hint == "markdown":
        return _parse_markdown_turns(text)
    if text.lstrip().startswith("{") or text.lstrip().startswith("["):
        parsed = _parse_jsonl_turns(text)
        if parsed:
            return parsed
    return _parse_markdown_turns(text)


def _parse_jsonl_turns(text: str) -> List[Tuple[str, str]]:
    roles: List[Tuple[str, str]] = []
    raw = text.strip()
    if not raw:
        return []
    if raw.startswith("["):
        items = json.loads(raw)
    else:
        items = [json.loads(line) for line in raw.splitlines() if line.strip()]
    for item in items:
        role = str(item.get("role", "")).lower()
        content = str(item.get("content", "")).strip()
        if role and content:
            roles.append((role, content))
    return _pair_roles(roles)


def _parse_markdown_turns(text: str) -> List[Tuple[str, str]]:
    roles: List[Tuple[str, str]] = []
    current_role: str | None = None
    buffer: List[str] = []

    def flush() -> None:
        nonlocal current_role, buffer
        if current_role and buffer:
            roles.append((current_role, "\n".join(buffer).strip()))
        current_role = None
        buffer = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        normalized = line.lower().strip("#*` ").rstrip(":")
        if normalized in {"user", "human"}:
            flush()
            current_role = "user"
            continue
        if normalized in {"assistant", "claude", "codex"}:
            flush()
            current_role = "assistant"
            continue
        if line.startswith("User:") or line.startswith("Human:"):
            flush()
            current_role = "user"
            buffer.append(line.split(":", 1)[1].strip())
            continue
        if line.startswith("Assistant:") or line.startswith("Claude:") or line.startswith("Codex:"):
            flush()
            current_role = "assistant"
            buffer.append(line.split(":", 1)[1].strip())
            continue
        if current_role:
            buffer.append(raw_line)
    flush()
    return _pair_roles(roles)


def _pair_roles(roles: List[Tuple[str, str]]) -> List[Tuple[str, str]]:
    turns: List[Tuple[str, str]] = []
    current_user = ""
    for role, content in roles:
        if role == "user":
            if current_user:
                turns.append((current_user, ""))
            current_user = content
        elif role == "assistant":
            turns.append((current_user, content))
            current_user = ""
    if current_user:
        turns.append((current_user, ""))
    return turns
