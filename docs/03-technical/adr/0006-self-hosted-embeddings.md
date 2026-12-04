# ADR 0006: Self-hosted multilingual embeddings chosen by bake-off
**Status:** Accepted
**Context:** Anthropic offers no embedding model; queries are EN/Telugu/Hindi/Hinglish.
**Decision:** Self-host an open multilingual model; choose among MiniLM (baseline), multilingual-E5 and BGE-M3 using the golden set.
**Consequences:** Control over cost and data; must host and monitor the service; changing model requires re-embedding.
