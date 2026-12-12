# Graph Write Queue Interface

This document defines the queue contract between cloud workers and the local
Neo4j write proxy.

## File

- `graph_write_queue.jsonl`
- UTF-8 encoded JSON Lines
- one record per line

## Record Types

### 1) `graph_record`

Used for basic entity and relation upserts.

```json
{
  "record_type": "graph_record",
  "run_id": "20260419_120000",
  "source_file": "documents/研报/TMT 交易台260325/xxx.md",
  "entities": [
    {"name": "MU", "type": "Ticker"},
    {"name": "Morgan Stanley", "type": "AnalystFirm"}
  ],
  "relations": [
    {
      "source": "Morgan Stanley",
      "target": "MU",
      "type": "DOWNGRADED",
      "properties": {"observation_time": "2026-03-25"}
    }
  ],
  "metadata": {"doc_type": "trading_desk"}
}
```

### 2) `hyperedge_record`

Used for HyperEdge/Evidence writes.

```json
{
  "record_type": "hyperedge_record",
  "run_id": "20260419_120000",
  "source_file": "documents/研报/Flow Show/xxx.md",
  "hyperedge_facts": [
    {
      "uid": "MU_revenue_2026Q1",
      "eid": "MU",
      "slot": "Revenue",
      "period": "2026Q1",
      "confidence": 0.87,
      "evidence_text": "..."
    }
  ],
  "entities": [{"name": "MU", "type": "Ticker"}]
}
```

### 3) `op_record`

Used for explicit low-level graph operations.

```json
{
  "record_type": "op_record",
  "run_id": "20260419_120000",
  "operations": [
    {
      "op": "upsert_node",
      "label": "Ticker",
      "key_field": "name",
      "key": "MU",
      "properties": {"source": "trading_desk"}
    },
    {
      "op": "upsert_edge",
      "type": "DOWNGRADED",
      "from": {"label": "AnalystFirm", "key_field": "name", "key": "Morgan Stanley"},
      "to": {"label": "Ticker", "key_field": "name", "key": "MU"},
      "properties": {"observation_time": "2026-03-25"}
    }
  ]
}
```

## Local Apply Contract

Use:

```bash
python3 scripts/apply_graph_writes.py \
  --queue test_outputs/graph_queue/20260419_120000__graph_write_queue.jsonl \
  --neo4j-uri bolt://localhost:7687 \
  --neo4j-user neo4j \
  --neo4j-password "$NEO4J_PASSWORD" \
  --neo4j-database neo4j
```

Outputs:

- audit JSON: `test_outputs/graph_queue/apply_graph_writes_audit.json`
- deadletter JSONL: `test_outputs/graph_queue/apply_graph_writes_deadletter.jsonl`

## OSS Fetch Contract

Use:

```bash
python3 scripts/fetch_graph_write_queue_from_oss.py \
  --run-id 20260419_120000 \
  --artifact-kind graph_write_queue
```

Default local output path:

- `test_outputs/graph_queue/<run_id>__graph_write_queue.jsonl`

