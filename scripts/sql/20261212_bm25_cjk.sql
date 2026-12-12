-- 中文 BM25 词元列与索引（配合 scripts/build_bm25_tokens.py 使用）
ALTER TABLE langchain_pg_embedding ADD COLUMN IF NOT EXISTS bm25_text text;

ALTER TABLE langchain_pg_embedding ADD COLUMN IF NOT EXISTS bm25_tsv tsvector
    GENERATED ALWAYS AS (to_tsvector('simple', coalesce(bm25_text, ''))) STORED;

CREATE INDEX IF NOT EXISTS ix_bm25_tsv ON langchain_pg_embedding USING gin (bm25_tsv);
