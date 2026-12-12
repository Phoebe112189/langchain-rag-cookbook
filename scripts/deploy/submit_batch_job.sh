#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  ./submit_batch_job.sh --run-id <RUN_ID> [options]

Required:
  --run-id <RUN_ID>              Example: 20260419_120000

Optional:
  --job-name-prefix <PREFIX>     Default: rag-eval
  --job-queue <JOB_QUEUE>        Default from AWS_BATCH_JOB_QUEUE
  --job-definition <JOB_DEF>     Explicit override (highest priority)
  --market <MARKET>              Default: trading (trading|a|us)
  --input <PATH>                 Input JSON/JSONL path inside container
  --output <PATH>                Output JSONL path inside container
  --region <AWS_REGION>          Default from AWS_REGION or ap-southeast-1
  --s3-bucket <S3_BUCKET>        Default from S3_BUCKET env
  --dry-run                      Print command and payload only
  -h, --help                     Show help

Environment fallbacks:
  AWS_BATCH_JOB_QUEUE
  AWS_BATCH_JOB_DEFINITION
  AWS_BATCH_JOB_DEFINITION_US
  GRAPH_QUEUE_INPUT
  GRAPH_QUEUE_OUTPUT
  AWS_REGION
  S3_BUCKET
USAGE
}

RUN_ID=""
JOB_NAME_PREFIX="rag-eval"
JOB_QUEUE="${AWS_BATCH_JOB_QUEUE:-}"
JOB_DEFINITION="${AWS_BATCH_JOB_DEFINITION:-}"
JOB_DEFINITION_US="${AWS_BATCH_JOB_DEFINITION_US:-BatchJobDefinitionUS}"
MARKET="trading"
MARKET_CONTEXT=""
JOB_DEFINITION_EXPLICIT="false"
INPUT_PATH="${GRAPH_QUEUE_INPUT:-}"
OUTPUT_PATH="${GRAPH_QUEUE_OUTPUT:-}"
REGION="${AWS_REGION:-ap-southeast-1}"
S3_BUCKET="${S3_BUCKET:-}"
DRY_RUN="false"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --run-id)
      RUN_ID="${2:-}"
      shift 2
      ;;
    --job-name-prefix)
      JOB_NAME_PREFIX="${2:-}"
      shift 2
      ;;
    --job-queue)
      JOB_QUEUE="${2:-}"
      shift 2
      ;;
    --job-definition)
      JOB_DEFINITION="${2:-}"
      JOB_DEFINITION_EXPLICIT="true"
      shift 2
      ;;
    --market)
      MARKET="${2:-}"
      shift 2
      ;;
    --input)
      INPUT_PATH="${2:-}"
      shift 2
      ;;
    --output)
      OUTPUT_PATH="${2:-}"
      shift 2
      ;;
    --region)
      REGION="${2:-}"
      shift 2
      ;;
    --s3-bucket)
      S3_BUCKET="${2:-}"
      shift 2
      ;;
    --dry-run)
      DRY_RUN="true"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [[ -z "$RUN_ID" ]]; then
  echo "--run-id is required" >&2
  usage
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
if [[ -z "$INPUT_PATH" ]]; then
  echo "Missing input path. Set --input or GRAPH_QUEUE_INPUT" >&2
  exit 1
fi
if [[ -z "$OUTPUT_PATH" ]]; then
  echo "Missing output path. Set --output or GRAPH_QUEUE_OUTPUT" >&2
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
    if [[ "$JOB_DEFINITION_EXPLICIT" != "true" && -z "$JOB_DEFINITION" ]]; then
      JOB_DEFINITION="BatchJobDefinition"
    fi
    ;;
  trading|trading_desk|td)
    MARKET_CONTEXT="TRADING_DESK"
    if [[ "$JOB_DEFINITION_EXPLICIT" != "true" && -z "$JOB_DEFINITION" ]]; then
      JOB_DEFINITION="BatchJobDefinition"
    fi
    ;;
  *)
    echo "Unsupported --market value: $MARKET" >&2
    echo "Supported values: trading, a, us" >&2
    exit 1
    ;;
esac

if [[ -z "$JOB_DEFINITION" ]]; then
  echo "Missing job definition. Set --job-definition or AWS_BATCH_JOB_DEFINITION" >&2
  exit 1
fi

JOB_NAME="${JOB_NAME_PREFIX}-${RUN_ID}"

# Docker image ENTRYPOINT already runs:
# python3 -m scripts.cloud.cloud_worker
# so command override must provide only subcommand args.
CONTAINER_OVERRIDES_JSON=$(cat <<JSON
{
  "command": [
    "normalize-graph-queue",
    "--input",
    "${INPUT_PATH}",
    "--output",
    "${OUTPUT_PATH}",
    "--run-id",
    "${RUN_ID}",
    "--publish-to-s3",
    "--market-context",
    "${MARKET_CONTEXT}"
  ],
  "environment": [
    {"name": "S3_BUCKET", "value": "${S3_BUCKET}"},
    {"name": "RUN_ID", "value": "${RUN_ID}"},
    {"name": "MARKET_CONTEXT", "value": "${MARKET_CONTEXT}"}
  ]
}
JSON
)

echo "Submitting AWS Batch job"
echo "  job-name:       ${JOB_NAME}"
echo "  job-queue:      ${JOB_QUEUE}"
echo "  job-definition: ${JOB_DEFINITION}"
echo "  market:         ${MARKET_NORMALIZED}"
echo "  market-context: ${MARKET_CONTEXT}"
echo "  region:         ${REGION}"
echo "  s3-bucket:      ${S3_BUCKET}"
echo "  input:          ${INPUT_PATH}"
echo "  output:         ${OUTPUT_PATH}"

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
