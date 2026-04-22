# Cloud Worker Image

This image packages the cloud-side heavy tasks for the trading desk RAG:

- ingestion
- embedding
- RAGAS scoring
- hyperedge / relation extraction

The image is intentionally stateless. It reads inputs from mounted paths and
writes outputs back to mounted paths or object storage.

## Build

From repo root:

```bash
docker build -f docker/cloud/Dockerfile -t trading-desk-rag-cloud .
```

## Run examples

### Ingestion

```bash
docker run --rm \
  -e DEEPSEEK_API_KEY=... \
  -e DATABASE_URL=... \
  -v /path/to/source:/input \
  -v /path/to/out:/output \
  trading-desk-rag-cloud ingest \
  --source /input \
  --checkpoint-db /output/.pipeline_checkpoint.db \
  --no-graph
```

### Chunk + Embedding from S3 (AWS Batch-friendly)

`ingest-s3` downloads Markdown files from S3, runs streaming ingestion
(metadata -> chunking -> embedding -> store), and uploads ingestion artifacts
(`.pipeline_checkpoint.db`, `.pipeline_dead_letters.json`, summary JSON) back to S3.

```bash
python3 -m scripts.cloud.cloud_worker ingest-s3 \
  --s3-bucket rag-eval-624734879556-ap-southeast-1 \
  --input-prefix corpora/TRADING_DESK/markdown \
  --run-id 20260422_chunk_embed_01 \
  --market-context TRADING_DESK \
  --output-prefix ingestion/results/TRADING_DESK/20260422_chunk_embed_01 \
  --no-graph
```

### RAGAS scoring

```bash
docker run --rm \
  -e DEEPSEEK_API_KEY=... \
  -e ALIYUN_OSS_SYNC_ENABLED=1 \
  -e ALIYUN_OSS_UPLOAD_CMD_TEMPLATE='ossutil cp {path} oss://{bucket}/{key} -f' \
  -e ALIYUN_OSS_BUCKET=your-bucket \
  -v /path/to/bundles:/input \
  -v /path/to/out:/output \
  trading-desk-rag-cloud score \
  --bundle /input/windows_eval_bundle.json \
  --output-dir /output \
  --run-id 20260419_001 \
  --publish-to-oss
```

### RAGAS scoring from S3 bundle (AWS Batch)

`score-s3` downloads a bundle from S3, runs RAGAS scoring, and uploads all scoring artifacts
back to S3 under a market-isolated prefix.

```bash
python3 -m scripts.cloud.cloud_worker score-s3 \
  --s3-bucket rag-eval-624734879556-ap-southeast-1 \
  --bundle-key ragas/bundles/TRADING_DESK/trading_desk_ragas_20_bundle.json \
  --run-id 20260420_01_trading \
  --batch-size 5 \
  --market-context TRADING_DESK \
  --output-prefix ragas/results/TRADING_DESK/20260420_01_trading
```

### Hyperedge extraction to queue

```bash
docker run --rm \
  -e DEEPSEEK_API_KEY=... \
  -v /path/to/relation_inputs.jsonl:/input/relation_inputs.jsonl \
  -v /path/to/out:/output \
  trading-desk-rag-cloud extract-hyperedges \
  --input /input/relation_inputs.jsonl \
  --output /output/hyperedge_queue.jsonl \
  --run-id 20260419_001
```

## Local Neo4j write-back

The cloud container should not connect to your Mac-local Neo4j. Instead:

1. Cloud jobs write a queue file or JSONL artifact.
2. Sync that artifact to OSS.
3. On the Mac, run:

```bash
python3 scripts/graph_write_proxy.py --queue /path/to/hyperedge_queue.jsonl
```

The proxy writes the queue into the local Neo4j instance.
