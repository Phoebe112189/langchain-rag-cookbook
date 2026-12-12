import importlib.util
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "build_facts_v2_graph_queue.py"
spec = importlib.util.spec_from_file_location("build_facts_v2_graph_queue", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)
build_queue = module.build_queue


def _ops(record):
    return record["operations"]


def test_builds_fact_observation_queue_record():
    rows = [
        {
            "status": "ok",
            "doc_id": "doc1",
            "content_hash": "hash1",
            "title": "Report Title",
            "source_path_canonical": "documents/report.md",
            "primary_ticker": "ABC",
            "tickers": ["ABC", {"ticker": "XYZ"}],
            "facts_v2": [
                {
                    "fact_id": "fact_1",
                    "canonical_fact_type": "VALUATION_FACT",
                    "raw_type": "VALUATION_FACT",
                    "subject": "ABC",
                    "object": "pe",
                    "value": "12x",
                    "numeric_value": 12,
                    "unit": "x",
                    "period": "2026",
                    "confidence": {"final": 0.72},
                    "evidence_text": "ABC trades at 12x 2026 PE.",
                    "section_path": "Valuation",
                }
            ],
            "observations_v2": [
                {
                    "observation_id": "obs_1",
                    "candidate_type": "EVIDENCE_ONLY_FACT",
                    "reason": "weak_structure",
                    "subject_hint": "ABC",
                    "evidence_text": "Management commentary was cautious.",
                    "section_path": "Risks",
                }
            ],
        }
    ]

    records, summary = build_queue(rows, "run1")

    assert summary["records"] == 1
    assert summary["facts"] == 1
    assert summary["observations"] == 1
    assert summary["evidence_nodes"] == 2
    assert records[0]["record_type"] == "op_record"

    operations = _ops(records[0])
    labels = [op.get("label") for op in operations if op.get("op") == "upsert_node"]
    assert "Report" in labels
    assert "Fact" in labels
    assert "Observation" in labels
    assert "Evidence" in labels
    assert labels.count("Entity") == 2

    edge_types = [op.get("type") for op in operations if op.get("op") == "upsert_edge"]
    assert "HAS_FACT" in edge_types
    assert "HAS_OBSERVATION" in edge_types
    assert "HAS_EVIDENCE" in edge_types
    assert "PRIMARY_TICKER" in edge_types
    assert "MENTIONS_TICKER" in edge_types
    assert "ABOUT_ENTITY" in edge_types


def test_missing_fact_id_confidence_and_empty_evidence_fallbacks():
    rows = [
        {
            "status": "ok",
            "doc_id": "doc2",
            "title": "Fallback Title",
            "facts_v2": [
                {
                    "canonical_fact_type": "FORECAST_FACT",
                    "subject": "NOISE",
                    "object": "forecast",
                    "confidence": {"calibrated": "0.41"},
                    "section_path": "Forecast Section",
                }
            ],
            "observations_v2": [],
        }
    ]

    records, summary = build_queue(rows, "run2")

    assert summary["facts"] == 1
    assert summary["low_confidence_facts"] == 1
    operations = _ops(records[0])

    fact_nodes = [
        op for op in operations
        if op.get("op") == "upsert_node" and op.get("label") == "Fact"
    ]
    assert fact_nodes[0]["key"].startswith("run2:doc2:fact_")
    assert fact_nodes[0]["properties"]["confidence_final"] == 0.41

    evidence_nodes = [
        op for op in operations
        if op.get("op") == "upsert_node" and op.get("label") == "Evidence"
    ]
    assert evidence_nodes[0]["properties"]["evidence_text"] == "Forecast Section"


def test_subject_raw_does_not_create_entity_when_not_trusted_ticker():
    rows = [
        {
            "status": "ok",
            "doc_id": "doc3",
            "primary_ticker": "ABC",
            "facts_v2": [
                {
                    "fact_id": "fact_noise",
                    "canonical_fact_type": "VALUATION_FACT",
                    "subject": "MS",
                    "object": "valuation",
                    "evidence_text": "MS appears as a noisy extracted subject.",
                }
            ],
            "observations_v2": [],
        }
    ]

    records, _ = build_queue(rows, "run3")
    operations = _ops(records[0])

    entity_keys = [
        op["key"] for op in operations
        if op.get("op") == "upsert_node" and op.get("label") == "Entity"
    ]
    assert entity_keys == ["ABC"]
    edge_types = [op.get("type") for op in operations if op.get("op") == "upsert_edge"]
    assert "ABOUT_ENTITY" not in edge_types
