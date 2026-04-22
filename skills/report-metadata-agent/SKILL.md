---
name: report-metadata-agent
description: Extract metadata from MinerU-converted research report folders and evaluate extraction quality on fixed/random cohorts. Use when working with report folders that contain Markdown plus layout/content/model JSON files and you need structured metadata (title, publish time, observation_time, tickers, doc_type, knowledge_depth, quality flags) and measurable QA outputs.
---

# Report Metadata Agent

## Workflow
1. Build or confirm a folder list.
2. Run metadata extraction.
3. Run cohort evaluation (fixed + random).
4. Read markdown report and inspect low-score files first.

## Inputs
- Report folder root containing many subfolders, each with:
  - `*.md`
  - `*+内容列表.json`
  - `*+布局.json`
  - `*_model.json`
- `config/master_entities.json` for ticker alias matching.
- Fixed cohort path list file (default: `references/fixed_testset_paths.txt`).

## Commands
Run extraction for explicit folders:

```bash
python3 skills/report-metadata-agent/scripts/extract_report_metadata.py \
  --from-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --output skills/report-metadata-agent/output/fixed_extract.json \
  --processed-root documents/processed_metadata
```

Run extraction for random folders:

```bash
python3 skills/report-metadata-agent/scripts/extract_report_metadata.py \
  --random-root documents/研报 \
  --random-count 5 \
  --seed 42 \
  --output skills/report-metadata-agent/output/random_extract.json \
  --processed-root documents/processed_metadata
```

Run full evaluation:

```bash
python3 skills/report-metadata-agent/scripts/evaluate_report_metadata_agent.py \
  --root documents/研报 \
  --fixed-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --random-count 5 \
  --seed 42 \
  --output-json skills/report-metadata-agent/output/eval_report.json \
  --output-md skills/report-metadata-agent/output/eval_report.md
```

Run rule-layer extraction (basic fields + candidate relations):

```bash
python3 skills/report-metadata-agent/scripts/extract_rule_layer_candidates.py \
  --from-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --output skills/report-metadata-agent/output/rule_layer_fixed.json \
  --processed-root documents/processed_metadata
```

```bash
python3 skills/report-metadata-agent/scripts/extract_rule_layer_candidates.py \
  --random-root documents/研报 \
  --random-count 5 \
  --seed 20260215 \
  --output skills/report-metadata-agent/output/rule_layer_random.json \
  --processed-root documents/processed_metadata
```

Force re-extraction (ignore ingestion state cache):

```bash
python3 skills/report-metadata-agent/scripts/extract_report_metadata.py \
  --from-file skills/report-metadata-agent/references/fixed_testset_paths.txt \
  --output skills/report-metadata-agent/output/fixed_extract.json \
  --processed-root documents/processed_metadata \
  --force
```

Evaluate a rule-layer output file:

```bash
python3 skills/report-metadata-agent/scripts/evaluate_rule_layer_candidates.py \
  --input skills/report-metadata-agent/output/rule_layer_fixed.json \
  --output-json skills/report-metadata-agent/output/rule_layer_fixed_eval.json \
  --output-md skills/report-metadata-agent/output/rule_layer_fixed_eval.md
```

## Output Contract
The extractor returns per-folder JSON objects with:
- Document identity: `doc_id`, `source_folder`, `source_files`
- Core metadata: `title`, `subtitle`, `publish_datetime`, `observation_time`
- Retrieval-relevant metadata: `doc_type`, `knowledge_depth`, `tickers`, `causal_signals`
- Structural checks: `page_count_layout`, `page_count_header`, `page_count_consistent`
- Quality fields: `quality_flags`, `quality_score`
- Fact/observation location fields (for chunking/retrieval V2):
  - `facts_v2[*].section_path`, `facts_v2[*].section_heading`, `facts_v2[*].section_level`
  - `observations_v2[*].section_path`, `observations_v2[*].section_heading`, `observations_v2[*].section_level`
  - `fact_stats.fact_section_path_coverage`, `fact_stats.observation_section_path_coverage`, `fact_stats.section_index_count`
- Rule-layer candidates: `rule_layer.candidates` with fields:
  - `source_eid_candidate`
  - `target_eid_candidate`
  - `relation_type_candidate`
  - `mapped_enum_type`
  - `evidence`
  - `confidence_rule`
  - `pattern_id`
- Schema guardrail summary: `rule_layer.schema_guardrails.validation_stats`
  - `raw_candidate_count`
  - `accepted_candidate_count`
  - `rejected_candidate_count`
  - `reject_reasons`
- Sharded truth artifacts:
  - `documents/processed_metadata/shards/<folder_slug>/metadata.json`
  - `documents/processed_metadata/shards/<folder_slug>/rule_candidates.json`
- Latest serving views:
  - `documents/processed_metadata/metadata_latest.json`
  - `documents/processed_metadata/rule_candidates_latest.json`
- Incremental/audit artifacts:
  - `documents/processed_metadata/ingestion_state.json`
  - `documents/processed_metadata/manifests/run_<timestamp>_metadata.json`
  - `documents/processed_metadata/manifests/run_<timestamp>_rule_candidates.json`
  - `documents/processed_metadata/snapshots/<timestamp>_metadata.json`
  - `documents/processed_metadata/snapshots/<timestamp>_rule_candidates.json`

The evaluator returns:
- Cohort summary metrics:
  - `required_completeness`
  - `date_parse_rate`
  - `page_consistency_rate`
  - `ticker_coverage_rate`
  - `avg_quality_score`
- Per-document detail rows in markdown and JSON.

## Triage Rules
- Prioritize files with `quality_score < 80`.
- Prioritize files with flags:
  - `missing_observation_time`
  - `missing_tickers`
  - `page_count_mismatch`
- If `date_parse_rate < 0.9`, expand date pattern coverage before running large batches.

## Validation Snippets
Quickly check `section_path` coverage on an extraction output:

```bash
python3 - <<'PY'
import json
from pathlib import Path
p = Path("skills/report-metadata-agent/output/fixed_extract.json")
rows = json.loads(p.read_text(encoding="utf-8"))
facts = [f for r in rows for f in (r.get("facts_v2") or []) if isinstance(f, dict)]
obs = [o for r in rows for o in (r.get("observations_v2") or []) if isinstance(o, dict)]
fc = sum(1 for f in facts if str(f.get("section_path") or "").strip())
oc = sum(1 for o in obs if str(o.get("section_path") or "").strip())
print({"facts_total": len(facts), "facts_with_section_path": fc, "obs_total": len(obs), "obs_with_section_path": oc})
PY
```

## Resources
- `scripts/extract_report_metadata.py`: extraction logic.
- `scripts/evaluate_report_metadata_agent.py`: evaluation logic and reports.
- `references/fixed_testset_paths.txt`: reproducible fixed cohort.
