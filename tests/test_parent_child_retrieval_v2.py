"""
Tests for V2 Parent-Child Retrieval in HybridRetrieverV3.

Existing tests:
- test_parent_group_key_requires_doc_id_and_parent_hash
- test_chunk_type_parent_boost_prefers_parent_and_summary

New tests (Phase 3):
- test_parent_document_aggregation_with_mock_db
- test_legacy_v1_passthrough
- test_mixed_v1_v2_chunks
- test_db_failure_fallback
- test_max_parents_limit
"""
from unittest.mock import MagicMock, patch, PropertyMock
from typing import List, Tuple

from langchain_core.documents import Document

from rag.hybrid_retriever_v3 import HybridRetrieverV3


# ---------------------------------------------------------------------------
# Existing tests (unchanged)
# ---------------------------------------------------------------------------

def test_parent_group_key_requires_doc_id_and_parent_hash():
    doc_ok = Document(
        page_content="child content",
        metadata={"doc_id": "doc-1", "parent_content_hash": "abc123"},
    )
    doc_missing_doc_id = Document(
        page_content="x",
        metadata={"parent_content_hash": "abc123"},
    )
    doc_missing_parent_hash = Document(
        page_content="x",
        metadata={"doc_id": "doc-1"},
    )

    assert HybridRetrieverV3._parent_group_key(doc_ok) == ("doc-1", "abc123")
    assert HybridRetrieverV3._parent_group_key(doc_missing_doc_id) is None
    assert HybridRetrieverV3._parent_group_key(doc_missing_parent_hash) is None


def test_chunk_type_parent_boost_prefers_parent_and_summary():
    r = HybridRetrieverV3.__new__(HybridRetrieverV3)
    base = 1.0

    parent = Document(page_content="p", metadata={"chunk_type": "parent"})
    summary = Document(page_content="s", metadata={"chunk_type": "summary"})
    child = Document(page_content="c", metadata={"chunk_type": "child"})

    parent_score = r._apply_chunk_type_parent_boost(parent, base)
    summary_score = r._apply_chunk_type_parent_boost(summary, base)
    child_score = r._apply_chunk_type_parent_boost(child, base)

    assert parent_score > summary_score > child_score
    assert parent.metadata["chunk_type_factor"] == 1.08
    assert summary.metadata["chunk_type_factor"] == 1.04
    assert child.metadata["chunk_type_factor"] == 0.98


# ---------------------------------------------------------------------------
# Helper: create a bare HybridRetrieverV3 instance without __init__
# ---------------------------------------------------------------------------

def _make_bare_retriever(**overrides) -> HybridRetrieverV3:
    """Create a HybridRetrieverV3 instance bypassing __init__ for unit tests."""
    r = HybridRetrieverV3.__new__(HybridRetrieverV3)
    r.enable_parent_doc_retrieval = True
    r.db_engine = MagicMock()
    for k, v in overrides.items():
        setattr(r, k, v)
    return r


def _make_child_doc(doc_id: str, parent_hash: str, content: str, score: float = 0.8):
    """Helper to create a V2 child Document with appropriate metadata."""
    return (
        Document(
            page_content=content,
            metadata={
                "doc_id": doc_id,
                "parent_content_hash": parent_hash,
                "chunk_type": "child",
                "pipeline_version": "v2",
            },
        ),
        score,
    )


def _make_v1_doc(content: str, score: float = 0.7):
    """Helper to create a V1 legacy Document (no parent_content_hash)."""
    return (
        Document(
            page_content=content,
            metadata={"source": "legacy.md"},
        ),
        score,
    )


# ---------------------------------------------------------------------------
# New tests
# ---------------------------------------------------------------------------

def test_parent_document_aggregation_with_mock_db():
    """
    Given 2 child hits from the same parent, the method should:
    1. Query DB for parent chunk
    2. Query DB for summary chunk
    3. Return [parent, summary, child1, child2]
    """
    r = _make_bare_retriever()

    child1 = _make_child_doc("doc-1", "parenthash_A", "Revenue grew 10%", 0.9)
    child2 = _make_child_doc("doc-1", "parenthash_A", "EPS beat estimates", 0.85)

    # Mock DB responses
    mock_conn = MagicMock()
    mock_parent_result = MagicMock()
    mock_parent_result.__iter__ = MagicMock(return_value=iter([
        ("Full parent section about revenue and EPS", {"chunk_type": "parent", "content_hash": "parenthash_A", "doc_id": "doc-1"}),
    ]))
    mock_summary_result = MagicMock()
    mock_summary_result.__iter__ = MagicMock(return_value=iter([
        ("Revenue grew and EPS beat expectations", {"chunk_type": "summary", "parent_content_hash": "parenthash_A", "doc_id": "doc-1"}),
    ]))

    # First execute → parent query, second → summary query
    mock_conn.execute = MagicMock(side_effect=[mock_parent_result, mock_summary_result])
    r.db_engine.connect.return_value.__enter__ = MagicMock(return_value=mock_conn)
    r.db_engine.connect.return_value.__exit__ = MagicMock(return_value=False)

    result = r._parent_document_aggregation([child1, child2])

    assert len(result) == 4  # parent + summary + child1 + child2

    # Verify all expected roles are present
    roles = [doc.metadata.get("retrieval_role") for doc, _ in result]
    assert roles.count("parent") == 1
    assert roles.count("summary") == 1
    assert roles.count("child") == 2

    # Parent should be first (highest score = parent_score = 0.9)
    assert result[0][0].metadata.get("retrieval_role") == "parent"
    assert "Full parent section" in result[0][0].page_content

    # Results are sorted by score descending:
    # parent=0.9, child1=0.9, child2=0.85, summary=0.9*0.9=0.81
    scores = [s for _, s in result]
    assert scores == sorted(scores, reverse=True)


def test_legacy_v1_passthrough():
    """
    V1 documents (no parent_content_hash) should pass through unchanged
    with retrieval_role='legacy'.
    """
    r = _make_bare_retriever()

    v1_doc1 = _make_v1_doc("Some V1 content", 0.9)
    v1_doc2 = _make_v1_doc("Another V1 chunk", 0.7)

    result = r._parent_document_aggregation([v1_doc1, v1_doc2])

    # No parent groups → returns as-is (line 1244-1245 in source)
    assert len(result) == 2
    assert result[0][0].page_content == "Some V1 content"
    assert result[1][0].page_content == "Another V1 chunk"


def test_mixed_v1_v2_chunks():
    """
    Mix of V1 (no parent_content_hash) and V2 (with parent_content_hash).
    V2 should get parent aggregation; V1 should pass through with role='legacy'.
    """
    r = _make_bare_retriever()

    v2_child = _make_child_doc("doc-1", "phash_B", "V2 child about DRAM", 0.9)
    v1_legacy = _make_v1_doc("V1 legacy chunk about GDP", 0.85)

    # Mock DB: return parent but no summary
    mock_conn = MagicMock()
    mock_parent_result = MagicMock()
    mock_parent_result.__iter__ = MagicMock(return_value=iter([
        ("Full DRAM section", {"chunk_type": "parent", "content_hash": "phash_B", "doc_id": "doc-1"}),
    ]))
    mock_no_summary = MagicMock()
    mock_no_summary.__iter__ = MagicMock(return_value=iter([]))  # no summary

    mock_conn.execute = MagicMock(side_effect=[mock_parent_result, mock_no_summary])
    r.db_engine.connect.return_value.__enter__ = MagicMock(return_value=mock_conn)
    r.db_engine.connect.return_value.__exit__ = MagicMock(return_value=False)

    result = r._parent_document_aggregation([v2_child, v1_legacy])

    # Should have: parent + child + legacy = 3 docs
    assert len(result) == 3

    roles = [doc.metadata.get("retrieval_role") for doc, _ in result]
    assert "parent" in roles
    assert "child" in roles
    assert "legacy" in roles


def test_db_failure_fallback():
    """
    If DB query fails, _parent_document_aggregation should return
    original docs unchanged (fallback at line 1300-1302).
    """
    r = _make_bare_retriever()

    child = _make_child_doc("doc-1", "phash_C", "Some child content", 0.8)
    v1 = _make_v1_doc("Legacy content", 0.7)

    # Mock DB to raise an exception
    r.db_engine.connect.return_value.__enter__ = MagicMock(
        side_effect=Exception("DB connection failed")
    )

    original_input = [child, v1]
    result = r._parent_document_aggregation(original_input)

    # Should return original input unchanged
    assert len(result) == 2
    assert result[0][0].page_content == "Some child content"
    assert result[1][0].page_content == "Legacy content"


def test_max_parents_limit():
    """
    With 5 parent groups but max_parents=3, only top 3 should be expanded.
    """
    r = _make_bare_retriever()

    # Create 5 child docs from 5 different parents with decreasing scores
    children = []
    for i in range(5):
        children.append(
            _make_child_doc(f"doc-{i}", f"phash_{i}", f"Child from parent {i}", 0.9 - i * 0.1)
        )

    # Mock DB: for simplicity, return parent but no summary for each
    mock_conn = MagicMock()
    call_results = []
    for i in range(3):  # only top 3 parents will be queried
        parent_result = MagicMock()
        parent_result.__iter__ = MagicMock(return_value=iter([
            (f"Parent {i} full content", {"chunk_type": "parent", "content_hash": f"phash_{i}", "doc_id": f"doc-{i}"}),
        ]))
        no_summary = MagicMock()
        no_summary.__iter__ = MagicMock(return_value=iter([]))
        call_results.extend([parent_result, no_summary])

    mock_conn.execute = MagicMock(side_effect=call_results)
    r.db_engine.connect.return_value.__enter__ = MagicMock(return_value=mock_conn)
    r.db_engine.connect.return_value.__exit__ = MagicMock(return_value=False)

    result = r._parent_document_aggregation(children, max_parents=3)

    # Should have 3 parents + 3 children (from expanded groups) + 2 ungrouped children
    # Wait: all 5 are V2 children, so:
    # - top 3 parent groups: each gets parent + child = 6 docs
    # - remaining 2 children: they are in parent_groups but NOT in top_parents,
    #   so they are NOT included in aggregated list (only top_parents are expanded)
    #   But ungrouped only contains docs without parent_content_hash.
    #   So the 2 remaining children are lost. Let's verify the actual behavior:
    # Actually, looking at the source code (L1234-1310):
    # - All V2 children go into parent_groups
    # - Only top max_parents groups are fetched from DB
    # - Only those groups' children are added to aggregated
    # - ungrouped only has V1 docs
    # So result = 3 parent + 3 child (from top 3) = 6

    parent_count = sum(1 for doc, _ in result if doc.metadata.get("retrieval_role") == "parent")
    child_count = sum(1 for doc, _ in result if doc.metadata.get("retrieval_role") == "child")

    assert parent_count == 3, f"Expected 3 parents, got {parent_count}"
    assert child_count == 3, f"Expected 3 children (from top 3 groups), got {child_count}"
    assert len(result) == 6  # 3 parents + 3 children, no summaries
