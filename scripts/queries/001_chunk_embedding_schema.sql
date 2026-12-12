-- PR-0 / Phase 0
-- Freeze chunk + embedding metadata contract and setup rollback checkpoints.
-- Safe to run multiple times.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS rag_pipeline_contracts (
    contract_name TEXT PRIMARY KEY,
    contract_version TEXT NOT NULL,
    fields JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

INSERT INTO rag_pipeline_contracts (contract_name, contract_version, fields)
VALUES (
    'chunk_embedding_v2',
    'v2',
    jsonb_build_object(
        'required_chunk_fields', jsonb_build_array(
            'doc_id', 'chunk_id', 'chunk_type', 'section_path', 'content_hash', 'pipeline_version'
        ),
        'required_embedding_fields', jsonb_build_array(
            'content_hash', 'embedding_mode', 'embedding_model', 'embedding_dim', 'embedding_profile', 'pipeline_version'
        ),
        'chunk_type_values', jsonb_build_array('parent', 'child', 'summary', 'leaf'),
        'embedding_mode_values', jsonb_build_array('passage', 'query'),
        'embedding_profile_values', jsonb_build_array('full', 'compact')
    )
)
ON CONFLICT (contract_name) DO NOTHING;

CREATE TABLE IF NOT EXISTS rag_chunk_embedding_backfill_audit (
    id BIGSERIAL PRIMARY KEY,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    rows_touched BIGINT NOT NULL DEFAULT 0,
    notes TEXT
);

-- Checkpoint view for normalized metadata inspection
CREATE OR REPLACE VIEW rag_chunk_embedding_contract_view AS
SELECT
    id,
    collection_id,
    cmetadata->>'doc_id' AS doc_id,
    cmetadata->>'parent_doc_id' AS parent_doc_id,
    cmetadata->>'chunk_id' AS chunk_id,
    cmetadata->>'chunk_type' AS chunk_type,
    cmetadata->>'section_path' AS section_path,
    cmetadata->>'content_hash' AS content_hash,
    cmetadata->>'embedding_model' AS embedding_model,
    cmetadata->>'embedding_dim' AS embedding_dim,
    cmetadata->>'embedding_profile' AS embedding_profile,
    cmetadata->>'pipeline_version' AS pipeline_version
FROM langchain_pg_embedding;

-- Optional: keep as NOT VALID to avoid breaking legacy rows immediately.
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM pg_constraint
        WHERE conname = 'chk_lcpg_cmetadata_is_object'
    ) THEN
        ALTER TABLE langchain_pg_embedding
        ADD CONSTRAINT chk_lcpg_cmetadata_is_object
        CHECK (cmetadata IS NULL OR jsonb_typeof(cmetadata) = 'object') NOT VALID;
    END IF;
END $$;
