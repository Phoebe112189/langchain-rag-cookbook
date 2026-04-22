import hashlib
from unittest.mock import MagicMock

from rag.embedding_engine import ContentHashCache, UnifiedEmbeddingEngine
from rag.pipeline.schema import EmbeddingProfile


def _make_mock_embeddings(dim: int = 1024):
    mock = MagicMock()
    mock.embed_query.side_effect = lambda text: [float(i % 7) for i in range(dim)]
    mock.embed_documents.side_effect = (
        lambda texts: [[float((i + j) % 7) for i in range(dim)] for j, _ in enumerate(texts)]
    )
    return mock


def test_keyed_cache_does_not_collide_between_profiles():
    cache = ContentHashCache(default_model_id="m1", default_dimension=1024, default_collection="c1")
    h = hashlib.sha256(b"same").hexdigest()
    cache.put(h, [1.0, 2.0], profile="full", mode="passage", collection="c1")
    cache.put(h, [9.0, 8.0], profile="compact", mode="passage", collection="c1", dimension=256)

    full = cache.get(h, profile="full", mode="passage", collection="c1", dimension=1024)
    compact = cache.get(h, profile="compact", mode="passage", collection="c1", dimension=256)

    assert full == [1.0, 2.0]
    assert compact == [9.0, 8.0]


def test_keyed_cache_does_not_collide_between_modes():
    cache = ContentHashCache(default_model_id="m1", default_dimension=1024, default_collection="c1")
    h = hashlib.sha256(b"same").hexdigest()
    cache.put(h, [1.0], mode="query", profile="full")
    cache.put(h, [2.0], mode="passage", profile="full")

    assert cache.get(h, mode="query", profile="full") == [1.0]
    assert cache.get(h, mode="passage", profile="full") == [2.0]


def test_embed_passages_uses_profile_dimension_and_keyed_cache():
    mock_embeddings = _make_mock_embeddings(1024)
    engine = UnifiedEmbeddingEngine(
        primary_embeddings=mock_embeddings,
        model_id="test-model",
        dimension=1024,
        mrl_compact_dim=256,
        collection_name="financial-kb",
    )

    first = engine.embed_passages(["alpha"], profile=EmbeddingProfile.COMPACT.value)
    assert len(first[0].vector) == 256
    assert first[0].cached is False

    mock_embeddings.embed_documents.reset_mock()
    second = engine.embed_passages(["alpha"], profile=EmbeddingProfile.COMPACT.value)
    assert second[0].cached is True
    mock_embeddings.embed_documents.assert_not_called()


def test_embed_query_mrl_contract_returns_compact_and_full_records():
    mock_embeddings = _make_mock_embeddings(1024)
    engine = UnifiedEmbeddingEngine(
        primary_embeddings=mock_embeddings,
        model_id="test-model",
        dimension=1024,
        mrl_compact_dim=256,
        mrl_full_dim=1024,
    )

    out = engine.embed_query_mrl_contract("what is revenue guidance")
    compact_vec, compact_rec = out["compact"]
    full_vec, full_rec = out["full"]

    assert len(compact_vec) == 256
    assert len(full_vec) == 1024
    assert compact_rec.profile.value == "compact"
    assert full_rec.profile.value == "full"
    assert compact_rec.content_hash == full_rec.content_hash
