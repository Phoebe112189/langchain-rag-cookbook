from langchain_core.documents import Document

from rag.hybrid_retriever_v3 import HybridRetrieverV3


def test_build_sql_metadata_clause_contains_expected_predicates():
    r = HybridRetrieverV3.__new__(HybridRetrieverV3)
    clause, params = r._build_sql_metadata_clause(
        {
            "doc_id": "d1",
            "source": "s1",
            "chunk_type": "parent",
            "knowledge_depth": "DYNAMIC",
            "parent_doc_id": "pd1",
            "min_update_time": 100,
            "max_update_time": 200,
        }
    )
    assert "cmetadata->>'doc_id' = :f_doc_id" in clause
    assert "cmetadata->>'source' = :f_source" in clause
    assert "cmetadata->>'chunk_type' = :f_chunk_type" in clause
    assert "cmetadata->>'knowledge_depth' = :f_knowledge_depth" in clause
    assert "cmetadata->>'parent_doc_id' = :f_parent_doc_id" in clause
    assert "update_time" in clause
    assert params["f_doc_id"] == "d1"
    assert params["f_min_update_time"] == 100
    assert params["f_max_update_time"] == 200


def test_doc_passes_metadata_filters_with_update_time_range():
    doc = Document(
        page_content="x",
        metadata={
            "doc_id": "d1",
            "source": "s1",
            "chunk_type": "child",
            "knowledge_depth": "DYNAMIC",
            "parent_doc_id": "pd1",
            "update_time": 150,
        },
    )

    ok = HybridRetrieverV3._doc_passes_metadata_filters(
        doc,
        {
            "doc_id": "d1",
            "source": "s1",
            "chunk_type": "child",
            "knowledge_depth": "DYNAMIC",
            "parent_doc_id": "pd1",
            "min_update_time": 100,
            "max_update_time": 200,
        },
    )
    assert ok is True

    bad = HybridRetrieverV3._doc_passes_metadata_filters(
        doc, {"source": "other"}
    )
    assert bad is False
