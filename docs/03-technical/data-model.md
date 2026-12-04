# Data Model and Data Dictionary

## Current (v0.1 scaffold): `scripts/schema.sql` (on the `dev-claude` branch)
Two tables, `restaurants` and `menu_items`; HNSW index on `menu_items.embedding vector(384)`. `is_fake` marks development data that must never ship.

## Target (production)
```
restaurants(id, name, name_te, area, address, lat, lng, place_id*, phone, cuisines[], price_band, hours JSONB,
            status[draft|live|hidden], source, licence, verified_at, created_at, updated_at)
menu_items(id, restaurant_id→restaurants, name, name_te, description, price_inr, is_veg, diet_tags[],
           spice_level, course, is_available, tags[], embedding vector(dim), embedding_model, source, licence,
           verified_at, updated_at)
users(id, phone_hash, created_at)                       owners(id, user_id, restaurant_id, verified_at, role)
conversations(id, user_id?, channel, started_at)        messages(id, conversation_id, role, content_scrubbed, created_at)
change_requests(id, restaurant_id, actor_id, ops JSONB, status, token_hash, expires_at, created_at, applied_at)
audit_log(id, actor_id, action, entity, entity_id, before JSONB, after JSONB, at)   -- append-only
reports(id, item_id, reason, note, status, created_at)
consent_records(id, subject_id, purpose, version, granted_at, withdrawn_at)
erasure_requests(id, subject_id, requested_at, completed_at)
```
\* `place_id` is the only Google Places value stored.

## Indexes
HNSW (cosine) on embeddings with `hnsw.iterative_scan` for filtered search · GIN pg_trgm and full-text on names/descriptions · B-tree on lower(area), price_inr, is_veg, is_available · optional PostGIS for distance.

## Rules
- Embedding dimension equals the chosen model's; changing the model means re-embedding (store `embedding_model`).
- Every row carries `source` and `licence`.
- Unknown diet is `NULL`/untagged, never assumed veg.
- Migrations via Alembic, expand/contract.
