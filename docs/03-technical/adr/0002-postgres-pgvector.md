# ADR 0002: PostgreSQL + pgvector as the single store
**Status:** Accepted
**Context:** Need relational filters, vector search and text search over a modest corpus.
**Decision:** PostgreSQL 16 on RDS with pgvector 0.8 (HNSW, iterative scans) and pg_trgm. One store, SQL hard filters.
**Alternatives:** Dedicated vector DB or search engine (more moving parts, filters split across systems).
**Consequences:** Simple ops and transactions. Revisit a search engine if corpus or QPS outgrows Postgres.
