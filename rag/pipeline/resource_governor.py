"""
Pipeline Resource Governor

Manages CPU, memory, and concurrency limits for the streaming ingestion pipeline.
Provides:
- ProcessPoolExecutor for CPU-bound chunking
- ThreadPoolExecutor for I/O-bound embedding/storage
- asyncio.Semaphore for LLM and embedding API rate limiting
- psutil-based memory circuit breaker with backpressure event

Feature flag: STREAMING_PIPELINE_V3
"""
from __future__ import annotations

import asyncio
import logging
import os
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass, field

import psutil

logger = logging.getLogger(__name__)


@dataclass
class GovernorConfig:
    """All tunables for ResourceGovernor, loaded from env vars with sane defaults."""

    process_pool_workers: int = int(os.getenv("PIPELINE_PROCESS_WORKERS", "2"))
    thread_pool_workers: int = int(os.getenv("PIPELINE_THREAD_WORKERS", "4"))
    llm_concurrency: int = int(os.getenv("PIPELINE_LLM_CONCURRENCY", "5"))
    embed_concurrency: int = int(os.getenv("PIPELINE_EMBED_CONCURRENCY", "1"))
    max_rss_mb: int = int(os.getenv("PIPELINE_MAX_RSS_MB", "4096"))
    memory_check_interval: float = float(
        os.getenv("PIPELINE_MEMORY_CHECK_INTERVAL", "5.0")
    )
    # Queue sizes for backpressure
    q_file_scan: int = int(os.getenv("PIPELINE_Q_FILE_SCAN", "50"))
    q_metadata: int = int(os.getenv("PIPELINE_Q_METADATA", "100"))
    q_chunking: int = int(os.getenv("PIPELINE_Q_CHUNKING", "200"))
    q_embedding: int = int(os.getenv("PIPELINE_Q_EMBEDDING", "100"))
    q_store: int = int(os.getenv("PIPELINE_Q_STORE", "50"))
    # Batch sizes
    batch_metadata: int = int(os.getenv("PIPELINE_BATCH_METADATA", "10"))
    batch_embed: int = int(os.getenv("PIPELINE_BATCH_EMBED", "32"))
    batch_store: int = int(os.getenv("PIPELINE_BATCH_STORE", "50"))
    batch_graph: int = int(os.getenv("PIPELINE_BATCH_GRAPH", "20"))
    # Batch timeout (seconds): emit partial batch if this time elapses
    batch_timeout: float = float(os.getenv("PIPELINE_BATCH_TIMEOUT", "2.0"))


class ResourceGovernor:
    """Central resource manager for the streaming pipeline."""

    def __init__(self, config: GovernorConfig | None = None):
        self.config = config or GovernorConfig()

        # Executors
        try:
            self.process_pool = ProcessPoolExecutor(
                max_workers=self.config.process_pool_workers
            )
            self._process_pool_fallback = False
        except (PermissionError, OSError) as exc:
            logger.warning(
                "ProcessPoolExecutor unavailable (%s). Falling back to ThreadPoolExecutor for CPU tasks.",
                exc,
            )
            self.process_pool = ThreadPoolExecutor(
                max_workers=self.config.process_pool_workers
            )
            self._process_pool_fallback = True
        self.thread_pool = ThreadPoolExecutor(
            max_workers=self.config.thread_pool_workers
        )

        # Semaphores (created lazily when event loop is available)
        self._llm_semaphore: asyncio.Semaphore | None = None
        self._embed_semaphore: asyncio.Semaphore | None = None

        # Backpressure event: when clear, producers should pause
        self._backpressure: asyncio.Event | None = None

        self._running = False
        self._monitor_task: asyncio.Task | None = None

        # Counters for observability
        self.pause_count = 0
        self.peak_rss_mb = 0.0

    # ── Lazy init (must be called inside event loop) ────────

    def init_async_primitives(self) -> None:
        """Create asyncio primitives. Call once inside the running event loop."""
        self._llm_semaphore = asyncio.Semaphore(self.config.llm_concurrency)
        self._embed_semaphore = asyncio.Semaphore(self.config.embed_concurrency)
        self._backpressure = asyncio.Event()
        self._backpressure.set()  # initially allow

    @property
    def llm_semaphore(self) -> asyncio.Semaphore:
        if self._llm_semaphore is None:
            raise RuntimeError("Call init_async_primitives() first")
        return self._llm_semaphore

    @property
    def embed_semaphore(self) -> asyncio.Semaphore:
        if self._embed_semaphore is None:
            raise RuntimeError("Call init_async_primitives() first")
        return self._embed_semaphore

    @property
    def backpressure(self) -> asyncio.Event:
        if self._backpressure is None:
            raise RuntimeError("Call init_async_primitives() first")
        return self._backpressure

    # ── Memory monitor ──────────────────────────────────────

    async def start_monitor(self) -> None:
        """Start the background memory monitoring loop."""
        self._running = True
        self._monitor_task = asyncio.create_task(self._monitor_loop())
        logger.info(
            "ResourceGovernor started: process_pool=%d, thread_pool=%d, "
            "llm_sem=%d, embed_sem=%d, max_rss=%dMB",
            self.config.process_pool_workers,
            self.config.thread_pool_workers,
            self.config.llm_concurrency,
            self.config.embed_concurrency,
            self.config.max_rss_mb,
        )

    async def stop_monitor(self) -> None:
        """Stop the background memory monitoring loop."""
        self._running = False
        if self._monitor_task:
            self._monitor_task.cancel()
            try:
                await self._monitor_task
            except asyncio.CancelledError:
                pass

    async def _monitor_loop(self) -> None:
        process = psutil.Process()
        while self._running:
            try:
                rss_mb = process.memory_info().rss / (1024 * 1024)
                self.peak_rss_mb = max(self.peak_rss_mb, rss_mb)

                if rss_mb > self.config.max_rss_mb:
                    if self._backpressure and self._backpressure.is_set():
                        self._backpressure.clear()
                        self.pause_count += 1
                        logger.warning(
                            "Memory pressure: %.0fMB > %dMB limit, "
                            "pausing producers (pause #%d)",
                            rss_mb,
                            self.config.max_rss_mb,
                            self.pause_count,
                        )
                else:
                    if self._backpressure and not self._backpressure.is_set():
                        self._backpressure.set()
                        logger.info(
                            "Memory recovered: %.0fMB < %dMB limit, resuming",
                            rss_mb,
                            self.config.max_rss_mb,
                        )
            except Exception as e:
                logger.debug("Memory monitor error: %s", e)

            await asyncio.sleep(self.config.memory_check_interval)

    # ── Cleanup ─────────────────────────────────────────────

    def shutdown(self) -> None:
        """Shutdown executors. Call after pipeline completes."""
        if self.process_pool:
            self.process_pool.shutdown(wait=False)
        self.thread_pool.shutdown(wait=False)
        logger.info(
            "ResourceGovernor shutdown. peak_rss=%.0fMB, pauses=%d",
            self.peak_rss_mb,
            self.pause_count,
        )
