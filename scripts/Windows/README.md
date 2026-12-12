# Windows Eval Bundle Flow

This folder contains the Windows-side evaluation workflow.

## Goal

Move the slow scoring phase to Windows while keeping ingestion, retrieval,
and document/database access on Mac.

Windows should operate on an exported evaluation bundle only.

## Recommended flow

1. Mac runs retrieval / generation and exports a bundle.
2. Windows loads the bundle and runs RAGAS scoring.
3. Windows writes reports and batch summaries.

## Files

- `export_eval_bundle.py`: convert a Mac-side eval result into a lean bundle.
- `validate_eval_bundle.py`: validate bundle schema before scoring.
- `score_eval_bundle.py`: run bundle-only RAGAS scoring.
- `auto_eval_system.py`: compatibility wrapper for the old entrypoint name.
- `windows_eval_core.py`: shared helpers for bundle IO, RAGAS scoring, and reports.

## What Windows does not need

- PostgreSQL / PGVector
- Neo4j
- SQLite FTS5 record manager
- Raw `documents/研报` folders
- NVIDIA embedding access if a local embedding backend is configured

## What Windows does need

- Python
- `ragas`
- `datasets`
- An LLM backend for RAGAS judging, typically DeepSeek
- An embedding backend for RAGAS metrics

If you want the lowest-friction setup, use a local embedding backend on Windows
and keep DeepSeek only for judge calls.

## Optional Aliyun OSS handoff

This folder also contains a CLI-driven handoff layer for Mac <-> Windows eval
coordination. It does not scan directories automatically. Every transfer is
explicitly keyed by `run_id` and `artifact_kind`.

### Environment variables

- `ALIYUN_OSS_SYNC_ENABLED=1`
- `ALIYUN_OSS_UPLOAD_CMD_TEMPLATE`
- `ALIYUN_OSS_DOWNLOAD_CMD_TEMPLATE`
- `ALIYUN_OSS_LIST_CMD_TEMPLATE`
- `ALIYUN_OSS_BUCKET`
- `ALIYUN_OSS_INPUT_PREFIX`
- `ALIYUN_OSS_OUTPUT_PREFIX`
- `ALIYUN_OSS_TRANSFER_INDEX`
- `ALIYUN_OSS_STAGING_ROOT`

The command templates are plain Python `.format(...)` strings. They receive
placeholders such as `{path}`, `{output_path}`, `{file_id}`, `{remote_name}`,
`{folder_id}`, and `{run_id}`.
They should expand to a single CLI invocation, not a shell pipeline.

Example template shapes:

- Upload: `ossutil cp {path} oss://{bucket}/{key} -f`
- List: `ossutil ls oss://{bucket}/{key}`
- Download: `ossutil cp oss://{bucket}/{key} {output_path} -f`

### Common commands

- Export a Mac-side result bundle and upload it:
  - `python scripts/Windows/export_eval_bundle.py --input <mac_result.json> --output <bundle.json> --upload-to-oss --run-id <run_id> --artifact-kind bundle`
- Score a bundle on Windows and upload the outputs:
  - `python scripts/Windows/score_eval_bundle.py --bundle <bundle.json> --publish-to-oss --run-id <run_id>`
- Pull a Windows result back to Mac on demand:
  - `python scripts/Windows/fetch_eval_artifact_from_drive.py --run-id <run_id> --artifact-kind final_summary --suffix .json --output <local_path>`

The fetch path is explicit. No background watcher is used.
