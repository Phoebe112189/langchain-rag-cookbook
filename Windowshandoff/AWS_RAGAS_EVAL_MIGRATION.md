# AWS Migration Plan for RAGAS Evaluation

## Scope

Move the existing bundle-only RAGAS scoring workflow from Windows execution to AWS Batch, while preserving metric logic and output schema as much as possible.

This plan is based on existing repository assets, not a greenfield redesign.

## Current Workflow (Windows-oriented)

1. Export lean eval bundle:
`scripts/Windows/export_eval_bundle.py`
2. Validate bundle:
`scripts/Windows/validate_eval_bundle.py`
3. Score bundle:
`scripts/Windows/score_eval_bundle.py`
4. Core metric logic:
`scripts/Windows/windows_eval_core.py`
5. Optional artifact publishing currently uses Aliyun bridge.

## AWS Target Workflow

1. Prepare bundle (locally or in cloud pre-step).
2. Submit AWS Batch job.
3. Batch container runs scoring command and writes artifacts.
4. Upload artifacts to S3 as canonical storage.
5. Optionally trigger downstream consumers via SQS/S3 events.

## Reusable Assets in This Repo

- Cloud worker entrypoint:
`scripts/cloud/cloud_worker.py`
- Batch submit helper:
`scripts/deploy/submit_batch_job.sh`
- Container base:
`docker/cloud/Dockerfile`
- Existing queue and local apply path (optional downstream):
`scripts/fetch_graph_write_queue_from_s3.py`
`scripts/local_sqs_daemon.py`
`scripts/apply_graph_writes.py`

## Required Changes for AWS RAGAS Cutover

### 1) Decouple scoring from Windows naming and OSS coupling

Current:
- `scripts/cloud/cloud_worker.py` calls:
`scripts/Windows/score_eval_bundle.py`
- publish flag is `--publish-to-oss`

Target:
- Keep logic but move shared scorer to neutral module, for example:
`scripts/eval/eval_core.py`
- Replace OSS-specific publish branch with S3-native publish branch (`boto3`).
- Keep current output JSON contracts to avoid downstream breakage.

### 2) Add AWS-native artifact contract

Recommended S3 keys:
- `s3://<bucket>/eval/<run_id>/bundle.json`
- `s3://<bucket>/eval/<run_id>/final_results.json`
- `s3://<bucket>/eval/<run_id>/final_summary.json`
- `s3://<bucket>/eval/<run_id>/quality_report.md`

### 3) Extend batch submit script for scoring mode

Current submit helper already supports command override, but default example is graph queue normalization.

Add or document a scoring override:
- `python -m scripts.cloud.cloud_worker score --bundle <bundle> --run-id <run_id> --output-dir /workspace/test_outputs/windows_eval`

### 4) Pin runtime dependencies for stable batch execution

Use container image built from:
`docker/cloud/Dockerfile`

Pin at least:
- `ragas`
- `datasets`
- `langchain*` variants used by scorer
- embedding backend libs (local or API mode)

### 5) Add golden-set parity gate before cutover

Run the same bundle in both paths:
- Windows baseline
- AWS Batch candidate

Gate production cutover by threshold:
- metric deltas under agreed tolerance
- no schema regressions
- timeout/error rates within threshold

## Minimal Migration Sequence

1. Keep current scorer logic unchanged, run it in AWS container via cloud worker.
2. Disable OSS publish path for AWS run; upload artifacts to S3 after scoring.
3. Validate output parity against current Windows baseline.
4. Refactor module naming and publish interface after parity is stable.

This sequence minimizes risk and shortens time-to-cutover.

## Commands (Reference)

### Submit Batch Job

```bash
./scripts/deploy/submit_batch_job.sh \
  --run-id <RUN_ID> \
  --job-queue <JOB_QUEUE> \
  --job-definition <JOB_DEFINITION> \
  --s3-bucket <S3_BUCKET> \
  --region ap-southeast-1
```

### In-container scoring command

```bash
python -m scripts.cloud.cloud_worker score \
  --bundle <BUNDLE_PATH> \
  --run-id <RUN_ID> \
  --output-dir /workspace/test_outputs/windows_eval
```

### Upload scored artifacts to S3

```bash
aws s3 cp /workspace/test_outputs/windows_eval/<RUN_ID>/ \
  s3://<S3_BUCKET>/eval/<RUN_ID>/ --recursive
```

## Risks and Controls

1. Dependency mismatch in container
- Control: build image once, run smoke test bundle before large runs.

2. API throttling for LLM/embeddings
- Control: batch-size caps, retry policy, timeout tuning.

3. Score drift vs Windows baseline
- Control: golden set parity check before cutover.

4. Artifact schema drift
- Control: versioned schema and validator step before publish.

## Deliverables Generated in This Session

- Spreadsheet migration plan:
`output/spreadsheet/aws_ragas_migration_plan.xlsx`
- This markdown runbook:
`Windowshandoff/AWS_RAGAS_EVAL_MIGRATION.md`
