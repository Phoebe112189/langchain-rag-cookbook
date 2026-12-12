"""
Streaming Ingestion Pipeline V3

Producer-consumer pipeline with bounded asyncio.Queue instances connecting
each stage. Stages overlap: as soon as metadata cleaning produces a batch,
it hands off to chunking while continuing to process the next batch.

Architecture:
  [FileScanner] →Q1→ [MetadataStage] →Q2→ [ChunkStage] →Q3→ [EmbedStage] →Q4→ [StoreStage] →Q5→ [GraphSyncStage]

Backpressure: bounded queues + psutil memory monitor automatically slow
producers when downstream is saturated or memory is high.

Feature flag: STREAMING_PIPELINE_V3
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import logging
import os
import re
import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from langchain_core.documents import Document

from rag.pipeline.checkpoint_store import STAGES_ORDER, CheckpointStore
from rag.pipeline.date_metadata import resolve_date_metadata
from rag.pipeline.resource_governor import GovernorConfig, ResourceGovernor

logger = logging.getLogger(__name__)

# Sentinel object: pushed into queues to signal "no more items"
SENTINEL = object()


def _date_filename_context(file_path: str) -> str:
    p = Path(file_path)
    try:
        p = p.resolve()
    except Exception:
        pass
    return f"{p.parent.name}/{p.name}"


# ── Data contracts ──────────────────────────────────────────


@dataclass
class PipelineItem:
    """Unit of work flowing between stages."""

    file_hash: str
    source_path: str
    document: Optional[Document] = None
    chunks: Optional[List[Any]] = None  # List[ChunkRecord]
    embeddings: Optional[List[Any]] = None  # List[EmbeddingResult]
    metadata: Dict[str, Any] = field(default_factory=dict)
    stage: str = "file_scan"
    attempt: int = 0
    error: Optional[str] = None


@dataclass
class PipelineStats:
    """Accumulator for pipeline-wide progress counters."""

    files_scanned: int = 0
    files_skipped: int = 0
    docs_enriched: int = 0
    chunks_produced: int = 0
    chunks_embedded: int = 0
    chunks_stored: int = 0
    entities_synced: int = 0
    dead_letters: int = 0
    start_time: float = 0.0

    def elapsed_seconds(self) -> float:
        return time.monotonic() - self.start_time if self.start_time else 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "files_scanned": self.files_scanned,
            "files_skipped": self.files_skipped,
            "docs_enriched": self.docs_enriched,
            "chunks_produced": self.chunks_produced,
            "chunks_embedded": self.chunks_embedded,
            "chunks_stored": self.chunks_stored,
            "entities_synced": self.entities_synced,
            "dead_letters": self.dead_letters,
            "elapsed_s": round(self.elapsed_seconds(), 1),
        }


# ── Abstract stage ──────────────────────────────────────────


class PipelineStage(ABC):
    """Base class for all pipeline stages."""

    name: str
    max_retries: int = 3

    def __init__(
        self,
        name: str,
        input_queue: asyncio.Queue,
        output_queue: asyncio.Queue | None,
        dead_letter: asyncio.Queue,
        governor: ResourceGovernor,
        checkpoint: CheckpointStore,
        stats: PipelineStats,
        batch_size: int = 1,
        batch_timeout: float = 2.0,
    ):
        self.name = name
        self.input_queue = input_queue
        self.output_queue = output_queue
        self.dead_letter = dead_letter
        self.governor = governor
        self.checkpoint = checkpoint
        self.stats = stats
        self.batch_size = batch_size
        self.batch_timeout = batch_timeout

    async def run(self) -> None:
        """Main loop: collect batch → process → push downstream."""
        logger.info("[%s] stage started (batch_size=%d)", self.name, self.batch_size)
        while True:
            batch = await self._collect_batch()
            if batch is None:
                # Sentinel received — propagate downstream and exit
                if self.output_queue is not None:
                    await self.output_queue.put(SENTINEL)
                logger.info("[%s] stage finished", self.name)
                return

            try:
                results = await self.process_batch(batch)
                if self.output_queue is not None:
                    for item in results:
                        await self.output_queue.put(item)
                # Mark checkpoints
                for item in results:
                    self.checkpoint.mark_completed(item.file_hash, self.name)
            except Exception as e:
                logger.error("[%s] batch failed: %s", self.name, e, exc_info=True)
                for item in batch:
                    item.attempt += 1
                    if item.attempt < self.max_retries:
                        await self.input_queue.put(item)
                    else:
                        item.error = str(e)
                        await self.dead_letter.put(item)
                        self.stats.dead_letters += 1
                        self.checkpoint.mark_failed(item.file_hash, self.name, str(e))

    async def _collect_batch(self) -> Optional[List[PipelineItem]]:
        """Collect up to batch_size items, or return partial batch on timeout."""
        items: List[PipelineItem] = []

        # Block for the first item
        first = await self.input_queue.get()
        if first is SENTINEL:
            return None
        items.append(first)

        # Try to fill the rest within timeout
        deadline = time.monotonic() + self.batch_timeout
        while len(items) < self.batch_size:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            try:
                item = await asyncio.wait_for(
                    self.input_queue.get(), timeout=remaining
                )
                if item is SENTINEL:
                    # Put sentinel back for other consumers, process what we have
                    await self.input_queue.put(SENTINEL)
                    break
                items.append(item)
            except asyncio.TimeoutError:
                break

        return items

    @abstractmethod
    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        """Process a batch of items. Must be implemented by each stage."""
        ...


# ── Concrete stages ─────────────────────────────────────────


class FileScanStage(PipelineStage):
    """Scan source directories and yield PipelineItems for each file."""

    def __init__(
        self,
        output_queue: asyncio.Queue,
        dead_letter: asyncio.Queue,
        governor: ResourceGovernor,
        checkpoint: CheckpointStore,
        stats: PipelineStats,
        source_dirs: List[str],
        glob_pattern: str = "**/*.md",
    ):
        # FileScanStage doesn't use input_queue in the normal sense
        dummy_q: asyncio.Queue = asyncio.Queue(1)
        super().__init__(
            name="file_scan",
            input_queue=dummy_q,
            output_queue=output_queue,
            dead_letter=dead_letter,
            governor=governor,
            checkpoint=checkpoint,
            stats=stats,
        )
        self.source_dirs = source_dirs
        self.glob_pattern = glob_pattern

    async def run(self) -> None:
        """Override: scan files and push to output queue directly."""
        logger.info("[file_scan] scanning %d directories", len(self.source_dirs))
        for src_dir in self.source_dirs:
            src_path = Path(src_dir)
            if not src_path.exists():
                logger.warning("[file_scan] directory not found: %s", src_dir)
                continue

            for file_path in sorted(src_path.glob(self.glob_pattern)):
                # Backpressure: wait if memory is too high
                await self.governor.backpressure.wait()

                file_hash = _compute_file_hash(file_path)

                # Skip if already fully stored
                if self.checkpoint.is_completed(file_hash, "store"):
                    self.stats.files_skipped += 1
                    continue

                # Load document content
                try:
                    content = await asyncio.to_thread(file_path.read_text, "utf-8")
                except Exception as e:
                    logger.warning("[file_scan] failed to read %s: %s", file_path, e)
                    self.stats.dead_letters += 1
                    continue

                doc = Document(
                    page_content=content,
                    metadata={
                        "source": str(file_path),
                        "file_path": str(file_path),
                        "file_name": file_path.stem,
                    },
                )
                item = PipelineItem(
                    file_hash=file_hash,
                    source_path=str(file_path),
                    document=doc,
                    stage="file_scan",
                )

                await self.output_queue.put(item)
                self.stats.files_scanned += 1
                self.checkpoint.mark_completed(file_hash, "file_scan")

        # Signal downstream that scanning is done
        assert self.output_queue is not None
        await self.output_queue.put(SENTINEL)
        logger.info(
            "[file_scan] done: scanned=%d, skipped=%d",
            self.stats.files_scanned,
            self.stats.files_skipped,
        )

    async def process_batch(self, items: List[PipelineItem]) -> List[PipelineItem]:
        # Not used — run() handles everything
        return items


class MetadataStage(PipelineStage):
    """Extract metadata from filenames and content front-matter."""

    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        # Import the pure functions only (avoid module-level side effects)
        extract_metadata_from_filename = _get_metadata_extractors()[0]
        extract_metadata_from_content = _get_metadata_extractors()[1]
        try:
            from rag.entity_extractor import extract_entities_for_doc
        except Exception:
            extract_entities_for_doc = None

        healthy_items: List[PipelineItem] = []
        for item in items:
            if item.document is None:
                continue
            doc = item.document

            file_path = doc.metadata.get("file_path", doc.metadata.get("source", ""))
            file_meta = await asyncio.to_thread(
                extract_metadata_from_filename, file_path
            )
            doc.metadata.update(file_meta)

            content_meta = await asyncio.to_thread(
                extract_metadata_from_content, doc.page_content
            )
            doc.metadata.update(content_meta)
            doc.metadata.update(
                resolve_date_metadata(
                    (doc.page_content or "")[:20000],
                    _date_filename_context(str(file_path or "")),
                )
            )
            doc.metadata["quality_score"] = _compute_quality_score(doc.page_content, doc.metadata)

            if bool(doc.metadata.get("date_conflict")):
                reason = str(doc.metadata.get("date_conflict_reason") or "DATE_CONFLICT")
                item.stage = "metadata"
                item.error = f"date_conflict:{reason}"
                await self.dead_letter.put(item)
                self.stats.dead_letters += 1
                self.checkpoint.mark_failed(item.file_hash, "metadata", item.error)
                logger.error(
                    "[metadata] blocked due to date conflict: source=%s reason=%s",
                    file_path,
                    reason,
                )
                continue

            # Lightweight entity extraction for graph sync
            if extract_entities_for_doc and os.getenv("PIPELINE_ENTITY_EXTRACT", "true").lower() in ("1", "true", "yes"):
                entities = await asyncio.to_thread(
                    extract_entities_for_doc,
                    file_path,
                    doc.page_content,
                )
                if entities:
                    doc.metadata["entities"] = entities
                    item.metadata["entities"] = entities

            doc.metadata["load_time"] = datetime.now(timezone.utc).isoformat()
            item.stage = "metadata"
            self.stats.docs_enriched += 1
            item.metadata = doc.metadata
            healthy_items.append(item)

        return healthy_items


class ChunkStage(PipelineStage):
    """Chunk documents using ChunkingEngine V2 with async summary support."""

    def __init__(self, *args, summary_llm=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._summary_llm = summary_llm
        self._engine = None

    def _get_engine(self):
        if self._engine is None:
            from rag.chunking_engine import ChunkingEngine

            self._engine = ChunkingEngine(summary_llm=self._summary_llm)
        return self._engine

    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        engine = self._get_engine()
        results: List[PipelineItem] = []

        for item in items:
            if item.document is None:
                continue

            # Use async variant for non-blocking summary generation
            async with self.governor.llm_semaphore:
                chunks = await engine.process_document_async(item.document)

            item.chunks = chunks
            item.stage = "chunking"
            self.stats.chunks_produced += len(chunks)
            results.append(item)

        return results


class EmbedStage(PipelineStage):
    """Embed chunks using UnifiedEmbeddingEngine V2 with async support."""

    def __init__(self, *args, embedding_engine=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._engine = embedding_engine
        self._tried_init = embedding_engine is not None

    def _get_engine(self):
        # If explicitly set to None at construction, remain None (no embedding)
        if self._engine is None and not self._tried_init:
            self._tried_init = True
            try:
                from rag.embedding_engine import UnifiedEmbeddingEngine
                self._engine = UnifiedEmbeddingEngine.from_env()
            except Exception as e:
                logger.warning("[embedding] engine init failed: %s", e)
        return self._engine

    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        engine = self._get_engine()

        if engine is None:
            # No embedding engine configured — pass through
            for item in items:
                item.stage = "embedding"
            return items

        for item in items:
            if not item.chunks:
                continue

            texts = [c.content for c in item.chunks]

            # Batch embed with semaphore to respect API rate limits
            async with self.governor.embed_semaphore:
                embeddings = await engine.embed_passages_async(texts)

            item.embeddings = embeddings
            item.stage = "embedding"
            self.stats.chunks_embedded += len(embeddings)

        return items


class StoreStage(PipelineStage):
    """Store embedded chunks to PGVector."""

    def __init__(self, *args, vector_store=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._vector_store = vector_store

    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        if self._vector_store is None:
            logger.warning("[store] no vector_store configured, skipping")
            return items

        for item in items:
            if not item.chunks:
                continue

            docs = [c.to_langchain_document() for c in item.chunks]
            if item.embeddings:
                texts = [doc.page_content for doc in docs]
                metadatas = [doc.metadata for doc in docs]
                vectors = [emb.vector for emb in item.embeddings]
                await asyncio.to_thread(
                    self._vector_store.add_embeddings,
                    texts,
                    vectors,
                    metadatas,
                )
            else:
                await asyncio.to_thread(
                    self._vector_store.add_documents, docs
                )

            item.stage = "store"
            self.stats.chunks_stored += len(docs)

        return items


class GraphSyncStage(PipelineStage):
    """Sync entities/relations to Neo4j (best-effort, non-blocking)."""

    def __init__(self, *args, neo4j_driver=None, **kwargs):
        super().__init__(*args, **kwargs)
        self._driver = neo4j_driver

    async def process_batch(
        self, items: List[PipelineItem]
    ) -> List[PipelineItem]:
        if self._driver is None:
            # Neo4j not configured — pass through
            for item in items:
                item.stage = "graph_sync"
            return items

        for item in items:
            try:
                entities = item.metadata.get("entities", [])
                if entities:
                    await asyncio.to_thread(
                        self._sync_entities, entities
                    )
                    self.stats.entities_synced += len(entities)
            except Exception as e:
                # Graph sync is non-blocking: log and continue
                logger.warning(
                    "[graph_sync] failed for %s: %s", item.source_path, e
                )
            item.stage = "graph_sync"

        return items

    def _sync_entities(self, entities: List[Dict[str, Any]]) -> None:
        """Batch MERGE entities into Neo4j."""
        if not self._driver:
            return
        with self._driver.session() as session:
            for entity in entities:
                session.run(
                    "MERGE (e:Entity {name: $name}) "
                    "SET e.type = $type, e.updated_at = datetime()",
                    name=entity.get("name", ""),
                    type=entity.get("type", "unknown"),
                )


# ── Pipeline orchestrator ───────────────────────────────────


class StreamingIngestionPipeline:
    """Orchestrates the full streaming pipeline lifecycle."""

    def __init__(
        self,
        source_dirs: List[str],
        config: GovernorConfig | None = None,
        checkpoint_db: str = ".pipeline_checkpoint.db",
        summary_llm=None,
        embedding_engine=None,
        vector_store=None,
        neo4j_driver=None,
        glob_pattern: str = "**/*.md",
    ):
        self.source_dirs = source_dirs
        self.config = config or GovernorConfig()
        self.governor = ResourceGovernor(self.config)
        self.checkpoint = CheckpointStore(checkpoint_db)
        self.stats = PipelineStats()
        self.glob_pattern = glob_pattern

        # External dependencies (injected or lazy-loaded)
        self._summary_llm = summary_llm
        self._embedding_engine = embedding_engine
        self._vector_store = vector_store
        self._neo4j_driver = neo4j_driver

    async def run(self) -> PipelineStats:
        """Execute the full pipeline. Returns stats on completion."""
        self.stats.start_time = time.monotonic()
        run_id = self.checkpoint.start_run()

        # Initialize async primitives inside the event loop
        self.governor.init_async_primitives()
        await self.governor.start_monitor()

        # Create bounded queues (backpressure via maxsize)
        cfg = self.config
        q1 = asyncio.Queue(maxsize=cfg.q_file_scan)   # file_scan → metadata
        q2 = asyncio.Queue(maxsize=cfg.q_metadata)     # metadata → chunking
        q3 = asyncio.Queue(maxsize=cfg.q_chunking)     # chunking → embedding
        q4 = asyncio.Queue(maxsize=cfg.q_embedding)    # embedding → store
        q5 = asyncio.Queue(maxsize=cfg.q_store)        # store → graph_sync
        dead_letter: asyncio.Queue = asyncio.Queue()    # unbounded

        # Build stages
        common = dict(
            dead_letter=dead_letter,
            governor=self.governor,
            checkpoint=self.checkpoint,
            stats=self.stats,
        )

        file_scan = FileScanStage(
            output_queue=q1,
            source_dirs=self.source_dirs,
            glob_pattern=self.glob_pattern,
            **common,
        )

        metadata = MetadataStage(
            name="metadata",
            input_queue=q1,
            output_queue=q2,
            batch_size=cfg.batch_metadata,
            batch_timeout=cfg.batch_timeout,
            **common,
        )

        chunking = ChunkStage(
            name="chunking",
            input_queue=q2,
            output_queue=q3,
            batch_size=1,  # 1 doc → N chunks
            batch_timeout=cfg.batch_timeout,
            summary_llm=self._summary_llm,
            **common,
        )

        embedding = EmbedStage(
            name="embedding",
            input_queue=q3,
            output_queue=q4,
            batch_size=1,  # each item has batch_embed chunks internally
            batch_timeout=cfg.batch_timeout,
            embedding_engine=self._embedding_engine,
            **common,
        )

        store = StoreStage(
            name="store",
            input_queue=q4,
            output_queue=q5,
            batch_size=cfg.batch_store,
            batch_timeout=cfg.batch_timeout,
            vector_store=self._vector_store,
            **common,
        )

        graph_sync = GraphSyncStage(
            name="graph_sync",
            input_queue=q5,
            output_queue=None,  # terminal stage
            batch_size=cfg.batch_graph,
            batch_timeout=cfg.batch_timeout,
            neo4j_driver=self._neo4j_driver,
            **common,
        )

        # Launch all stages concurrently
        tasks = [
            asyncio.create_task(file_scan.run(), name="file_scan"),
            asyncio.create_task(metadata.run(), name="metadata"),
            asyncio.create_task(chunking.run(), name="chunking"),
            asyncio.create_task(embedding.run(), name="embedding"),
            asyncio.create_task(store.run(), name="store"),
            asyncio.create_task(graph_sync.run(), name="graph_sync"),
        ]

        logger.info(
            "Pipeline started: %d source dirs, %d stages",
            len(self.source_dirs),
            len(tasks),
        )

        # Wait for all stages to complete (sentinel cascades through)
        results = await asyncio.gather(*tasks, return_exceptions=True)
        for task_result, task in zip(results, tasks):
            if isinstance(task_result, Exception):
                logger.error(
                    "Stage %s failed: %s", task.get_name(), task_result
                )

        # Drain dead letter queue
        dead_items: List[PipelineItem] = []
        while not dead_letter.empty():
            dead_items.append(dead_letter.get_nowait())
        if dead_items:
            logger.warning(
                "Dead letter queue: %d items failed permanently", len(dead_items)
            )
            _save_dead_letters(dead_items)

        # Cleanup
        await self.governor.stop_monitor()
        self.governor.shutdown()
        self.checkpoint.finish_run(run_id, json.dumps(self.stats.to_dict()))

        logger.info("Pipeline completed: %s", self.stats.to_dict())
        return self.stats


# ── Helpers ─────────────────────────────────────────────────


def _extract_metadata_from_filename_builtin(file_path: str) -> dict:
    """Standalone metadata extraction from filename (no heavy imports)."""
    from pathlib import Path as _P
    import re as _re

    filename = _P(file_path).stem
    parts = filename.split("_")
    metadata = {"file_name": filename, "file_path": file_path}
    joined = str(_P(file_path).as_posix())

    doc_type = _infer_trading_doc_type(f"{joined} {filename}")
    if doc_type:
        metadata["doc_type"] = doc_type

    date_info = resolve_date_metadata("", _date_filename_context(file_path))
    metadata.update(date_info)

    if len(parts) >= 2:
        metadata["company"] = parts[0]
        for part in parts:
            if part.isdigit() and len(part) == 4:
                metadata["year"] = int(part)
            elif "Q" in part.upper():
                metadata["quarter"] = part.upper()
            elif "年报" in part:
                metadata["doc_type"] = "年报"
            elif "财报" in part or "earnings" in part.lower():
                metadata["doc_type"] = "财报"
            elif "研报" in part or "research" in part.lower():
                metadata["doc_type"] = "研报"
    return metadata


def _extract_metadata_from_content_builtin(content: str) -> dict:
    """Standalone metadata extraction from YAML front-matter."""
    metadata = {}
    if content.startswith("---"):
        try:
            import yaml

            end_idx = content.find("---", 3)
            if end_idx != -1:
                front_matter = content[3:end_idx]
                metadata = yaml.safe_load(front_matter) or {}
        except Exception:
            pass
    doc_type = _infer_trading_doc_type((content or "")[:4000])
    if doc_type:
        metadata["doc_type"] = doc_type
    if "observation_time" not in metadata and "publish_date_iso" not in metadata:
        metadata.update(resolve_date_metadata((content or "")[:4000], ""))
    return metadata


def _infer_trading_doc_type(text: str) -> Optional[str]:
    rules = [
        (r"tmtb.*(morning|eod|早盘|早间|日终|wrap)", "tmtb_wrap"),
        (r"(外资)?交易台|trading\s*desk", "trading_desk"),
        (r"flow\s*show|资金流向|bull\s*&\s*bear", "flow_show"),
        (r"周报|weekly", "weekly"),
    ]
    for pattern, doc_type in rules:
        if re.search(pattern, text or "", flags=re.IGNORECASE):
            return doc_type
    return None


def _compute_quality_score(content: str, metadata: Dict[str, Any]) -> float:
    text = content or ""
    length_score = min(len(text) / 4000.0, 1.0)
    header_hits = len(re.findall(r"^#{1,4}\s+", text, flags=re.MULTILINE))
    header_score = min(header_hits / 6.0, 1.0)
    table_score = 1.0 if re.search(r"^\|.+\|$", text, flags=re.MULTILINE) else 0.4
    doc_type_bonus = 0.1 if metadata.get("doc_type") in {"tmtb_wrap", "trading_desk", "flow_show", "weekly"} else 0.0
    fenced_lines = re.findall(r"^\s*```", text, flags=re.MULTILINE)
    malformed_penalty = 0.25 if "\ufffd" in text or len(fenced_lines) % 2 == 1 else 0.0
    score = (0.45 * length_score) + (0.25 * header_score) + (0.2 * table_score) + doc_type_bonus - malformed_penalty
    return round(max(0.0, min(1.0, score)), 3)


def _get_metadata_extractors():
    """Return (filename_extractor, content_extractor) functions.

    Tries to import from ingestion_financial first (for any user customizations),
    falls back to built-in implementations to avoid heavy module-level imports.
    """
    if os.getenv("PIPELINE_USE_INGESTION_FINANCIAL_EXTRACTORS", "").lower() not in ("1", "true", "yes"):
        return (
            _extract_metadata_from_filename_builtin,
            _extract_metadata_from_content_builtin,
        )
    try:
        from rag.ingestion_financial import (
            extract_metadata_from_content,
            extract_metadata_from_filename,
        )
        return extract_metadata_from_filename, extract_metadata_from_content
    except BaseException:
        # ingestion_financial may execute module-level ingestion bootstrap
        # and call SystemExit in cloud/container contexts. Fall back to safe
        # built-in extractors to keep streaming pipeline side-effect free.
        return (
            _extract_metadata_from_filename_builtin,
            _extract_metadata_from_content_builtin,
        )


def _compute_file_hash(file_path: Path) -> str:
    """Stable hash of file path + mtime for change detection."""
    stat = file_path.stat()
    key = f"{file_path.resolve()}|{stat.st_mtime_ns}"
    return hashlib.sha256(key.encode()).hexdigest()[:20]


def _save_dead_letters(items: List[PipelineItem]) -> None:
    """Persist failed items to JSON for manual inspection."""
    dead_file = Path(".pipeline_dead_letters.json")
    records = []
    for item in items:
        records.append({
            "file_hash": item.file_hash,
            "source_path": item.source_path,
            "stage": item.stage,
            "attempt": item.attempt,
            "error": item.error,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })
    try:
        existing = json.loads(dead_file.read_text()) if dead_file.exists() else []
        existing.extend(records)
        dead_file.write_text(json.dumps(existing, indent=2, ensure_ascii=False))
    except Exception as e:
        logger.error("Failed to save dead letters: %s", e)
