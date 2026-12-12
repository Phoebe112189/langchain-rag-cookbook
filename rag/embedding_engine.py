"""
Unified Embedding Engine V2

PR-2 goals:
- keyed cache: content_hash + model + dim + profile + mode + collection
- MRL contract: compact/full profile metadata helpers
- backward compatible get_embeddings() and LangChain Embeddings bridge
"""
from __future__ import annotations

import hashlib
import logging
import os
import socket
import time
from collections import OrderedDict
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple, Union

import requests
from langchain_core.embeddings import Embeddings
from requests.adapters import HTTPAdapter

from rag.pipeline.schema import (
    EmbeddingMode,
    EmbeddingProfile,
    EmbeddingRecord,
    compute_content_hash,
)
from rag.providers import get_embedding_provider_name

logger = logging.getLogger(__name__)
_NVIDIA_DNS_OK: Optional[bool] = None


def _verify_nvidia_dns(host: str = "integrate.api.nvidia.com", port: int = 443) -> bool:
    """Pre-flight DNS check before starting the embedding pipeline."""
    global _NVIDIA_DNS_OK
    if _NVIDIA_DNS_OK is True:
        return True
    try:
        socket.getaddrinfo(host, port)
        _NVIDIA_DNS_OK = True
        return True
    except socket.gaierror as exc:
        _NVIDIA_DNS_OK = False
        logger.error("NVIDIA API DNS resolution failed for %s:%s: %s", host, port, exc)
        return False


def _build_nvidia_session(verify_ssl: Union[bool, str] = True) -> requests.Session:
    """Use a keep-alive session to reduce repeated connection setup during ingestion."""
    session = requests.Session()
    session.verify = verify_ssl
    pool_size = int(os.getenv("NVIDIA_SESSION_POOL_SIZE", "4"))
    adapter = HTTPAdapter(pool_connections=pool_size, pool_maxsize=pool_size, max_retries=0)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


@dataclass(frozen=True)
class EmbeddingCacheKey:
    content_hash: str
    model_id: str
    dimension: int
    profile: str
    mode: str
    collection: str

    def as_tuple(self) -> Tuple[str, str, int, str, str, str]:
        return (
            self.content_hash,
            self.model_id,
            self.dimension,
            self.profile,
            self.mode,
            self.collection,
        )


@dataclass(frozen=True)
class EmbeddingRequest:
    text: str
    mode: str = "passage"
    profile: str = "full"
    content_hash: str = ""

    def __post_init__(self):
        if not self.content_hash:
            object.__setattr__(self, "content_hash", compute_content_hash(self.text))


@dataclass
class EmbeddingResult:
    vector: List[float]
    content_hash: str
    model_id: str
    dimension: int
    profile: str = "full"
    mode: str = "passage"
    collection: str = "default"
    cached: bool = False
    latency_ms: float = 0.0

    def to_embedding_record(self) -> EmbeddingRecord:
        return EmbeddingRecord(
            content_hash=self.content_hash,
            mode=EmbeddingMode(self.mode),
            model=self.model_id,
            dim=self.dimension,
            profile=EmbeddingProfile(self.profile),
        )


class ContentHashCache:
    """
    LRU cache keyed by EmbeddingCacheKey.

    Backward compatibility:
    - get(content_hash)
    - put(content_hash, vector)
    still work and default to passage/full/default collection.
    """

    def __init__(
        self,
        max_size: int = 10_000,
        db_engine=None,
        default_model_id: str = "nvidia/nv-embedqa-e5-v5",
        default_dimension: int = 1024,
        default_collection: str = "default",
    ):
        self._cache: OrderedDict[Tuple[str, str, int, str, str, str], List[float]] = (
            OrderedDict()
        )
        self._max_size = max_size
        self._db_engine = db_engine
        self._hits = 0
        self._misses = 0
        self.default_model_id = default_model_id
        self.default_dimension = default_dimension
        self.default_collection = default_collection

    def _mk_key(
        self,
        content_hash: str,
        model_id: Optional[str],
        dimension: Optional[int],
        profile: Optional[str],
        mode: Optional[str],
        collection: Optional[str],
    ) -> EmbeddingCacheKey:
        return EmbeddingCacheKey(
            content_hash=content_hash,
            model_id=model_id or self.default_model_id,
            dimension=dimension or self.default_dimension,
            profile=profile or EmbeddingProfile.FULL.value,
            mode=mode or EmbeddingMode.PASSAGE.value,
            collection=collection or self.default_collection,
        )

    def get(
        self,
        content_hash: str,
        *,
        model_id: Optional[str] = None,
        dimension: Optional[int] = None,
        profile: Optional[str] = None,
        mode: Optional[str] = None,
        collection: Optional[str] = None,
    ) -> Optional[List[float]]:
        key = self._mk_key(content_hash, model_id, dimension, profile, mode, collection)
        raw_key = key.as_tuple()

        if raw_key in self._cache:
            self._cache.move_to_end(raw_key)
            self._hits += 1
            return self._cache[raw_key]

        if self._db_engine:
            vec = self._lookup_db(key)
            if vec is not None:
                self.put(
                    content_hash,
                    vec,
                    model_id=key.model_id,
                    dimension=key.dimension,
                    profile=key.profile,
                    mode=key.mode,
                    collection=key.collection,
                )
                self._hits += 1
                return vec

        self._misses += 1
        return None

    def put(
        self,
        content_hash: str,
        vector: List[float],
        *,
        model_id: Optional[str] = None,
        dimension: Optional[int] = None,
        profile: Optional[str] = None,
        mode: Optional[str] = None,
        collection: Optional[str] = None,
    ):
        key = self._mk_key(content_hash, model_id, dimension, profile, mode, collection)
        raw_key = key.as_tuple()

        if raw_key in self._cache:
            self._cache.move_to_end(raw_key)
            return
        if len(self._cache) >= self._max_size:
            self._cache.popitem(last=False)
        self._cache[raw_key] = vector

    @property
    def stats(self) -> Dict[str, Union[int, float]]:
        total = self._hits + self._misses
        return {
            "size": len(self._cache),
            "hits": self._hits,
            "misses": self._misses,
            "hit_rate": round(self._hits / max(total, 1), 3),
        }

    def _lookup_db(self, key: EmbeddingCacheKey) -> Optional[List[float]]:
        """Query pgvector by keyed metadata contract. Falls back to legacy rows."""
        try:
            from sqlalchemy import text as sql_text

            with self._db_engine.connect() as conn:
                result = conn.execute(
                    sql_text(
                        "SELECT embedding FROM langchain_pg_embedding "
                        "WHERE cmetadata->>'content_hash' = :hash "
                        "AND (cmetadata->>'embedding_model' = :model OR cmetadata->>'embedding_model' IS NULL) "
                        "AND (cmetadata->>'embedding_dim' = :dim OR cmetadata->>'embedding_dim' IS NULL) "
                        "AND (cmetadata->>'embedding_profile' = :profile OR cmetadata->>'embedding_profile' IS NULL) "
                        "AND (cmetadata->>'embedding_mode' = :mode OR cmetadata->>'embedding_mode' IS NULL) "
                        "AND (cmetadata->>'collection_name' = :collection OR cmetadata->>'collection_name' IS NULL) "
                        "LIMIT 1"
                    ),
                    {
                        "hash": key.content_hash,
                        "model": key.model_id,
                        "dim": str(key.dimension),
                        "profile": key.profile,
                        "mode": key.mode,
                        "collection": key.collection,
                    },
                )
                row = result.fetchone()
                if row and row[0] is not None:
                    return list(row[0])
        except Exception as e:
            logger.debug(f"DB keyed cache lookup failed: {e}")
        return None


class UnifiedEmbeddingEngine:
    def __init__(
        self,
        primary_embeddings: Embeddings,
        model_id: str = "nvidia/nv-embedqa-e5-v5",
        dimension: int = 1024,
        batch_size: int = 16,
        max_retries: int = 5,
        retry_base_delay: float = 3.0,
        cache: Optional[ContentHashCache] = None,
        query_prefix: str = "query: ",
        passage_prefix: str = "passage: ",
        collection_name: str = "financial-kb",
        mrl_compact_dim: int = 256,
        mrl_full_dim: int = 1024,
    ):
        self.primary = primary_embeddings
        self.model_id = model_id
        self.dimension = dimension
        self.batch_size = batch_size
        self.max_retries = max_retries
        self.retry_base_delay = retry_base_delay
        self.query_prefix = query_prefix
        self.passage_prefix = passage_prefix
        self.collection_name = collection_name
        self.mrl_compact_dim = mrl_compact_dim
        self.mrl_full_dim = max(mrl_full_dim, dimension)
        self.cache = cache or ContentHashCache(
            default_model_id=model_id,
            default_dimension=dimension,
            default_collection=collection_name,
        )

    @classmethod
    def from_env(cls, db_engine=None) -> "UnifiedEmbeddingEngine":
        provider = get_embedding_provider_name()
        custom_provider = os.getenv("EMBEDDING_CUSTOM_PROVIDER", "").strip()
        if provider == "custom" or custom_provider:
            module_path, _, class_name = custom_provider.partition(":")
            if not module_path or not class_name:
                raise ValueError("EMBEDDING_CUSTOM_PROVIDER must be 'module:ClassName'")
            mod = __import__(module_path, fromlist=[class_name])
            klass = getattr(mod, class_name)
            primary = klass()
            model = os.getenv("EMBEDDING_CUSTOM_MODEL_ID", "custom-embeddings")
        else:
            from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

            model = os.getenv("NVIDIA_MODEL", "nvidia/nv-embedqa-e5-v5")
            api_key = os.getenv("NVIDIA_API_KEY")
            if not api_key:
                raise EnvironmentError("NVIDIA_API_KEY not set. Set it in .env or environment.")
            if not _verify_nvidia_dns():
                raise RuntimeError("NVIDIA API DNS resolution failed. Check network or VPN before ingestion.")
            primary = NVIDIAEmbeddings(
                model=model,
                api_key=api_key,
                truncate="END",
                timeout=float(os.getenv("NVIDIA_EMBED_TIMEOUT_SEC", "60")),
                max_batch_size=int(os.getenv("NVIDIA_MAX_BATCH_SIZE", "16")),
            )
            primary._client.get_session_fn = lambda: _build_nvidia_session(primary._client.verify_ssl)

        dim = int(os.getenv("EMBEDDING_FULL_DIM", "1024"))
        compact = int(os.getenv("EMBEDDING_COMPACT_DIM", "256"))
        collection = os.getenv("EMBEDDING_COLLECTION", "financial-kb")

        cache = ContentHashCache(
            db_engine=db_engine,
            max_size=int(os.getenv("EMBEDDING_CACHE_MAX_SIZE", "10000")),
            default_model_id=model,
            default_dimension=dim,
            default_collection=collection,
        )

        return cls(
            primary_embeddings=primary,
            model_id=model,
            dimension=dim,
            batch_size=int(os.getenv("EMBEDDING_BATCH_SIZE", "16")),
            max_retries=int(os.getenv("EMBEDDING_MAX_RETRIES", "5")),
            retry_base_delay=float(os.getenv("EMBEDDING_RETRY_BASE_DELAY", "3.0")),
            query_prefix=os.getenv("EMBEDDING_QUERY_PREFIX", "query: "),
            passage_prefix=os.getenv("EMBEDDING_PASSAGE_PREFIX", "passage: "),
            collection_name=collection,
            mrl_compact_dim=compact,
            mrl_full_dim=dim,
            cache=cache,
        )

    def embed_query(self, text: str) -> EmbeddingResult:
        t0 = time.monotonic()
        prefixed = f"{self.query_prefix}{text}"
        vector = self._embed_single_with_retry(prefixed)
        latency = (time.monotonic() - t0) * 1000
        return EmbeddingResult(
            vector=vector,
            content_hash=compute_content_hash(text),
            model_id=self.model_id,
            dimension=len(vector),
            profile=EmbeddingProfile.FULL.value,
            mode=EmbeddingMode.QUERY.value,
            collection=self.collection_name,
            latency_ms=latency,
        )

    def embed_passages(
        self,
        texts: List[str],
        *,
        profile: str = EmbeddingProfile.FULL.value,
    ) -> List[EmbeddingResult]:
        t0 = time.monotonic()
        results: List[Optional[EmbeddingResult]] = [None] * len(texts)
        to_embed: List[Tuple[int, str, str]] = []

        target_dim = self._profile_dim(profile)

        for i, text in enumerate(texts):
            content_hash = compute_content_hash(text)
            cached_vec = self.cache.get(
                content_hash,
                model_id=self.model_id,
                dimension=target_dim,
                profile=profile,
                mode=EmbeddingMode.PASSAGE.value,
                collection=self.collection_name,
            )
            if cached_vec is not None:
                results[i] = EmbeddingResult(
                    vector=cached_vec,
                    content_hash=content_hash,
                    model_id=self.model_id,
                    dimension=len(cached_vec),
                    profile=profile,
                    mode=EmbeddingMode.PASSAGE.value,
                    collection=self.collection_name,
                    cached=True,
                )
            else:
                to_embed.append((i, text, content_hash))

        if to_embed:
            prefixed_texts = [f"{self.passage_prefix}{t}" for _, t, _ in to_embed]
            vectors = self._embed_batch_with_retry(prefixed_texts)

            for (orig_idx, _raw_text, content_hash), vec in zip(to_embed, vectors):
                vec = self.truncate_dimension(vec, target_dim)
                self.cache.put(
                    content_hash,
                    vec,
                    model_id=self.model_id,
                    dimension=len(vec),
                    profile=profile,
                    mode=EmbeddingMode.PASSAGE.value,
                    collection=self.collection_name,
                )
                results[orig_idx] = EmbeddingResult(
                    vector=vec,
                    content_hash=content_hash,
                    model_id=self.model_id,
                    dimension=len(vec),
                    profile=profile,
                    mode=EmbeddingMode.PASSAGE.value,
                    collection=self.collection_name,
                )

        latency = (time.monotonic() - t0) * 1000
        cached_count = sum(1 for r in results if r and r.cached)
        if cached_count:
            logger.debug(
                "Embed batch: %s texts, %s cached, %s API calls, %.0fms",
                len(texts),
                cached_count,
                len(to_embed),
                latency,
            )

        return results  # type: ignore[return-value]

    def embed_query_mrl(
        self, text: str, dimensions: Optional[List[int]] = None
    ) -> Dict[int, List[float]]:
        if dimensions is None:
            dimensions = [self.mrl_compact_dim, self.mrl_full_dim]
        result = self.embed_query(text)
        return {
            dim: result.vector[:dim]
            for dim in dimensions
            if 0 < dim <= len(result.vector)
        }

    def embed_query_mrl_contract(self, text: str) -> Dict[str, Tuple[List[float], EmbeddingRecord]]:
        """Return compact/full vectors with explicit embedding contract records."""
        base = self.embed_query(text)
        compact_vec = self.truncate_dimension(base.vector, self.mrl_compact_dim)
        full_vec = self.truncate_dimension(base.vector, self.mrl_full_dim)

        compact_record = EmbeddingRecord(
            content_hash=base.content_hash,
            mode=EmbeddingMode.QUERY,
            model=self.model_id,
            dim=len(compact_vec),
            profile=EmbeddingProfile.COMPACT,
        )
        full_record = EmbeddingRecord(
            content_hash=base.content_hash,
            mode=EmbeddingMode.QUERY,
            model=self.model_id,
            dim=len(full_vec),
            profile=EmbeddingProfile.FULL,
        )

        return {
            EmbeddingProfile.COMPACT.value: (compact_vec, compact_record),
            EmbeddingProfile.FULL.value: (full_vec, full_record),
        }

    @staticmethod
    def truncate_dimension(vector: List[float], dim: int) -> List[float]:
        return vector[: max(dim, 0)]

    def as_langchain_embeddings(self) -> Embeddings:
        return _LangChainEmbeddingsBridge(self)

    def _profile_dim(self, profile: str) -> int:
        if profile == EmbeddingProfile.COMPACT.value:
            return min(self.mrl_compact_dim, self.dimension)
        return self.dimension

    def _embed_batch_with_retry(self, texts: List[str]) -> List[List[float]]:
        all_vectors: List[List[float]] = []
        for batch_start in range(0, len(texts), self.batch_size):
            batch = texts[batch_start : batch_start + self.batch_size]
            for attempt in range(self.max_retries):
                try:
                    vecs = self.primary.embed_documents(batch)
                    all_vectors.extend(vecs)
                    break
                except Exception as e:
                    if attempt == self.max_retries - 1:
                        raise
                    delay = self.retry_base_delay * (2**attempt)
                    logger.warning(
                        "Embed batch retry %s/%s: %s, waiting %.1fs",
                        attempt + 1,
                        self.max_retries,
                        e,
                        delay,
                    )
                    time.sleep(delay)
        return all_vectors

    def _embed_single_with_retry(self, text: str) -> List[float]:
        for attempt in range(self.max_retries):
            try:
                return self.primary.embed_query(text)
            except Exception as e:
                if attempt == self.max_retries - 1:
                    raise
                delay = self.retry_base_delay * (2**attempt)
                logger.warning(
                    "Embed single retry %s/%s: %s, waiting %.1fs",
                    attempt + 1,
                    self.max_retries,
                    e,
                    delay,
                )
                time.sleep(delay)
        raise RuntimeError("Unreachable")

    async def embed_passages_async(
        self,
        texts: List[str],
        *,
        profile: str = "full",
    ) -> List["EmbeddingResult"]:
        """Async wrapper: offloads sync embed_passages to a thread pool.

        The internal _embed_batch_with_retry uses time.sleep() for backoff,
        which is fine inside a thread and won't block the event loop.
        """
        import asyncio

        return await asyncio.to_thread(self.embed_passages, texts, profile=profile)


class _LangChainEmbeddingsBridge(Embeddings):
    def __init__(self, engine: UnifiedEmbeddingEngine):
        self._engine = engine

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        profile = EmbeddingProfile.FULL.value
        if os.getenv("ENABLE_MRL_COARSE_FILTER", "").lower() in ("1", "true", "yes"):
            profile = EmbeddingProfile.COMPACT.value
        results = self._engine.embed_passages(texts, profile=profile)
        return [r.vector for r in results]

    def embed_query(self, text: str) -> List[float]:
        if os.getenv("ENABLE_MRL_COARSE_FILTER", "").lower() in ("1", "true", "yes"):
            compact = self._engine.embed_query_mrl_contract(text)[EmbeddingProfile.COMPACT.value][0]
            return compact
        return self._engine.embed_query(text).vector


def get_embeddings(db_engine=None) -> Embeddings:
    v2_enabled = os.getenv("EMBEDDING_PIPELINE_V2", "").lower() in ("1", "true", "yes")

    if v2_enabled:
        engine = UnifiedEmbeddingEngine.from_env(db_engine=db_engine)
        logger.info(
            "Embedding Pipeline V2 enabled: %s, dim=%s, batch=%s, collection=%s",
            engine.model_id,
            engine.dimension,
            engine.batch_size,
            engine.collection_name,
        )
        return engine.as_langchain_embeddings()

    provider = (os.getenv("EMBEDDING_PROVIDER", "local") or "local").strip().lower()
    if provider in {"local", "lmstudio", "llama_cpp", "openai_compatible"}:
        from rag.embeddings_local import OpenAICompatibleEmbeddings

        return OpenAICompatibleEmbeddings()

    from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

    if not _verify_nvidia_dns():
        raise RuntimeError("NVIDIA API DNS resolution failed. Check network or VPN before embedding.")

    embeddings = NVIDIAEmbeddings(
        model=os.getenv("NVIDIA_MODEL", "nvidia/nv-embedqa-e5-v5"),
        api_key=os.getenv("NVIDIA_API_KEY"),
        truncate="END",
        timeout=float(os.getenv("NVIDIA_EMBED_TIMEOUT_SEC", "60")),
        max_batch_size=int(os.getenv("NVIDIA_MAX_BATCH_SIZE", "16")),
    )
    embeddings._client.get_session_fn = lambda: _build_nvidia_session(embeddings._client.verify_ssl)
    return embeddings
