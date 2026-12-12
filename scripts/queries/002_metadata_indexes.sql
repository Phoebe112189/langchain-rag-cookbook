-- PR-0 / Phase 0
-- Metadata expression indexes for scalar filtering on langchain_pg_embedding.
-- IMPORTANT:
--   1) Run outside an explicit transaction block.
--   2) Uses CONCURRENTLY to avoid long write locks.

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_doc_id
ON langchain_pg_embedding ((cmetadata->>'doc_id'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_source
ON langchain_pg_embedding ((cmetadata->>'source'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_parent_doc_id
ON langchain_pg_embedding ((cmetadata->>'parent_doc_id'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_chunk_type
ON langchain_pg_embedding ((cmetadata->>'chunk_type'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_knowledge_depth
ON langchain_pg_embedding ((cmetadata->>'knowledge_depth'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_content_hash
ON langchain_pg_embedding ((cmetadata->>'content_hash'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_parent_content_hash
ON langchain_pg_embedding ((cmetadata->>'parent_content_hash'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_source_doc
ON langchain_pg_embedding ((cmetadata->>'source'), (cmetadata->>'doc_id'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_parent_type
ON langchain_pg_embedding ((cmetadata->>'parent_doc_id'), (cmetadata->>'chunk_type'));

CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_lcpg_update_time
ON langchain_pg_embedding (
    (
        CASE
            WHEN (cmetadata->>'update_time') ~ '^[0-9]+$'
                THEN (cmetadata->>'update_time')::BIGINT
            ELSE NULL
        END
    )
);
