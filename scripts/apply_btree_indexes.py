"""
Migration script: Apply B-tree indexes on JSONB metadata fields.

Creates indexes on cmetadata fields in langchain_pg_embedding for:
- Fast parent/child lookups (parent_content_hash, chunk_type)
- Content hash dedup cache (content_hash)
- Source and doc_id filtering (source, doc_id)
- Pipeline version segregation (pipeline_version)

Uses CREATE INDEX CONCURRENTLY to avoid locking the table.
Safe to run multiple times (IF NOT EXISTS).

Usage:
    python scripts/apply_btree_indexes.py
"""
import os
import sys
import logging
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

INDEXES = [
    # Single-field indexes
    (
        "idx_cmetadata_doc_id",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_doc_id "
        "ON langchain_pg_embedding ((cmetadata->>'doc_id'))",
    ),
    (
        "idx_cmetadata_source",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_source "
        "ON langchain_pg_embedding ((cmetadata->>'source'))",
    ),
    (
        "idx_cmetadata_parent_hash",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_parent_hash "
        "ON langchain_pg_embedding ((cmetadata->>'parent_content_hash'))",
    ),
    (
        "idx_cmetadata_chunk_type",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_chunk_type "
        "ON langchain_pg_embedding ((cmetadata->>'chunk_type'))",
    ),
    (
        "idx_cmetadata_content_hash",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_content_hash "
        "ON langchain_pg_embedding ((cmetadata->>'content_hash'))",
    ),
    (
        "idx_cmetadata_pipeline_version",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_pipeline_version "
        "ON langchain_pg_embedding ((cmetadata->>'pipeline_version'))",
    ),
    # Composite index for parent-document retrieval pattern:
    # WHERE parent_content_hash = :hash AND chunk_type = 'summary'
    (
        "idx_cmetadata_parent_type",
        "CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_cmetadata_parent_type "
        "ON langchain_pg_embedding ("
        "(cmetadata->>'parent_content_hash'), "
        "(cmetadata->>'chunk_type'))",
    ),
]


def apply_indexes():
    """Apply all B-tree indexes. Requires AUTOCOMMIT for CONCURRENTLY."""
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        logger.error("DATABASE_URL not set")
        sys.exit(1)

    # Fix postgres:// -> postgresql:// for SQLAlchemy 2.0+
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    from sqlalchemy import create_engine, text

    engine = create_engine(database_url)

    # CONCURRENTLY requires AUTOCOMMIT isolation
    with engine.connect().execution_options(
        isolation_level="AUTOCOMMIT"
    ) as conn:
        for name, sql in INDEXES:
            try:
                logger.info(f"Creating index: {name}")
                conn.execute(text(sql))
                logger.info(f"  ✅ {name} created (or already exists)")
            except Exception as e:
                logger.warning(f"  ⚠️  {name} failed: {e}")

    logger.info(f"Done. {len(INDEXES)} indexes processed.")


if __name__ == "__main__":
    apply_indexes()
