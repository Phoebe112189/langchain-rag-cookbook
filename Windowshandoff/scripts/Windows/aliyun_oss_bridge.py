from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
for env_path in (PROJECT_ROOT / ".env", PROJECT_ROOT.parent / ".env"):
    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=True)
load_dotenv(override=True)


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def _json_load_if_possible(blob: str) -> Any:
    try:
        return json.loads(blob)
    except Exception:
        return None


def _walk_json_for_file_ids(obj: Any) -> List[str]:
    found: List[str] = []
    if isinstance(obj, dict):
        for key, value in obj.items():
            lower_key = str(key).lower()
            if lower_key in {"id", "fileid", "file_id", "objectid", "object_id", "key"}:
                if isinstance(value, str) and value.strip():
                    found.append(value.strip())
            found.extend(_walk_json_for_file_ids(value))
    elif isinstance(obj, list):
        for value in obj:
            found.extend(_walk_json_for_file_ids(value))
    return found


def _extract_file_ids(text: str) -> List[str]:
    candidates: List[str] = []
    if not text:
        return candidates

    json_payload = _json_load_if_possible(text.strip())
    if json_payload is not None:
        candidates.extend(_walk_json_for_file_ids(json_payload))

    patterns = [
        r"oss://([^/\s]+)/(?:\"?)([A-Za-z0-9._\-/]+)(?:\"?)",
        r"(?:object[_\s-]?key|key)\s*[:=]\s*([A-Za-z0-9._\-/]+)",
        r"(?:object[_\s-]?id|id)\s*[:=]\s*([A-Za-z0-9._\-/]+)",
    ]
    for pattern in patterns:
        for match in re.findall(pattern, text, flags=re.IGNORECASE):
            if isinstance(match, tuple):
                # oss://bucket/key -> keep key
                candidates.append(match[-1])
            else:
                candidates.append(match)

    deduped: List[str] = []
    seen = set()
    for item in candidates:
        if item not in seen:
            seen.add(item)
            deduped.append(item)
    return deduped


def _strip_suffix(path: Path) -> str:
    suffix = "".join(path.suffixes)
    return suffix if suffix else ".json"


def infer_run_id_from_path(path: Path) -> str:
    resolved = path.expanduser().resolve()
    for parent in resolved.parents:
        if parent.name == "eval_batches" and parent.parent != parent:
            try:
                rel = resolved.relative_to(parent)
                if rel.parts:
                    return rel.parts[0]
            except Exception:
                pass
    stem = resolved.stem
    stem = re.sub(r"^evaluation_results_", "", stem)
    stem = re.sub(r"^bundle_", "", stem)
    stem = re.sub(r"^final_(?:merged_results|summary|report)_", "", stem)
    stem = re.sub(r"_(\d{8}_\d{6})$", "", stem)
    return stem or "run"


def infer_artifact_kind(path: Path) -> str:
    stem = path.stem
    stem = re.sub(r"_(\d{8}_\d{6})$", "", stem)
    return stem or "artifact"


def _format_template(template: str, **kwargs: Any) -> str:
    payload = {k: ("" if v is None else str(v)) for k, v in kwargs.items()}
    return template.format(**payload)


@dataclass
class AliyunOSSBridge:
    upload_cmd_template: Optional[str] = None
    download_cmd_template: Optional[str] = None
    list_cmd_template: Optional[str] = None
    bucket: Optional[str] = None
    input_prefix: Optional[str] = None
    output_prefix: Optional[str] = None
    sync_enabled: bool = False
    side: str = "mac"
    artifact_prefix: str = "rag-eval"
    staging_root: Path = field(default_factory=lambda: Path(tempfile.gettempdir()) / "langchainrag_aliyun_oss")
    transfer_index_path: Path = field(
        default_factory=lambda: PROJECT_ROOT / "test_outputs" / "aliyun_oss_transfers" / "transfer_index.json"
    )

    @classmethod
    def from_env(cls, *, side: str = "mac") -> "AliyunOSSBridge":
        return cls(
            upload_cmd_template=os.getenv("ALIYUN_OSS_UPLOAD_CMD_TEMPLATE") or None,
            download_cmd_template=os.getenv("ALIYUN_OSS_DOWNLOAD_CMD_TEMPLATE") or None,
            list_cmd_template=os.getenv("ALIYUN_OSS_LIST_CMD_TEMPLATE") or None,
            bucket=os.getenv("ALIYUN_OSS_BUCKET") or None,
            input_prefix=os.getenv("ALIYUN_OSS_INPUT_PREFIX") or None,
            output_prefix=os.getenv("ALIYUN_OSS_OUTPUT_PREFIX") or None,
            sync_enabled=_env_bool("ALIYUN_OSS_SYNC_ENABLED", False),
            side=side,
            artifact_prefix=os.getenv("ALIYUN_OSS_ARTIFACT_PREFIX", "rag-eval"),
            staging_root=Path(os.getenv("ALIYUN_OSS_STAGING_ROOT", str(Path(tempfile.gettempdir()) / "langchainrag_aliyun_oss"))).expanduser(),
            transfer_index_path=Path(
                os.getenv(
                    "ALIYUN_OSS_TRANSFER_INDEX",
                    str(PROJECT_ROOT / "test_outputs" / "aliyun_oss_transfers" / "transfer_index.json"),
                )
            ).expanduser(),
        )

    @property
    def enabled(self) -> bool:
        return self.sync_enabled and bool(self.upload_cmd_template or self.download_cmd_template or self.list_cmd_template)

    def _run(self, command: str, *, cwd: Optional[Path] = None) -> Dict[str, Any]:
        args = shlex.split(command, posix=os.name != "nt")
        proc = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"Aliyun OSS CLI failed (code={proc.returncode})\n"
                f"cmd: {command}\n"
                f"stdout: {proc.stdout}\n"
                f"stderr: {proc.stderr}"
            )
        return {
            "command": command,
            "returncode": proc.returncode,
            "stdout": proc.stdout or "",
            "stderr": proc.stderr or "",
        }

    def _load_index(self) -> Dict[str, Any]:
        if not self.transfer_index_path.exists():
            return {"updated_at": None, "records": []}
        try:
            return json.loads(self.transfer_index_path.read_text(encoding="utf-8"))
        except Exception:
            return {"updated_at": None, "records": []}

    def _save_index(self, index: Dict[str, Any]) -> None:
        index["updated_at"] = datetime.now().isoformat()
        _ensure_dir(self.transfer_index_path.parent)
        self.transfer_index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")

    def _record_transfer(self, record: Dict[str, Any]) -> Dict[str, Any]:
        index = self._load_index()
        records = index.setdefault("records", [])
        key = (
            str(record.get("run_id") or ""),
            str(record.get("artifact_kind") or ""),
            str(record.get("direction") or ""),
            str(record.get("remote_name") or ""),
        )
        for idx, existing in enumerate(records):
            existing_key = (
                str(existing.get("run_id") or ""),
                str(existing.get("artifact_kind") or ""),
                str(existing.get("direction") or ""),
                str(existing.get("remote_name") or ""),
            )
            if existing_key == key:
                records[idx] = record
                break
        else:
            records.append(record)
        self._save_index(index)
        return record

    def _staged_path(self, local_path: Path, remote_name: str, run_id: str) -> Path:
        stage_dir = self.staging_root / run_id
        _ensure_dir(stage_dir)
        staged = stage_dir / remote_name
        if staged.exists():
            try:
                staged.unlink()
            except OSError:
                pass
        shutil.copy2(local_path, staged)
        return staged

    def compose_remote_name(self, *, run_id: str, artifact_kind: str, local_path: Path) -> str:
        return f"{run_id}__{artifact_kind}{_strip_suffix(local_path)}"

    def resolve_remote_name(
        self,
        *,
        run_id: str,
        artifact_kind: str,
        local_path: Optional[Path] = None,
        suffix: str = ".json",
    ) -> str:
        if local_path is not None:
            return self.compose_remote_name(run_id=run_id, artifact_kind=artifact_kind, local_path=local_path)
        suffix = suffix if suffix.startswith(".") else f".{suffix}"
        return f"{run_id}__{artifact_kind}{suffix}"

    def upload_file(
        self,
        local_path: Path,
        *,
        run_id: str,
        artifact_kind: str,
        bucket: Optional[str] = None,
        remote_name: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        local_path = local_path.expanduser().resolve()
        if not local_path.exists():
            raise FileNotFoundError(f"upload target not found: {local_path}")

        remote_name = remote_name or self.compose_remote_name(run_id=run_id, artifact_kind=artifact_kind, local_path=local_path)
        bucket = bucket or self.bucket or ""
        metadata = metadata or {}
        object_key = f"{self.output_prefix.rstrip('/')}/{remote_name}" if self.output_prefix else remote_name

        if not self.enabled or not self.upload_cmd_template:
            return self._record_transfer(
                {
                    "direction": "upload",
                    "side": self.side,
                    "run_id": run_id,
                    "artifact_kind": artifact_kind,
                    "local_path": str(local_path),
                    "remote_name": remote_name,
                    "bucket": bucket,
                    "object_key": object_key,
                    "file_id": None,
                    "uploaded_at": datetime.now().isoformat(),
                    "skipped": True,
                    "reason": "aliyun_oss_sync_disabled",
                    "metadata": metadata,
                }
            )

        staged_path = self._staged_path(local_path, remote_name, run_id)
        command = _format_template(
            self.upload_cmd_template,
            path=staged_path,
            local_path=staged_path,
            file_path=staged_path,
            source_path=local_path,
            bucket=bucket,
            remote_name=remote_name,
            object_key=object_key,
            key=object_key,
            artifact_kind=artifact_kind,
            run_id=run_id,
            side=self.side,
            metadata_json=json.dumps(metadata, ensure_ascii=False),
        )
        result = self._run(command, cwd=staged_path.parent)
        file_ids = _extract_file_ids(result["stdout"] + "\n" + result["stderr"])
        record = {
            "direction": "upload",
            "side": self.side,
            "run_id": run_id,
            "artifact_kind": artifact_kind,
            "local_path": str(local_path),
            "staged_path": str(staged_path),
            "remote_name": remote_name,
            "bucket": bucket,
            "object_key": object_key,
            "file_id": file_ids[0] if file_ids else None,
            "uploaded_at": datetime.now().isoformat(),
            "command": result["command"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
            "metadata": metadata,
        }
        return self._record_transfer(record)

    def _load_existing_record(self, *, run_id: str, artifact_kind: str, direction: Optional[str] = None) -> Optional[Dict[str, Any]]:
        index = self._load_index()
        for record in index.get("records", []):
            if str(record.get("run_id")) != str(run_id):
                continue
            if str(record.get("artifact_kind")) != str(artifact_kind):
                continue
            if direction is not None and str(record.get("direction")) != str(direction):
                continue
            return record
        return None

    def list_files(self, *, query: str, bucket: Optional[str] = None) -> Dict[str, Any]:
        bucket = bucket or self.bucket or ""
        if not self.enabled or not self.list_cmd_template:
            return {"skipped": True, "reason": "aliyun_oss_sync_disabled", "query": query, "bucket": bucket}
        command = _format_template(
            self.list_cmd_template,
            query=query,
            bucket=bucket,
            artifact_prefix=self.artifact_prefix,
            side=self.side,
        )
        result = self._run(command)
        file_ids = _extract_file_ids(result["stdout"] + "\n" + result["stderr"])
        return {
            "command": result["command"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
            "bucket": bucket,
            "query": query,
            "file_ids": file_ids,
            "file_id": file_ids[0] if file_ids else None,
        }

    def resolve_remote_file_id(
        self,
        *,
        run_id: str,
        artifact_kind: str,
        bucket: Optional[str] = None,
        suffix: str = ".json",
    ) -> Dict[str, Any]:
        remote_name = self.resolve_remote_name(run_id=run_id, artifact_kind=artifact_kind, suffix=suffix)
        record = self._load_existing_record(run_id=run_id, artifact_kind=artifact_kind)
        if record and record.get("file_id"):
            return {"remote_name": remote_name, "file_id": record["file_id"], "source": "local_index", "record": record}
        listed = self.list_files(query=remote_name, bucket=bucket)
        return {
            "remote_name": remote_name,
            "file_id": listed.get("file_id"),
            "source": "cli_list" if listed.get("file_id") else "not_found",
            "listing": listed,
        }

    def download_file(
        self,
        *,
        run_id: str,
        artifact_kind: str,
        output_path: Path,
        bucket: Optional[str] = None,
        suffix: str = ".json",
    ) -> Dict[str, Any]:
        output_path = output_path.expanduser().resolve()
        _ensure_dir(output_path.parent)
        bucket = bucket or self.bucket or ""
        if not self.enabled or not self.download_cmd_template:
            return {
                "skipped": True,
                "reason": "aliyun_oss_sync_disabled",
                "run_id": run_id,
                "artifact_kind": artifact_kind,
                "output_path": str(output_path),
            }

        resolution = self.resolve_remote_file_id(
            run_id=run_id,
            artifact_kind=artifact_kind,
            bucket=bucket,
            suffix=suffix,
        )
        remote_name = resolution["remote_name"]
        object_key = f"{self.output_prefix.rstrip('/')}/{remote_name}" if self.output_prefix else remote_name
        file_id = resolution.get("file_id")
        command = _format_template(
            self.download_cmd_template,
            file_id=file_id or "",
            remote_name=remote_name,
            output_path=output_path,
            path=output_path,
            bucket=bucket,
            object_key=object_key,
            key=object_key,
            run_id=run_id,
            artifact_kind=artifact_kind,
            side=self.side,
        )
        result = self._run(command, cwd=output_path.parent)
        if not output_path.exists():
            raise RuntimeError(f"download command completed but output missing: {output_path}")
        record = {
            "direction": "download",
            "side": self.side,
            "run_id": run_id,
            "artifact_kind": artifact_kind,
            "remote_name": remote_name,
            "bucket": bucket,
            "object_key": object_key,
            "file_id": file_id,
            "output_path": str(output_path),
            "downloaded_at": datetime.now().isoformat(),
            "command": result["command"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
        }
        return self._record_transfer(record)


def maybe_sync_artifacts(
    *,
    artifacts: Sequence[Path],
    run_id: str,
    side: str,
    artifact_kind_overrides: Optional[Dict[str, str]] = None,
    bucket: Optional[str] = None,
) -> List[Dict[str, Any]]:
    bridge = AliyunOSSBridge.from_env(side=side)
    if not bridge.enabled:
        return []
    results: List[Dict[str, Any]] = []
    overrides = artifact_kind_overrides or {}
    for artifact in artifacts:
        artifact_path = Path(artifact)
        if not artifact_path.exists():
            continue
        artifact_kind = overrides.get(artifact_path.name) or infer_artifact_kind(artifact_path)
        results.append(
            bridge.upload_file(
                artifact_path,
                run_id=run_id,
                artifact_kind=artifact_kind,
                bucket=bucket,
            )
        )
    return results

