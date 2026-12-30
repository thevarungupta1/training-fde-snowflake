CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS lab26_chunks (
 id text PRIMARY KEY, doc text, building text, asset text, page int,
 strategy text, body text, embedding vector(768),
 search tsvector GENERATED ALWAYS AS (to_tsvector('simple', body)) STORED
);
CREATE INDEX IF NOT EXISTS lab26_building ON lab26_chunks(building);
CREATE INDEX IF NOT EXISTS lab26_asset ON lab26_chunks(asset);
CREATE INDEX IF NOT EXISTS lab26_search ON lab26_chunks USING gin(search);
CREATE INDEX IF NOT EXISTS lab26_hnsw ON lab26_chunks USING hnsw(embedding vector_cosine_ops);
