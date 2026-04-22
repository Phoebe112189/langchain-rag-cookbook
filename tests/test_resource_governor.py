"""Tests for ResourceGovernor — CPU/memory governance."""
import asyncio

import pytest

from rag.pipeline.resource_governor import GovernorConfig, ResourceGovernor


@pytest.fixture()
def governor():
    config = GovernorConfig(
        process_pool_workers=1,
        thread_pool_workers=2,
        llm_concurrency=2,
        embed_concurrency=1,
        max_rss_mb=99999,  # high enough to never trigger
        memory_check_interval=0.1,
    )
    g = ResourceGovernor(config)
    return g


class TestGovernorInit:
    def test_config_defaults(self):
        config = GovernorConfig()
        assert config.process_pool_workers >= 1
        assert config.thread_pool_workers >= 1
        assert config.max_rss_mb > 0

    def test_async_primitives_require_init(self, governor: ResourceGovernor):
        with pytest.raises(RuntimeError, match="init_async_primitives"):
            _ = governor.llm_semaphore


class TestAsyncPrimitives:
    def test_semaphores_created(self, governor: ResourceGovernor):
        async def _test():
            governor.init_async_primitives()
            assert isinstance(governor.llm_semaphore, asyncio.Semaphore)
            assert isinstance(governor.embed_semaphore, asyncio.Semaphore)
            assert governor.backpressure.is_set()

        asyncio.run(_test())

    def test_llm_semaphore_limits_concurrency(self, governor: ResourceGovernor):
        async def _test():
            governor.init_async_primitives()
            acquired = 0

            async def acquire():
                nonlocal acquired
                async with governor.llm_semaphore:
                    acquired += 1
                    await asyncio.sleep(0.05)

            tasks = [asyncio.create_task(acquire()) for _ in range(3)]
            await asyncio.sleep(0.01)
            assert acquired <= 2
            await asyncio.gather(*tasks)
            assert acquired == 3

        asyncio.run(_test())


class TestMemoryMonitor:
    def test_monitor_starts_and_stops(self, governor: ResourceGovernor):
        async def _test():
            governor.init_async_primitives()
            await governor.start_monitor()
            await asyncio.sleep(0.2)
            assert governor.peak_rss_mb > 0
            await governor.stop_monitor()

        asyncio.run(_test())


class TestShutdown:
    def test_shutdown_executors(self, governor: ResourceGovernor):
        governor.shutdown()
