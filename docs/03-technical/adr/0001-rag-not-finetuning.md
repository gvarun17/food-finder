# ADR 0001: RAG over a structured database, not fine-tuning
**Status:** Accepted
**Context:** Menus and prices change daily; the product must show correct facts.
**Decision:** Retrieve from a live database at query time; the model never memorizes restaurant data.
**Alternatives:** Fine-tune an LLM on restaurant data (stale on day one, expensive to refresh, can hallucinate prices).
**Consequences:** Updates are instant; quality depends on retrieval and data; need evaluation of retrieval separately.
