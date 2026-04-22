from langchain_core.documents import Document

from rag.graph_feature_injector import GraphFeatureInjector


def test_extract_eids_from_mixed_metadata_formats():
    injector = GraphFeatureInjector.__new__(GraphFeatureInjector)
    doc = Document(
        page_content="x",
        metadata={
            "graph_eid": "E1",
            "entity_eids": '["E2","E3"]',
            "entities": [{"eid": "E4"}, {"entity_id": "E5"}],
            "top_entities": ["E6", "E7"],
        },
    )
    eids = injector._extract_eids(doc)
    assert {"E1", "E2", "E3", "E4", "E5", "E6", "E7"}.issubset(eids)


def test_apply_to_documents_records_boost_metadata():
    injector = GraphFeatureInjector.__new__(GraphFeatureInjector)
    injector.alpha = 0.15
    injector._cache = {"E1": object()}
    injector._cache_time = 0
    injector.get_boost = lambda eid: 0.5 if eid == "E1" else 0.1  # type: ignore[assignment]

    doc = Document(page_content="x", metadata={"graph_eid": "E1"})
    out = injector.apply_to_documents([(doc, 1.0)])
    boosted_doc, boosted_score = out[0]

    assert boosted_score > 1.0
    assert boosted_doc.metadata["graph_boost"] == 0.5
    assert boosted_doc.metadata["graph_boost_eid_count"] >= 1
