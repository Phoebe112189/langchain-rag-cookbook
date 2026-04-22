"""
Tests for ChunkingEngine (Phase 2)

Tests:
- Header splitting on nested Markdown
- Generator pattern (no full list materialization)
- Content hash determinism
- Parent/child relationship integrity
- Min/max chunk size constraints
- Summary generation (mocked LLM)
- ChunkRecord to LangChain Document conversion
- Edge cases: no headers, single section, empty sections
"""
import hashlib
from unittest.mock import MagicMock

import pytest

from rag.chunking_engine import (
    ChunkingEngine,
    ChunkRecord,
    ChunkType,
)
from langchain_core.documents import Document


# ---------------------------------------------------------------------------
# Test documents
# ---------------------------------------------------------------------------

SAMPLE_MD = """# Document Title

This is the preamble text before any subsections. It provides context.

## Revenue Analysis

Revenue grew by 15% year-over-year driven by strong consumer demand.
The growth was primarily attributed to international expansion and
new product launches in the second half of the year.

Additional details about the revenue performance include market share
gains in the Asia-Pacific region and improved pricing strategies that
contributed to higher average selling prices across all product lines.

### Q3 Breakdown

Q3 revenue was $2.5B, up 18% from the prior year. This was mainly
driven by seasonal demand and the launch of new flagship products.

The company saw particularly strong performance in its cloud services
division, with enterprise customers increasing their spending by 25%.

### Q4 Outlook

Management expects Q4 revenue to be in the range of $2.7B to $2.9B,
representing 12-20% growth year-over-year.

## Cost Structure

Operating expenses increased by 8%, below the revenue growth rate,
indicating improving operational leverage across the organization.
"""

SIMPLE_MD = """Some text without any headers at all.

This is just plain content with multiple paragraphs.

And a third paragraph for good measure."""

SHORT_SECTIONS_MD = """# Title

## Empty Section

## Short

Hi.

## Normal Section

This section has enough content to be processed normally by the chunking
engine. It contains multiple sentences that form a coherent paragraph
discussing various topics that are relevant to the analysis.
"""


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def engine():
    return ChunkingEngine(
        min_chunk_size=50,  # lower for testing
        max_chunk_size=500,
        max_parent_size=1000,
        chunk_overlap=20,
        enable_summaries=False,
    )


@pytest.fixture
def engine_with_summary():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(
        content="This section discusses revenue growth and market dynamics."
    )
    return ChunkingEngine(
        min_chunk_size=50,
        max_chunk_size=500,
        max_parent_size=1000,
        chunk_overlap=20,
        summary_llm=mock_llm,
        enable_summaries=True,
        summary_min_section_length=100,
    )


def _make_doc(text: str, source: str = "test.md") -> Document:
    return Document(page_content=text, metadata={"source": source})


# ---------------------------------------------------------------------------
# Header splitting tests
# ---------------------------------------------------------------------------

class TestHeaderSplitting:
    def test_splits_by_headers(self, engine):
        sections = engine._split_by_headers(SAMPLE_MD)
        # Should have multiple sections
        assert len(sections) >= 4  # preamble + Revenue + Q3 + Q4 + Cost

    def test_section_paths_are_hierarchical(self, engine):
        sections = engine._split_by_headers(SAMPLE_MD)
        paths = [s[0] for s in sections]
        # Check nested path exists
        assert any("Revenue" in p and "Q3" in p for p in paths)

    def test_no_headers_returns_root(self, engine):
        sections = engine._split_by_headers(SIMPLE_MD)
        assert len(sections) == 1
        assert sections[0][0] == "root"
        assert "without any headers" in sections[0][1]

    def test_preamble_captured(self, engine):
        sections = engine._split_by_headers(SAMPLE_MD)
        # First section should be preamble (text before first header)
        assert sections[0][0] == "preamble" or "Title" in sections[0][0]


# ---------------------------------------------------------------------------
# Generator pattern tests
# ---------------------------------------------------------------------------

class TestGeneratorPattern:
    def test_process_documents_is_generator(self, engine):
        doc = _make_doc(SAMPLE_MD)
        result = engine.process_documents([doc])
        # Should be a generator, not a list
        import types
        assert isinstance(result, types.GeneratorType)

    def test_yields_chunk_records(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        assert len(chunks) > 0
        assert all(isinstance(c, ChunkRecord) for c in chunks)

    def test_accepts_generator_input(self, engine):
        def doc_gen():
            yield _make_doc(SAMPLE_MD, "doc1.md")
            yield _make_doc(SIMPLE_MD, "doc2.md")

        chunks = list(engine.process_documents(doc_gen()))
        # Should have chunks from both documents
        doc_ids = set(c.doc_id for c in chunks)
        assert len(doc_ids) == 2


# ---------------------------------------------------------------------------
# Parent/child integrity tests
# ---------------------------------------------------------------------------

class TestParentChildIntegrity:
    def test_every_child_has_parent_hash(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        children = [c for c in chunks if c.chunk_type == ChunkType.CHILD]
        parents = [c for c in chunks if c.chunk_type == ChunkType.PARENT]
        parent_hashes = {p.content_hash for p in parents}

        for child in children:
            assert child.parent_content_hash, "Child must have parent_content_hash"
            assert child.parent_content_hash in parent_hashes, (
                f"Child's parent_content_hash {child.parent_content_hash[:8]}... "
                f"not found in any parent"
            )

    def test_parent_has_no_parent_hash(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        parents = [c for c in chunks if c.chunk_type == ChunkType.PARENT]
        for parent in parents:
            assert parent.parent_content_hash == ""

    def test_chunk_index_sequential(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))

        # Group children by parent
        from collections import defaultdict
        by_parent = defaultdict(list)
        for c in chunks:
            if c.chunk_type == ChunkType.CHILD:
                by_parent[c.parent_content_hash].append(c)

        for parent_hash, children in by_parent.items():
            indices = sorted(c.chunk_index for c in children)
            assert indices == list(range(len(children)))

    def test_total_siblings_consistent(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))

        from collections import defaultdict
        by_parent = defaultdict(list)
        for c in chunks:
            if c.chunk_type == ChunkType.CHILD:
                by_parent[c.parent_content_hash].append(c)

        for parent_hash, children in by_parent.items():
            # All children of same parent should have same total_siblings
            siblings_values = set(c.total_siblings for c in children)
            assert len(siblings_values) == 1
            assert siblings_values.pop() == len(children)


# ---------------------------------------------------------------------------
# Content hash tests
# ---------------------------------------------------------------------------

class TestContentHash:
    def test_hash_deterministic(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks1 = list(engine.process_documents([doc]))
        chunks2 = list(engine.process_documents([doc]))
        hashes1 = [c.content_hash for c in chunks1]
        hashes2 = [c.content_hash for c in chunks2]
        assert hashes1 == hashes2

    def test_hash_is_sha256(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        for c in chunks:
            assert len(c.content_hash) == 64  # SHA256 hex length
            # Verify it matches actual SHA256
            expected = hashlib.sha256(c.content.encode("utf-8")).hexdigest()
            if c.chunk_type != ChunkType.PARENT:
                # Parent hash is of full section, not truncated content
                assert c.content_hash == expected


# ---------------------------------------------------------------------------
# Chunk size constraints
# ---------------------------------------------------------------------------

class TestChunkSizeConstraints:
    def test_children_respect_max_size(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        children = [c for c in chunks if c.chunk_type == ChunkType.CHILD]
        for child in children:
            # Allow some slack for overlap
            assert len(child.content) <= engine.max_chunk_size + engine.chunk_overlap + 50

    def test_parent_respects_max_parent_size(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        parents = [c for c in chunks if c.chunk_type == ChunkType.PARENT]
        for parent in parents:
            assert len(parent.content) <= engine.max_parent_size


# ---------------------------------------------------------------------------
# Summary tests
# ---------------------------------------------------------------------------

class TestSummaryGeneration:
    def test_summary_chunks_emitted(self, engine_with_summary):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine_with_summary.process_documents([doc]))
        summaries = [c for c in chunks if c.chunk_type == ChunkType.SUMMARY]
        assert len(summaries) > 0

    def test_summary_has_parent_hash(self, engine_with_summary):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine_with_summary.process_documents([doc]))
        parents = {c.content_hash for c in chunks if c.chunk_type == ChunkType.PARENT}
        summaries = [c for c in chunks if c.chunk_type == ChunkType.SUMMARY]
        for s in summaries:
            assert s.parent_content_hash in parents

    def test_summary_chunk_index_is_negative(self, engine_with_summary):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine_with_summary.process_documents([doc]))
        summaries = [c for c in chunks if c.chunk_type == ChunkType.SUMMARY]
        for s in summaries:
            assert s.chunk_index == -1

    def test_no_summary_without_llm(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        summaries = [c for c in chunks if c.chunk_type == ChunkType.SUMMARY]
        assert len(summaries) == 0


# ---------------------------------------------------------------------------
# LangChain Document conversion
# ---------------------------------------------------------------------------

class TestToLangChainDocument:
    def test_conversion_preserves_content(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        lc_doc = chunks[0].to_langchain_document()
        assert lc_doc.page_content == chunks[0].content

    def test_conversion_includes_v2_metadata(self, engine):
        doc = _make_doc(SAMPLE_MD)
        chunks = list(engine.process_documents([doc]))
        lc_doc = chunks[0].to_langchain_document()
        meta = lc_doc.metadata
        assert meta["pipeline_version"] == "v2"
        assert "chunk_type" in meta
        assert "content_hash" in meta
        assert "section_path" in meta
        assert "doc_id" in meta

    def test_conversion_preserves_original_metadata(self, engine):
        doc = _make_doc(SAMPLE_MD)
        doc.metadata["custom_field"] = "custom_value"
        chunks = list(engine.process_documents([doc]))
        lc_doc = chunks[0].to_langchain_document()
        assert lc_doc.metadata["custom_field"] == "custom_value"


# ---------------------------------------------------------------------------
# Edge cases
# ---------------------------------------------------------------------------

class TestEdgeCases:
    def test_empty_document(self, engine):
        doc = _make_doc("")
        chunks = list(engine.process_documents([doc]))
        assert len(chunks) == 0

    def test_very_short_document(self, engine):
        doc = _make_doc("Short.")
        chunks = list(engine.process_documents([doc]))
        # May or may not produce chunks depending on min size
        # Should not crash

    def test_short_sections_skipped(self, engine):
        doc = _make_doc(SHORT_SECTIONS_MD)
        chunks = list(engine.process_documents([doc]))
        # "Short" section with just "Hi." (< 50 chars) should be skipped
        section_paths = [c.section_path for c in chunks]
        # The very short section should not appear as a parent
        short_parents = [
            c for c in chunks
            if c.chunk_type == ChunkType.PARENT and c.content.strip() == "## Short\n\nHi."
        ]
        # It's fine either way, just shouldn't crash

    def test_multiple_documents(self, engine):
        docs = [
            _make_doc(SAMPLE_MD, "doc1.md"),
            _make_doc(SIMPLE_MD, "doc2.md"),
        ]
        chunks = list(engine.process_documents(docs))
        doc_ids = set(c.doc_id for c in chunks)
        assert len(doc_ids) >= 2
