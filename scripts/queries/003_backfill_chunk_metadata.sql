-- PR-0 / Phase 0
-- Backfill legacy rows to meet chunk/embedding metadata contract.
-- Idempotent: existing keys are preserved.

WITH prepared AS (
    SELECT
        id,
        COALESCE(cmetadata, '{}'::jsonb) AS meta,
        COALESCE(document, '') AS doc_text
    FROM langchain_pg_embedding
),
candidates AS (
    SELECT
        id,
        meta,
        COALESCE(
            NULLIF(meta->>'doc_id', ''),
            NULLIF(meta->>'source_path', ''),
            NULLIF(meta->>'source', ''),
            'doc_' || encode(digest(doc_text, 'sha256'), 'hex')
        ) AS doc_id_v,
        COALESCE(
            NULLIF(meta->>'content_hash', ''),
            encode(digest(doc_text, 'sha256'), 'hex')
        ) AS content_hash_v,
        COALESCE(NULLIF(meta->>'chunk_type', ''), 'leaf') AS chunk_type_v,
        COALESCE(NULLIF(meta->>'section_path', ''), 'root') AS section_path_v,
        COALESCE(NULLIF(meta->>'chunk_index', ''), '0') AS chunk_index_v,
        COALESCE(NULLIF(meta->>'pipeline_version', ''), 'v1_backfill') AS pipeline_version_v
    FROM prepared
),
assembled AS (
    SELECT
        id,
        jsonb_strip_nulls(
            meta || jsonb_build_object(
                'doc_id', doc_id_v,
                'content_hash', content_hash_v,
                'chunk_type', chunk_type_v,
                'section_path', section_path_v,
                'chunk_index', chunk_index_v,
                'chunk_id', COALESCE(
                    NULLIF(meta->>'chunk_id', ''),
                    encode(
                        digest(
                            doc_id_v || '|' || content_hash_v || '|' || section_path_v || '|' || chunk_index_v,
                            'sha256'
                        ),
                        'hex'
                    )
                ),
                'parent_doc_id', COALESCE(
                    NULLIF(meta->>'parent_doc_id', ''),
                    CASE
                        WHEN chunk_type_v IN ('child', 'summary') THEN doc_id_v
                        ELSE NULL
                    END
                ),
                'pipeline_version', pipeline_version_v
            )
        ) AS new_meta
    FROM candidates
)
UPDATE langchain_pg_embedding e
SET cmetadata = a.new_meta
FROM assembled a
WHERE e.id = a.id
  AND e.cmetadata IS DISTINCT FROM a.new_meta;

-- Optional quick check:
-- SELECT COUNT(*) FROM langchain_pg_embedding
-- WHERE cmetadata->>'doc_id' IS NULL
--    OR cmetadata->>'chunk_id' IS NULL
--    OR cmetadata->>'chunk_type' IS NULL
--    OR cmetadata->>'content_hash' IS NULL;
