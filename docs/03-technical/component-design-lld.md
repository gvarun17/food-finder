# Component Design (Low-Level)

> Code paths below refer to the [`dev-claude`](https://github.com/gvarun17/food-finder/tree/dev-claude) branch.

Per-component detail (tools, interfaces, failure handling, targets) lives in the Claude Doc v1.0 linked from [architecture-hld.md](architecture-hld.md). This file is the in-repo contract for each component: what it owns, its interfaces, and where its code lives.

| ID | Owns | Inputs → Outputs | Failure handling | Code (current / planned) |
|---|---|---|---|---|
| C1 | Source intake, licence tags | Submissions → staged files | Reject unlicensed rows | planned `ingest/sources/` |
| C2 | Parse → upsert | Raw files → DB rows + embeddings | Retry, then DLQ; idempotent upsert by source key | `scripts/seed.py` (dev), planned `ingest/` |
| C3 | Schema, indexes, backups | SQL | Multi-AZ failover, PITR | `scripts/schema.sql`, planned `migrations/` |
| C4 | Filters, vector + lexical, fusion, rerank | Filters + text → ranked items | Relax soft filters on zero rows, never diet | `app/search.py` |
| C5 | Tool loop, validator, renderer | Message → grounded answer | Fallback template cards | `app/llm.py` |
| C6 | HTTP API, auth, limits | Requests → responses/SSE | Timeouts, circuit breaker | `app/main.py` |
| C7 | Web UI | User input → streamed cards | Reconnect, graceful errors | planned `web/` |
| C8 | WhatsApp I/O | Webhook → queue → reply | Dedupe by message id, DLQ | planned |
| C9 | Identity, change requests, admin | Owner intents → audited writes | Token expiry, undo | planned |
| C10 | AWS resources | Terraform | Multi-AZ, autoscaling | planned `infra/` |
| C11 | Pipelines | Commits → deploys | Auto rollback | planned `.github/workflows/` |
| C12 | Telemetry | Spans/metrics/logs | Scrub PII | planned |
| C13 | Controls | Policies | n/a | cross-cutting |
| C14 | Evaluation | Golden sets → gate results | Block release | `scripts/run_eval.py`, `eval/` |

## Interface contracts (essential)
**Search tool** (C4 ← C5): input `{query, diet?, max_price?, area?, cuisine?, open_now?}`; output list of `{item_id, restaurant_id, name, price_inr, is_veg, area, verified_at}`.
**Model output** (C5): `{answer_intro, picks:[{item_id, reason}]}` only. Anything else is rejected.
**Change request** (C9): `{id, restaurant_id, actor, ops[], status: proposed|confirmed|applied|undone|rejected, token_hash, expires_at}`.
