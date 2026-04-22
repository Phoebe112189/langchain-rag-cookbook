#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  ./submit_ragas_score_job.sh --run-id <RUN_ID> --bundle-key <S3_KEY> [options]

Required:
  --run-id <RUN_ID>            Example: 20260420_td_01
  --bundle-key <S3_KEY>        Example: ragas/bundles/TRADING_DESK/trading_desk_ragas_20_bundle.json

Optional:
  --market <MARKET>            trading|a|us (default: trading)
  --job-name-prefix <PREFIX>   Default: ragas-score
  --job-queue <QUEUE>          Default from AWS_BATCH_JOB_QUEUE
  --job-definition <DEF>       Explicit override
  --region <REGION>            Default from AWS_REGION or ap-southeast-1
  --s3-bucket <BUCKET>         Default from S3_BUCKET
  --batch-size <N>             Default: 5
  --dry-run                    Print payload only
  -h, --help                   Show help

Environment fallbacks:
  AWS_BATCH_JOB_QUEUE
  AWS_BATCH_JOB_DEFINITION
  AWS_BATCH_JOB_DEFINITION_US
  S3_BUCKET
USAGE
}

RUN_ID=""
BUNDLE_KEY=""
MARKET="trading"
JOB_NAME_PREFIX="ragas-score"
JOB_QUEUE="${AWS_BATCH_JOB_QUEUE:-}"
JOB_DEFINITION="${AWS_BATCH_JOB_DEFINITION:-evaluation-batch-jobdefs-batch-jobdef-trading}"
JOB_DEFINITION_US="${AWS_BATCH_JOB_DEFINITION_US:-evaluation-batch-jobdefs-batch-jobdef-us}"
JOB_DEFINITION_EXPLICIT="false"
REGION="${AWS_REGION:-ap-southeast-1}"
S3_BUCKET="${S3_BUCKET:-}"
BATCH_SIZE="5"
DRY_RUN="false"
MARKET_CONTEXT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --run-id) RUN_ID="${2:-}"; shift 2 ;;
    --bundle-key) BUNDLE_KEY="${2:-}"; shift 2 ;;
    --market) MARKET="${2:-}"; shift 2 ;;
    --job-name-prefix) JOB_NAME_PREFIX="${2:-}"; shift 2 ;;
    --job-queue) JOB_QUEUE="${2:-}"; shift 2 ;;
    --job-definition) JOB_DEFINITION="${2:-}"; JOB_DEFINITION_EXPLICIT="true"; shift 2 ;;
    --region) REGION="${2:-}"; shift 2 ;;
    --s3-bucket) S3_BUCKET="${2:-}"; shift 2 ;;
    --batch-size) BATCH_SIZE="${2:-}"; shift 2 ;;
    --dry-run) DRY_RUN="true"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown argument: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ -z "$RUN_ID" ]]; then
  echo "--run-id is required" >&2
  exit 1
fi
if [[ -z "$BUNDLE_KEY" ]]; then
  echo "--bundle-key is required" >&2
  exit 1
fi
if [[ -z "$JOB_QUEUE" ]]; then
  echo "Missing job queue. Set --job-queue or AWS_BATCH_JOB_QUEUE" >&2
  exit 1
fi
if [[ -z "$S3_BUCKET" ]]; then
  echo "Missing S3 bucket. Set --s3-bucket or S3_BUCKET" >&2
  exit 1
fi

MARKET_NORMALIZED="$(printf '%s' "$MARKET" | tr '[:upper:]' '[:lower:]')"
case "$MARKET_NORMALIZED" in
  us|us_stocks|us-stock|usstock)
    MARKET_CONTEXT="US_STOCKS"
    if [[ "$JOB_DEFINITION_EXPLICIT" != "true" ]]; then
      JOB_DEFINITION="$JOB_DEFINITION_US"
    fi
    ;;
  a|a_stock|a-stock|ashare|a_share|cn|china)
    MARKET_CONTEXT="A_STOCKS"
    ;;
  trading|trading_desk|td)
    MARKET_CONTEXT="TRADING_DESK"
    ;;
  *)
    echo "Unsupported --market value: $MARKET" >&2
    exit 1
    ;;
esac

JOB_NAME="${JOB_NAME_PREFIX}-${RUN_ID}"
OUTPUT_PREFIX="ragas/results/${MARKET_CONTEXT}/${RUN_ID}"

CONTAINER_OVERRIDES_JSON=$(cat <<JSON
{
  "command": [
    "score-s3",
    "--s3-bucket",
    "${S3_BUCKET}",
    "--bundle-key",
    "${BUNDLE_KEY}",
    "--run-id",
    "${RUN_ID}",
    "--batch-size",
    "${BATCH_SIZE}",
    "--market-context",
    "${MARKET_CONTEXT}",
    "--output-prefix",
    "${OUTPUT_PREFIX}"
  ],
  "environment": [
    {"name": "S3_BUCKET", "value": "${S3_BUCKET}"},
    {"name": "RUN_ID", "value": "${RUN_ID}"},
    {"name": "MARKET_CONTEXT", "value": "${MARKET_CONTEXT}"},
    {"name": "WINDOWS_EVAL_EMBED_PROVIDER", "value": "nvidia"}
  ]
}
JSON
)

echo "Submitting RAGAS score job"
echo "  job-name:       ${JOB_NAME}"
echo "  job-queue:      ${JOB_QUEUE}"
echo "  job-definition: ${JOB_DEFINITION}"
echo "  market-context: ${MARKET_CONTEXT}"
echo "  region:         ${REGION}"
echo "  s3-bucket:      ${S3_BUCKET}"
echo "  bundle-key:     ${BUNDLE_KEY}"
echo "  output-prefix:  ${OUTPUT_PREFIX}"

if [[ "$DRY_RUN" == "true" ]]; then
  echo "[DRY RUN] container-overrides payload:"
  echo "$CONTAINER_OVERRIDES_JSON"
  exit 0
fi

aws batch submit-job \
  --region "$REGION" \
  --job-name "$JOB_NAME" \
  --job-queue "$JOB_QUEUE" \
  --job-definition "$JOB_DEFINITION" \
  --container-overrides "$CONTAINER_OVERRIDES_JSON"
