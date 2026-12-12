# v3 Runbook

## 1) Smoke extraction (fixed set)
```bash
python3 skills/report-metadata-agent/scripts/extract_report_metadata.py \
  --from-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --output output/factv3_smoke.json \
  --run-id factv3_smoke_YYYYMMDD \
  --force \
  --max-facts-per-doc 16 \
  --llm-sample-size 2 \
  --llm-metadata-sample-size 1 \
  --llm-max-facts-per-doc 3 \
  --rule-layer-json skills/report-metadata-agent/output/rule_layer_fixed.json
```

## 2) v3 scoring
```bash
python3 skills/report-metadata-agent/scripts/evaluate_v3.py \
  --input-json output/factv3_smoke.json \
  --output-json output/factv3_smoke_eval.json \
  --output-md output/factv3_smoke_eval.md
```

## 3) 40-doc batch (fixed 20 + random 20)
```bash
python3 skills/report-metadata-agent/scripts/extract_report_metadata.py \
  --from-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --random-root documents/研报 \
  --random-count 20 \
  --seed 42 \
  --output output/factv3_batch40.json \
  --run-id factv3_batch40_YYYYMMDD \
  --force \
  --max-facts-per-doc 20 \
  --llm-sample-size 8 \
  --llm-metadata-sample-size 8 \
  --llm-max-facts-per-doc 3 \
  --rule-layer-json skills/report-metadata-agent/output/rule_layer_full.json
```

## Key fields to inspect
- `fact_stats.sentinel_block_count`
- `fact_stats.sentinel_warn_count`
- `fact_stats.avg_fact_confidence`
- `observations_v2`
- `facts_v2[].industry_context`
- `facts_v2[].graph_context`
