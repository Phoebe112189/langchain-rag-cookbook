# Quant Agent Bootstrap (Phase-1)

This bootstrap adds an independent structured store for quant-agent inputs, while keeping `financial-kb` focused on graph/summary text usage.

## What Was Added

- `config/ifind_registry_v1.json`
  - Phase-1 dataset registry.
  - Keeps `industry L1/L4`.
  - Excludes `FDA`, `industry L2/L3`.
- `config/finviz_visual_profiles_v1.json`
  - Fixed 5-chart visual matrix.
  - Unified market-cap floor: `2B`.
- `rag/quant_data_adapter.py`
  - Stable adapter with migration contract.
  - Independent sqlite-backed schema for structured facts + visual overlays.
- `rag/quant_signal_engine.py`
  - Fusion rule: structured primary, visual overlay secondary.
  - `2B-5B` overlays are breadth-only by default.
- `scripts/init_quant_structured_store.py`
  - Initializes schema.
- `scripts/ingest_ifind_raw_snapshots.py`
  - Ingests enabled iFind xlsx files into raw snapshot table.
- `scripts/build_quant_standard_tables.py`
  - Builds phase-1 standard fact tables + factor tables.
- `scripts/register_visual_overlay_snapshot.py`
  - Registers one visual profile observation for a screenshot bundle.
- `scripts/ingest_finviz_visual_bundle.py`
  - Validates required 5-profile matrix and ingests a complete bundle.
- `scripts/auto_ingest_latest_finviz_bundle.py`
  - Fully automated: picks latest trading-day folder under Finviz root,
    auto-generates `image_map.json`, and ingests as complete bundle.
  - Matching priority: `filename regex only`.
- `rag/quant_agent_assistant.py`
  - Independent LangGraph assistant entrypoint (`quant_agent_assistant`).

## Quick Start

1. Initialize independent store:

```bash
python3 scripts/init_quant_structured_store.py
```

2. Ingest iFind raw snapshots:

```bash
python3 scripts/ingest_ifind_raw_snapshots.py --source-dir "/Users/phoebewong/Downloads/ifind数据" --truncate
```

3. Build standard fact/factor tables:

```bash
python3 scripts/build_quant_standard_tables.py --truncate-targets
```

4. Ingest one complete visual bundle:

```bash
python3 scripts/ingest_finviz_visual_bundle.py \
  --bundle-id "finviz_2026-03-22T09:15:00-0500" \
  --captured-at "2026-03-22T09:15:00-05:00" \
  --image-map-json /absolute/path/to/image_map.json \
  --signals-manifest-json /absolute/path/to/signals_manifest.json
```

4b. Fully automated mode (recommended):

```bash
python3 scripts/auto_ingest_latest_finviz_bundle.py \
  --root-dir "/Users/phoebewong/Downloads/finviz截图"
```

This command writes only `image_map.json` in the same trading-day folder.

`image_map.json` shape:

```json
{
  "ndx_last_change_cap2b": "/abs/ndx_last_change.png",
  "spx_last_change_cap2b": "/abs/spx_last_change.png",
  "ndx_change_from_open_cap2b": "/abs/ndx_change_open.png",
  "spx_change_from_open_cap2b": "/abs/spx_change_open.png",
  "spx_volume_usd_cap2b": "/abs/spx_volume_usd.png"
}
```

5. Optional: register a single profile manually:

```bash
python3 scripts/register_visual_overlay_snapshot.py \
  --bundle-id "finviz_2026-03-22T09:15:00-0500" \
  --profile-id "spx_volume_usd_cap2b" \
  --captured-at "2026-03-22T09:15:00-05:00" \
  --image-path "/absolute/path/to/screenshot.png" \
  --parse-status parsed
```

6. Launch visual review UI (Streamlit + DeepSeek):

```bash
streamlit run app_quant_review.py
```

The page is image-date driven:
- choose trading folder under `/Users/phoebewong/Downloads/finviz截图`
- render 5 charts via `image_map.json` (auto-generate by regex if missing)
- load same-date structured factors from quant sqlite
- generate replay analysis with DeepSeek button

## Notes

- This is intentionally additive and does not change `agentic_rag_us_stock`.
- Adapter migration is isolated behind `MigrationContract` in `rag/quant_data_adapter.py`.
- Visual overlays are not allowed to replace structured conclusions in phase-1.
