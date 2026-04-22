"""Tests for StreamingIngestionPipeline — end-to-end with mocks."""
import asyncio
from pathlib import Path

import pytest

from langchain_core.documents import Document

from rag.pipeline.checkpoint_store import CheckpointStore
from rag.pipeline.resource_governor import GovernorConfig, ResourceGovernor
from rag.pipeline.streaming_pipeline import (
    SENTINEL,
    MetadataStage,
    PipelineItem,
    PipelineStats,
    StreamingIngestionPipeline,
    _compute_file_hash,
)


@pytest.fixture()
def tmp_docs(tmp_path):
    """Create a temp directory with sample Markdown files."""
    for i in range(3):
        (tmp_path / f"doc_{i}.md").write_text(
            f"# Document {i}\n\nThis is test content for document {i}.\n\n"
            f"## Section A\n\nSome analysis about topic A in document {i}. "
            f"This section has enough content to be chunked properly. " * 5
            + "\n\n"
            f"## Section B\n\nAnother section about topic B. " * 3,
            encoding="utf-8",
        )
    return tmp_path


class TestFileHash:
    def test_stable_hash(self, tmp_docs):
        f = tmp_docs / "doc_0.md"
        h1 = _compute_file_hash(f)
        h2 = _compute_file_hash(f)
        assert h1 == h2
        assert len(h1) == 20

    def test_different_files_different_hash(self, tmp_docs):
        h0 = _compute_file_hash(tmp_docs / "doc_0.md")
        h1 = _compute_file_hash(tmp_docs / "doc_1.md")
        assert h0 != h1


class TestSentinelCascade:
    def test_sentinel_propagates(self):
        async def _test():
            q_in = asyncio.Queue(maxsize=10)
            q_out = asyncio.Queue(maxsize=10)
            dead = asyncio.Queue()
            stats = PipelineStats()
            gov = ResourceGovernor(GovernorConfig(
                max_rss_mb=99999, memory_check_interval=60
            ))
            gov.init_async_primitives()
            cp = CheckpointStore(":memory:")

            stage = MetadataStage(
                name="metadata",
                input_queue=q_in,
                output_queue=q_out,
                dead_letter=dead,
                governor=gov,
                checkpoint=cp,
                stats=stats,
                batch_size=5,
                batch_timeout=0.1,
            )

            await q_in.put(SENTINEL)
            await asyncio.wait_for(stage.run(), timeout=2.0)

            result = await q_out.get()
            assert result is SENTINEL
            cp.close()

        asyncio.run(_test())


class TestMetadataStage:
    def test_enriches_metadata(self, tmp_docs):
        async def _test():
            q_in = asyncio.Queue(maxsize=10)
            q_out = asyncio.Queue(maxsize=10)
            dead = asyncio.Queue()
            stats = PipelineStats()
            gov = ResourceGovernor(GovernorConfig(
                max_rss_mb=99999, memory_check_interval=60
            ))
            gov.init_async_primitives()
            cp = CheckpointStore(":memory:")

            stage = MetadataStage(
                name="metadata",
                input_queue=q_in,
                output_queue=q_out,
                dead_letter=dead,
                governor=gov,
                checkpoint=cp,
                stats=stats,
                batch_size=5,
                batch_timeout=0.1,
            )

            doc = Document(
                page_content="# Test\n\nContent",
                metadata={
                    "source": str(tmp_docs / "doc_0.md"),
                    "file_path": str(tmp_docs / "doc_0.md"),
                },
            )
            item = PipelineItem(
                file_hash="testhash",
                source_path=str(tmp_docs / "doc_0.md"),
                document=doc,
            )
            await q_in.put(item)
            await q_in.put(SENTINEL)

            await asyncio.wait_for(stage.run(), timeout=5.0)

            result = await q_out.get()
            assert isinstance(result, PipelineItem)
            assert result.document.metadata.get("file_name") is not None
            assert result.document.metadata.get("load_time") is not None
            assert stats.docs_enriched == 1
            cp.close()

        asyncio.run(_test())


class TestPipelineEndToEnd:
    def test_pipeline_scans_and_completes(self, tmp_docs, tmp_path):
        async def _test():
            pipeline = StreamingIngestionPipeline(
                source_dirs=[str(tmp_docs)],
                config=GovernorConfig(
                    max_rss_mb=99999,
                    memory_check_interval=60,
                    q_file_scan=5,
                    q_metadata=5,
                    q_chunking=10,
                    q_embedding=5,
                    q_store=5,
                    batch_metadata=2,
                    batch_timeout=0.5,
                ),
                checkpoint_db=str(tmp_path / "e2e.db"),
                summary_llm=None,
                embedding_engine=None,
                vector_store=None,
                neo4j_driver=None,
            )

            stats = await asyncio.wait_for(pipeline.run(), timeout=30.0)

            assert stats.files_scanned == 3
            assert stats.docs_enriched == 3
            assert stats.chunks_produced > 0
            assert stats.dead_letters == 0

        asyncio.run(_test())
