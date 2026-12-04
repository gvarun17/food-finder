# Integration Specifications

## Anthropic API (Claude)
Tool use with prompt caching. Model id from `CLAUDE_MODEL` (default `claude-sonnet-5-5`). Timeouts and retries with jitter; per-user daily token budget; log tokens/cost per request. Key in Secrets Manager.

## Embedding model
Self-hosted multilingual model chosen by bake-off (MiniLM baseline, multilingual-E5, BGE-M3). Interface: `embed(texts: list[str]) -> list[vector]`. Dimension configured via `EMBEDDING_DIM`.

## WhatsApp Cloud API (phase 2)
- Inbound: webhook `POST /webhooks/whatsapp`; verify `X-Hub-Signature-256` (constant-time); return 200 within 1 s; enqueue to SQS; dedupe by message id.
- Outbound: send via Graph API; retry with backoff; use templates outside the 24 h service window.
- Cost: from Oct 1, 2026 replies are charged per delivered message even inside the window. One message per answer.
- Opt-in required; honor STOP.

## Google Places
Store `place_id` only. Fetch names, hours, phones live under Google's terms if ever used, never persist them.

## OpenStreetMap
ODbL. Legal review before merging with the main database (share-alike risk).

## AWS
See [infrastructure](infrastructure-deployment.md).
