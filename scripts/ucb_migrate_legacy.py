#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.harness.sidecars import emit_chat_turn, import_transcript
from rag.harness.store import DEFAULT_DB_PATH
from rag.harness.ucb.classifier import WriteClass
from rag.harness.ucb.contracts import ContextEnvelope, ContextEventType, ContextScope, RetentionClass
from rag.harness.ucb.retriever import ContextBus
from rag.harness.ucb.watcher import ContextWatcher


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def dedupe_keep_order(items: Iterable[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for raw in items:
        item = str(raw or "").strip()
        if not item:
            continue
        key = item.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
    return out


def detect_source_app(path: Path) -> str:
    lower = str(path).lower()
    if "claude" in lower:
        return "claude"
    return "codex"


@dataclass
class MigrationStats:
    codex_global_turns: int = 0
    codex_im_briefs: int = 0
    codex_rollout_turns: int = 0
    codex_rollout_sessions: int = 0
    transcript_turns: int = 0
    artifact_refs: int = 0
    skipped_by_cursor: int = 0
    skipped_missing: int = 0
    errors: int = 0


class CursorStore:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.state: Dict[str, Dict[str, str]] = {
            "codex_global": {},
            "codex_im": {},
            "codex_rollouts": {},
            "transcripts": {},
            "artifacts": {},
        }
        if path.exists():
            try:
                self.state.update(json.loads(path.read_text(encoding="utf-8")))
            except Exception:
                pass

    def should_skip(self, section: str, key: str, digest: str, force: bool) -> bool:
        if force:
            return False
        return self.state.get(section, {}).get(key) == digest

    def update(self, section: str, key: str, digest: str) -> None:
        self.state.setdefault(section, {})[key] = digest

    def save(self) -> None:
        self.path.write_text(json.dumps(self.state, ensure_ascii=False, indent=2), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Migrate legacy chat/session/artifact context into UCB.")
    parser.add_argument("--workspace", default=str(PROJECT_ROOT), help="Workspace id/path to write into UCB")
    parser.add_argument("--db-path", default=DEFAULT_DB_PATH, help="Path to agent_harness.db")
    parser.add_argument(
        "--sources",
        default="codex_global,codex_im,codex_rollouts,transcripts,artifacts",
        help="Comma-separated: codex_global,codex_im,codex_rollouts,transcripts,artifacts",
    )
    parser.add_argument(
        "--codex-global-path",
        default=str(Path.home() / ".codex" / ".codex-global-state.json"),
        help="Path to Codex global state JSON",
    )
    parser.add_argument(
        "--codex-im-sessions",
        default=str(Path.home() / ".codex-im" / "sessions.json"),
        help="Path to codex-im sessions.json",
    )
    parser.add_argument(
        "--codex-rollout-path",
        action="append",
        default=[],
        help="Codex rollout file or directory (repeatable). If empty, auto-scan ~/.codex/sessions/**/rollout-*.jsonl",
    )
    parser.add_argument(
        "--transcript-path",
        action="append",
        default=[],
        help="Transcript file or directory (repeatable). If directory, scans *.md/*.jsonl/*.json.",
    )
    parser.add_argument(
        "--artifact-path",
        action="append",
        default=[],
        help="Artifact file path (repeatable). If omitted, auto-use router trace/telemetry/evaluation reports when present.",
    )
    parser.add_argument("--session-prefix", default="legacy", help="Prefix for migrated session ids")
    parser.add_argument("--task-id", default="legacy_migration", help="Task id for migrated events")
    parser.add_argument("--dry-run", action="store_true", help="Scan and report without writing UCB")
    parser.add_argument("--force", action="store_true", help="Ignore cursor and reprocess all sources")
    parser.add_argument(
        "--require-write",
        action="store_true",
        help="Return non-zero when no new events are ingested (prevents silent no-op runs).",
    )
    parser.add_argument(
        "--cursor-file",
        default=str(PROJECT_ROOT / "artifacts" / "context_bus" / "export" / "migration_cursor.json"),
        help="Cursor file for idempotent migration",
    )
    parser.add_argument(
        "--report-file",
        default=str(PROJECT_ROOT / "artifacts" / "context_bus" / "export" / "migration_report.json"),
        help="Migration report output",
    )
    parser.add_argument(
        "--chat-write-class",
        choices=[cls.value for cls in WriteClass],
        default=WriteClass.AUTO.value,
        help="Write class for migrated chat-like content: auto/must_full_write/summary_only/ignore",
    )
    return parser.parse_args()


def collect_transcript_files(paths: List[str]) -> List[Path]:
    out: List[Path] = []
    for raw in paths:
        p = Path(raw).expanduser().resolve()
        if p.is_file():
            out.append(p)
            continue
        if p.is_dir():
            for glob in ("**/*.md", "**/*.jsonl", "**/*.json"):
                out.extend(sorted(p.glob(glob)))
    return dedupe_paths(out)


def collect_codex_rollout_files(paths: List[str]) -> List[Path]:
    out: List[Path] = []
    if paths:
        for raw in paths:
            p = Path(raw).expanduser().resolve()
            if p.is_file():
                out.append(p)
                continue
            if p.is_dir():
                out.extend(sorted(p.rglob("rollout-*.jsonl")))
        return dedupe_paths(out)

    default_root = Path.home() / ".codex" / "sessions"
    if default_root.exists():
        out.extend(sorted(default_root.rglob("rollout-*.jsonl")))
    return dedupe_paths(out)


def dedupe_paths(paths: Iterable[Path]) -> List[Path]:
    seen = set()
    out: List[Path] = []
    for p in paths:
        key = str(p)
        if key in seen:
            continue
        seen.add(key)
        out.append(p)
    return out


def default_artifact_paths(workspace: Path) -> List[Path]:
    candidates = [
        workspace / "artifacts" / "router_trace.jsonl",
        workspace / "config" / "rag_telemetry.jsonl",
    ]
    eval_dir = workspace / "evaluation_results"
    if eval_dir.exists():
        candidates.extend(sorted(eval_dir.glob("evaluation_report_*.md"))[-10:])
        candidates.extend(sorted(eval_dir.glob("evaluation_results_*.json"))[-10:])
    return [p for p in dedupe_paths(candidates) if p.exists()]


def extract_session_id_from_rollout(path: Path) -> str:
    text = path.stem
    matches = re.findall(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", text)
    if matches:
        return matches[-1]
    return f"legacy-rollout:{path.stem}"


def extract_message_text(payload: Dict[str, object]) -> str:
    parts: List[str] = []
    for item in (payload.get("content") or []):
        if not isinstance(item, dict):
            continue
        kind = str(item.get("type") or "")
        if kind not in {"input_text", "output_text", "text"}:
            continue
        text = str(item.get("text") or "").strip()
        if text:
            parts.append(text)
    return "\n".join(parts).strip()


def migrate_codex_global(
    *,
    path: Path,
    workspace_id: str,
    session_prefix: str,
    task_id: str,
    dry_run: bool,
    force: bool,
    cursor: CursorStore,
    db_path: str,
    chat_write_class: str,
    stats: MigrationStats,
) -> Tuple[int, List[str]]:
    touched_sessions: List[str] = []
    if not path.exists():
        stats.skipped_missing += 1
        return 0, touched_sessions
    digest = sha256_file(path)
    key = str(path)
    if cursor.should_skip("codex_global", key, digest, force=force):
        stats.skipped_by_cursor += 1
        return 0, touched_sessions
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        stats.errors += 1
        return 0, touched_sessions
    prompts = (
        data.get("electron-persisted-atom-state", {}).get("prompt-history", [])
        if isinstance(data, dict)
        else []
    )
    session_id = f"{session_prefix}-codex-global"
    count = 0
    for idx, prompt in enumerate(prompts, start=1):
        text = str(prompt or "").strip()
        if not text:
            continue
        if not dry_run:
            out_path = emit_chat_turn(
                workspace_id=workspace_id,
                session_id=session_id,
                source_app="codex",
                user_text=text,
                assistant_text="",
                task_id=task_id,
                topic_tags=["legacy", "codex_global", f"prompt_{idx}"],
                write_class=chat_write_class,
                db_path=db_path,
            )
            if out_path:
                count += 1
        else:
            count += 1
    if count:
        cursor.update("codex_global", key, digest)
        touched_sessions.append(session_id)
    stats.codex_global_turns += count
    return count, touched_sessions


def migrate_codex_im(
    *,
    path: Path,
    workspace_id: str,
    session_prefix: str,
    task_id: str,
    dry_run: bool,
    force: bool,
    cursor: CursorStore,
    db_path: str,
    stats: MigrationStats,
) -> Tuple[int, List[str]]:
    touched_sessions: List[str] = []
    if not path.exists():
        stats.skipped_missing += 1
        return 0, touched_sessions
    digest = sha256_file(path)
    key = str(path)
    if cursor.should_skip("codex_im", key, digest, force=force):
        stats.skipped_by_cursor += 1
        return 0, touched_sessions
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        stats.errors += 1
        return 0, touched_sessions

    bindings = (data or {}).get("bindings", {}) if isinstance(data, dict) else {}
    count = 0
    bus = ContextBus(db_path=db_path)
    for binding_key, binding in bindings.items():
        session_id = f"{session_prefix}-codex-im:{binding_key}"
        payload = {
            "binding_key": binding_key,
            "active_workspace_root": binding.get("activeWorkspaceRoot"),
            "thread_id_by_workspace_root": binding.get("threadIdByWorkspaceRoot", {}),
            "updated_at": binding.get("updatedAt"),
        }
        summary = (
            f"codex-im binding `{binding_key}` "
            f"active={payload['active_workspace_root'] or 'none'} "
            f"workspaces={len(payload['thread_id_by_workspace_root'])}"
        )
        if not dry_run:
            env = ContextEnvelope(
                scope=ContextScope(
                    workspace_id=workspace_id,
                    session_id=session_id,
                    task_id=task_id,
                    source_app="codex",
                ),
                ts=utc_now(),
                event_type=ContextEventType.BRIEF_SNAPSHOT,
                retention_class=RetentionClass.LONG,
                topic_tags=["legacy", "codex_im", "binding"],
                excerpt=summary[:3000],
                summary=summary[:4000],
                payload=payload,
                importance=50,
            )
            bus.publish(env)
        touched_sessions.append(session_id)
        count += 1
    if count:
        cursor.update("codex_im", key, digest)
    stats.codex_im_briefs += count
    return count, touched_sessions


def migrate_codex_rollouts(
    *,
    files: List[Path],
    workspace_id: str,
    session_prefix: str,
    task_id: str,
    dry_run: bool,
    force: bool,
    cursor: CursorStore,
    db_path: str,
    chat_write_class: str,
    stats: MigrationStats,
) -> Tuple[int, List[str]]:
    touched_sessions: List[str] = []
    total_turns = 0
    sessions_with_events = set()
    bus = ContextBus(db_path=db_path)

    for file in files:
        if not file.exists():
            stats.skipped_missing += 1
            continue
        digest = sha256_file(file)
        key = str(file)
        if cursor.should_skip("codex_rollouts", key, digest, force=force):
            stats.skipped_by_cursor += 1
            continue

        session_id = extract_session_id_from_rollout(file)
        if session_id.startswith("legacy-rollout:"):
            session_id = f"{session_prefix}-{session_id}"
        file_turns = 0
        try:
            for raw in file.read_text(encoding="utf-8").splitlines():
                if not raw.strip():
                    continue
                obj = json.loads(raw)
                if obj.get("type") != "response_item":
                    continue
                payload = obj.get("payload") or {}
                if not isinstance(payload, dict) or payload.get("type") != "message":
                    continue
                role = str(payload.get("role") or "").lower()
                if role not in {"user", "assistant"}:
                    continue
                text = extract_message_text(payload)
                if not text:
                    continue
                if dry_run:
                    file_turns += 1
                    continue

                ts = str(obj.get("timestamp") or utc_now())
                if ts.endswith("Z"):
                    ts = ts[:-1] + "+00:00"
                user_text = text if role == "user" else ""
                assistant_text = text if role == "assistant" else ""
                excerpt = f"{role}: {text[:1000]}"
                env = ContextEnvelope(
                    scope=ContextScope(
                        workspace_id=workspace_id,
                        session_id=session_id,
                        thread_id=session_id,
                        task_id=task_id,
                        source_app="codex",
                    ),
                    ts=ts,
                    event_type=ContextEventType.CHAT_TURN,
                    retention_class=RetentionClass.SHORT,
                    topic_tags=["legacy", "codex_rollout", f"role_{role}"],
                    excerpt=excerpt[:4000],
                    summary=excerpt[:4000],
                    payload={
                        "role": role,
                        "user_text_excerpt": user_text[:1200],
                        "assistant_text_excerpt": assistant_text[:2000],
                        "source_file": str(file),
                        "legacy_chat_write_class": chat_write_class,
                    },
                    raw_text=(f"[{role}]\n{text}" if chat_write_class == WriteClass.MUST_FULL_WRITE.value else None),
                    need_raw=False,
                    importance=40,
                )
                if chat_write_class == WriteClass.IGNORE.value:
                    continue
                if chat_write_class == WriteClass.MUST_FULL_WRITE.value:
                    env.need_raw = True
                    env.retention_class = RetentionClass.LONG
                    env.importance = max(int(env.importance), 90)
                    env.topic_tags = dedupe_keep_order(list(env.topic_tags) + [WriteClass.MUST_FULL_WRITE.value])
                elif chat_write_class == WriteClass.SUMMARY_ONLY.value:
                    env.need_raw = False
                    env.raw_text = None
                    env.topic_tags = dedupe_keep_order(list(env.topic_tags) + [WriteClass.SUMMARY_ONLY.value])
                bus.publish(env)
                file_turns += 1
        except Exception:
            stats.errors += 1
            continue

        if file_turns > 0:
            total_turns += file_turns
            sessions_with_events.add(session_id)
            cursor.update("codex_rollouts", key, digest)
            touched_sessions.append(session_id)

    stats.codex_rollout_turns += total_turns
    stats.codex_rollout_sessions += len(sessions_with_events)
    return total_turns, dedupe_keep_order(touched_sessions)


def migrate_transcripts(
    *,
    files: List[Path],
    workspace_id: str,
    session_prefix: str,
    task_id: str,
    dry_run: bool,
    force: bool,
    cursor: CursorStore,
    db_path: str,
    chat_write_class: str,
    stats: MigrationStats,
) -> Tuple[int, List[str]]:
    touched_sessions: List[str] = []
    total = 0
    for file in files:
        if not file.exists():
            stats.skipped_missing += 1
            continue
        digest = sha256_file(file)
        key = str(file)
        if cursor.should_skip("transcripts", key, digest, force=force):
            stats.skipped_by_cursor += 1
            continue
        session_id = f"{session_prefix}-transcript:{file.stem}"
        source_app = detect_source_app(file)
        if not dry_run:
            count = import_transcript(
                workspace_id=workspace_id,
                session_id=session_id,
                source_app=source_app,
                file_path=str(file),
                task_id=task_id,
                topic_tags=["legacy", "transcript", source_app],
                write_class=chat_write_class,
                db_path=db_path,
            )
        else:
            text = file.read_text(encoding="utf-8")
            count = len(text.splitlines())
        if count:
            total += count
            touched_sessions.append(session_id)
            cursor.update("transcripts", key, digest)
    stats.transcript_turns += total
    return total, touched_sessions


def migrate_artifacts(
    *,
    files: List[Path],
    workspace_id: str,
    session_prefix: str,
    task_id: str,
    dry_run: bool,
    force: bool,
    cursor: CursorStore,
    db_path: str,
    stats: MigrationStats,
) -> Tuple[int, List[str]]:
    touched_sessions: List[str] = []
    session_id = f"{session_prefix}-artifacts"
    bus = ContextBus(db_path=db_path)
    total = 0
    for file in files:
        if not file.exists():
            stats.skipped_missing += 1
            continue
        digest = sha256_file(file)
        key = str(file)
        if cursor.should_skip("artifacts", key, digest, force=force):
            stats.skipped_by_cursor += 1
            continue
        summary = f"artifact_ref path={file} size={file.stat().st_size} sha256={digest[:12]}"
        payload = {
            "path": str(file),
            "size_bytes": int(file.stat().st_size),
            "sha256": digest,
            "kind": file.suffix.lower().lstrip("."),
        }
        if not dry_run:
            env = ContextEnvelope(
                scope=ContextScope(
                    workspace_id=workspace_id,
                    session_id=session_id,
                    task_id=task_id,
                    source_app="harness",
                ),
                ts=utc_now(),
                event_type=ContextEventType.ARTIFACT_REF,
                retention_class=RetentionClass.LONG,
                topic_tags=dedupe_keep_order(["legacy", "artifact", file.stem]),
                excerpt=summary[:3000],
                summary=summary[:4000],
                payload=payload,
                importance=35,
            )
            bus.publish(env)
        total += 1
        cursor.update("artifacts", key, digest)
    if total:
        touched_sessions.append(session_id)
    stats.artifact_refs += total
    return total, touched_sessions


def run() -> int:
    args = parse_args()
    workspace_path = Path(args.workspace).expanduser().resolve()
    workspace_id = str(workspace_path)
    enabled_sources = {part.strip() for part in args.sources.split(",") if part.strip()}

    cursor = CursorStore(Path(args.cursor_file).expanduser().resolve())
    stats = MigrationStats()
    touched_sessions: List[str] = []

    if "codex_global" in enabled_sources:
        _, sessions = migrate_codex_global(
            path=Path(args.codex_global_path).expanduser().resolve(),
            workspace_id=workspace_id,
            session_prefix=args.session_prefix,
            task_id=args.task_id,
            dry_run=args.dry_run,
            force=args.force,
            cursor=cursor,
            db_path=args.db_path,
            chat_write_class=args.chat_write_class,
            stats=stats,
        )
        touched_sessions.extend(sessions)

    if "codex_im" in enabled_sources:
        _, sessions = migrate_codex_im(
            path=Path(args.codex_im_sessions).expanduser().resolve(),
            workspace_id=workspace_id,
            session_prefix=args.session_prefix,
            task_id=args.task_id,
            dry_run=args.dry_run,
            force=args.force,
            cursor=cursor,
            db_path=args.db_path,
            stats=stats,
        )
        touched_sessions.extend(sessions)

    if "codex_rollouts" in enabled_sources:
        rollout_files = collect_codex_rollout_files(args.codex_rollout_path)
        _, sessions = migrate_codex_rollouts(
            files=rollout_files,
            workspace_id=workspace_id,
            session_prefix=args.session_prefix,
            task_id=args.task_id,
            dry_run=args.dry_run,
            force=args.force,
            cursor=cursor,
            db_path=args.db_path,
            chat_write_class=args.chat_write_class,
            stats=stats,
        )
        touched_sessions.extend(sessions)

    if "transcripts" in enabled_sources:
        transcript_files = collect_transcript_files(args.transcript_path)
        _, sessions = migrate_transcripts(
            files=transcript_files,
            workspace_id=workspace_id,
            session_prefix=args.session_prefix,
            task_id=args.task_id,
            dry_run=args.dry_run,
            force=args.force,
            cursor=cursor,
            db_path=args.db_path,
            chat_write_class=args.chat_write_class,
            stats=stats,
        )
        touched_sessions.extend(sessions)

    if "artifacts" in enabled_sources:
        artifact_files = (
            [Path(p).expanduser().resolve() for p in args.artifact_path]
            if args.artifact_path
            else default_artifact_paths(workspace_path)
        )
        _, sessions = migrate_artifacts(
            files=artifact_files,
            workspace_id=workspace_id,
            session_prefix=args.session_prefix,
            task_id=args.task_id,
            dry_run=args.dry_run,
            force=args.force,
            cursor=cursor,
            db_path=args.db_path,
            stats=stats,
        )
        touched_sessions.extend(sessions)

    watcher_result = {"ingested": 0, "failed": 0}
    compacted_sessions = 0
    if not args.dry_run:
        watcher = ContextWatcher(db_path=args.db_path)
        watcher_result = watcher.poll_once()
        bus = ContextBus(db_path=args.db_path)
        for session_id in dedupe_keep_order(touched_sessions):
            if bus.compact(session_id=session_id, workspace_id=workspace_id):
                compacted_sessions += 1
        cursor.save()

    report = {
        "timestamp": utc_now(),
        "workspace_id": workspace_id,
        "db_path": str(Path(args.db_path).expanduser().resolve()),
        "dry_run": bool(args.dry_run),
        "sources": sorted(enabled_sources),
        "stats": asdict(stats),
        "watcher_result": watcher_result,
        "compacted_sessions": int(compacted_sessions),
        "touched_sessions": dedupe_keep_order(touched_sessions),
        "touched_session_count": len(dedupe_keep_order(touched_sessions)),
        "cursor_file": str(Path(args.cursor_file).expanduser().resolve()),
    }

    report_path = Path(args.report_file).expanduser().resolve()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if stats.errors != 0:
        return 2
    if args.require_write and not args.dry_run and int(watcher_result.get("ingested", 0)) == 0:
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
