"""
Tests for UnifiedEmbeddingEngine (Phase 1)

Tests:
- Content hash determinism
- Cache hit/miss behavior
- Batch processing with partial cache
- Retry on failure
- Query/passage prefix injection
- LangChain bridge interface
- MRL dimension truncation
- Feature flag gating via get_embeddings()
"""
import hashlib
import os
from unittest.mock import MagicMock, patch, call

import pytest

from rag.embedding_engine import (
    ContentHashCache,
    EmbeddingRequest,
    EmbeddingResult,
    UnifiedEmbeddingEngine,
    _LangChainEmbeddingsBridge,
    get_embeddings,
)


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

def _make_mock_embeddings(dim: int = 1024):
    """Create a mock LangChain Embeddings with deterministic vectors."""
    mock = MagicMock()
    # embed_query returns a single vector
    mock.embed_query.side_effect = lambda text: [
        float(i % 10) for i in range(dim)
    ]
    # embed_documents returns a list of vectors
    mock.embed_documents.side_effect = lambda texts: [
        [float((i + j) % 10) for i in range(dim)]
        for j, _ in enumerate(texts)
    ]
    return mock


@pytest.fixture
def mock_embeddings():
    return _make_mock_embeddings()


@pytest.fixture
def engine(mock_embeddings):
    return UnifiedEmbeddingEngine(
        primary_embeddings=mock_embeddings,
        model_id="test-model",
        dimension=1024,
        batch_size=2,  # small batch for testing
        max_retries=2,
        retry_base_delay=0.01,  # fast retries for tests
    )


# ---------------------------------------------------------------------------
# EmbeddingRequest tests
# ---------------------------------------------------------------------------

class TestEmbeddingRequest:
    def test_content_hash_auto_computed(self):
        req = EmbeddingRequest(text="hello world")
        expected = hashlib.sha256(b"hello world").hexdigest()
        assert req.content_hash == expected

    def test_content_hash_deterministic(self):
        req1 = EmbeddingRequest(text="same text")
        req2 = EmbeddingRequest(text="same text")
        assert req1.content_hash == req2.content_hash

    def test_different_text_different_hash(self):
        req1 = EmbeddingRequest(text="text a")
        req2 = EmbeddingRequest(text="text b")
        assert req1.content_hash != req2.content_hash

    def test_frozen_dataclass(self):
        req = EmbeddingRequest(text="immutable")
        with pytest.raises(AttributeError):
            req.text = "changed"


# ---------------------------------------------------------------------------
# ContentHashCache tests
# ---------------------------------------------------------------------------

class TestContentHashCache:
    def test_put_and_get(self):
        cache = ContentHashCache(max_size=10)
        cache.put("hash1", [1.0, 2.0, 3.0])
        assert cache.get("hash1") == [1.0, 2.0, 3.0]

    def test_miss_returns_none(self):
        cache = ContentHashCache(max_size=10)
        assert cache.get("nonexistent") is None

    def test_eviction_on_full(self):
        cache = ContentHashCache(max_size=2)
        cache.put("a", [1.0])
        cache.put("b", [2.0])
        cache.put("c", [3.0])  # should evict "a"
        assert cache.get("a") is None
        assert cache.get("b") == [2.0]
        assert cache.get("c") == [3.0]

    def test_lru_ordering(self):
        cache = ContentHashCache(max_size=2)
        cache.put("a", [1.0])
        cache.put("b", [2.0])
        cache.get("a")  # access "a", making "b" the LRU
        cache.put("c", [3.0])  # should evict "b"
        assert cache.get("a") == [1.0]
        assert cache.get("b") is None
        assert cache.get("c") == [3.0]

    def test_stats(self):
        cache = ContentHashCache(max_size=10)
        cache.put("a", [1.0])
        cache.get("a")  # hit
        cache.get("b")  # miss
        stats = cache.stats
        assert stats["hits"] == 1
        assert stats["misses"] == 1
        assert stats["size"] == 1


# ---------------------------------------------------------------------------
# UnifiedEmbeddingEngine tests
# ---------------------------------------------------------------------------

class TestUnifiedEmbeddingEngine:
    def test_embed_query_adds_prefix(self, engine, mock_embeddings):
        engine.embed_query("test question")
        mock_embeddings.embed_query.assert_called_once_with("query: test question")

    def test_embed_query_returns_result(self, engine):
        result = engine.embed_query("test")
        assert isinstance(result, EmbeddingResult)
        assert len(result.vector) == 1024
        assert result.model_id == "test-model"
        assert result.dimension == 1024
        assert result.content_hash == hashlib.sha256(b"test").hexdigest()

    def test_embed_passages_adds_prefix(self, engine, mock_embeddings):
        engine.embed_passages(["text1", "text2"])
        mock_embeddings.embed_documents.assert_called_once_with(
            ["passage: text1", "passage: text2"]
        )

    def test_embed_passages_returns_results(self, engine):
        results = engine.embed_passages(["a", "b"])
        assert len(results) == 2
        for r in results:
            assert isinstance(r, EmbeddingResult)
            assert len(r.vector) == 1024

    def test_embed_passages_cache_hit(self, engine, mock_embeddings):
        # First call populates cache
        engine.embed_passages(["cached text"])
        mock_embeddings.embed_documents.reset_mock()

        # Second call should hit cache
        results = engine.embed_passages(["cached text"])
        mock_embeddings.embed_documents.assert_not_called()
        assert results[0].cached is True

    def test_embed_passages_partial_cache(self, engine, mock_embeddings):
        # Cache one text
        engine.embed_passages(["text1"])
        mock_embeddings.embed_documents.reset_mock()

        # Request both cached and new
        results = engine.embed_passages(["text1", "text2"])
        assert results[0].cached is True
        assert results[1].cached is False
        # Only text2 should be sent to API
        mock_embeddings.embed_documents.assert_called_once_with(
            ["passage: text2"]
        )

    def test_embed_passages_batching(self, engine, mock_embeddings):
        """Engine has batch_size=2, so 3 texts should be 2 API calls."""
        engine.embed_passages(["a", "b", "c"])
        assert mock_embeddings.embed_documents.call_count == 2

    def test_retry_on_failure(self, engine, mock_embeddings):
        """Should retry on transient failure."""
        mock_embeddings.embed_query.side_effect = [
            Exception("transient"),
            [1.0] * 1024,
        ]
        result = engine.embed_query("retry test")
        assert len(result.vector) == 1024
        assert mock_embeddings.embed_query.call_count == 2

    def test_retry_exhaustion_raises(self, engine, mock_embeddings):
        """Should raise after exhausting retries."""
        mock_embeddings.embed_query.side_effect = Exception("persistent")
        with pytest.raises(Exception, match="persistent"):
            engine.embed_query("fail test")
        assert mock_embeddings.embed_query.call_count == 2  # max_retries=2

    def test_content_hash_determinism(self, engine):
        r1 = engine.embed_passages(["same text"])
        r2 = engine.embed_passages(["same text"])
        assert r1[0].content_hash == r2[0].content_hash

    def test_mrl_truncation(self, engine):
        result = engine.embed_query_mrl("test", dimensions=[256, 512, 1024])
        assert 256 in result
        assert 512 in result
        assert 1024 in result
        assert len(result[256]) == 256
        assert len(result[512]) == 512
        assert len(result[1024]) == 1024

    def test_truncate_dimension_static(self):
        vec = list(range(1024))
        truncated = UnifiedEmbeddingEngine.truncate_dimension(vec, 256)
        assert len(truncated) == 256
        assert truncated == list(range(256))


# ---------------------------------------------------------------------------
# LangChain bridge tests
# ---------------------------------------------------------------------------

class TestLangChainBridge:
    def test_embed_documents(self, engine):
        bridge = engine.as_langchain_embeddings()
        vecs = bridge.embed_documents(["doc1", "doc2"])
        assert len(vecs) == 2
        assert all(len(v) == 1024 for v in vecs)

    def test_embed_query(self, engine):
        bridge = engine.as_langchain_embeddings()
        vec = bridge.embed_query("question")
        assert len(vec) == 1024

    def test_bridge_is_embeddings_instance(self, engine):
        from langchain_core.embeddings import Embeddings
        bridge = engine.as_langchain_embeddings()
        assert isinstance(bridge, Embeddings)


# ---------------------------------------------------------------------------
# get_embeddings() feature flag tests
# ---------------------------------------------------------------------------

class TestGetEmbeddings:
    @patch.dict(os.environ, {"EMBEDDING_PIPELINE_V2": "false"}, clear=False)
    @patch("langchain_nvidia_ai_endpoints.NVIDIAEmbeddings")
    def test_v1_fallback(self, mock_nvidia_cls):
        """When V2 is off, should return raw NVIDIAEmbeddings."""
        mock_nvidia_cls.return_value = MagicMock()
        result = get_embeddings()
        mock_nvidia_cls.assert_called_once()

    @patch.dict(
        os.environ,
        {"EMBEDDING_PIPELINE_V2": "true", "NVIDIA_API_KEY": "test-key"},
        clear=False,
    )
    @patch("langchain_nvidia_ai_endpoints.NVIDIAEmbeddings")
    def test_v2_enabled(self, mock_nvidia_cls):
        """When V2 is on, should return _LangChainEmbeddingsBridge."""
        mock_nvidia_cls.return_value = MagicMock()
        result = get_embeddings()
        assert isinstance(result, _LangChainEmbeddingsBridge)
