"""Tests for CheckpointStore — SQLite-based pipeline checkpoint."""
import os
import tempfile

import pytest

from rag.pipeline.checkpoint_store import STAGES_ORDER, CheckpointStore


@pytest.fixture()
def store(tmp_path):
    db_path = str(tmp_path / "test_checkpoint.db")
    s = CheckpointStore(db_path)
    yield s
    s.close()


class TestCheckpointCRUD:
    def test_mark_and_query_completed(self, store: CheckpointStore):
        store.mark_completed("hash_a", "file_scan")
        assert store.is_completed("hash_a", "file_scan")
        assert not store.is_completed("hash_a", "metadata")
        assert not store.is_completed("hash_b", "file_scan")

    def test_mark_failed(self, store: CheckpointStore):
        store.mark_failed("hash_a", "embedding", "API timeout")
        assert not store.is_completed("hash_a", "embedding")

    def test_mark_completed_overwrites_failed(self, store: CheckpointStore):
        store.mark_failed("hash_a", "chunking", "OOM")
        assert not store.is_completed("hash_a", "chunking")
        store.mark_completed("hash_a", "chunking", chunk_count=42)
        assert store.is_completed("hash_a", "chunking")

    def test_idempotent_mark_completed(self, store: CheckpointStore):
        store.mark_completed("hash_a", "store", chunk_count=10)
        store.mark_completed("hash_a", "store", chunk_count=20)
        assert store.is_completed("hash_a", "store")


class TestResumeLogic:
    def test_resume_from_beginning(self, store: CheckpointStore):
        # No checkpoints → resume from first stage
        store.mark_failed("hash_a", "file_scan", "test")
        assert store.get_resume_stage("hash_a") == "file_scan"

    def test_resume_from_middle(self, store: CheckpointStore):
        store.mark_completed("hash_a", "file_scan")
        store.mark_completed("hash_a", "metadata")
        assert store.get_resume_stage("hash_a") == "chunking"

    def test_all_completed_returns_none(self, store: CheckpointStore):
        for stage in STAGES_ORDER:
            store.mark_completed("hash_a", stage)
        assert store.get_resume_stage("hash_a") is None


class TestRunManagement:
    def test_start_and_finish_run(self, store: CheckpointStore):
        run_id = store.start_run(total_files=5)
        assert len(run_id) == 12
        store.finish_run(run_id, '{"files": 5}')

    def test_get_stats(self, store: CheckpointStore):
        store.mark_completed("h1", "file_scan")
        store.mark_completed("h1", "metadata")
        store.mark_failed("h2", "chunking", "error")
        stats = store.get_stats()
        assert stats.get("completed", 0) == 2
        assert stats.get("failed", 0) == 1
