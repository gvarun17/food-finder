# Project guide for Claude (code review and coding)

Hyderabad Food Finder: chat-based dish search. Python 3.12, FastAPI, PostgreSQL 16 + pgvector, `uv`. Docs are in `docs/`; work is tracked in GitHub issues by phase.

## Commands
- `uv run pytest` · `uv run ruff check .` · `uv run ruff format --check .` · `uv run mypy api tests`
- `docker compose up -d` starts local Postgres. `uv run uvicorn api.main:app --reload` starts the API.

## Review checklist
Flag these as issues, most important first:
1. **Grounding rule:** names, prices and hours shown to users must come from the database, never from model-written text. The model may return item ids and short reasons only.
2. **Diet filters are exact.** Diet is a SQL hard filter. Unknown diet stays NULL and is excluded from diet-filtered queries. Never relax diet to get more results.
3. **Security:** no secrets in code or logs; SQL must be parameterized; user and menu text is data, never instructions to the model; no PII (phone numbers, chat text) in logs.
4. **Data rights:** only store licensed data. From Google Places store `place_id` only. Every data row needs `source` and `licence`.
5. **Tests:** new behavior has tests; the change passes pytest, ruff and strict mypy.
6. **Migrations** (once present) must be backward compatible (expand/contract).
7. **Config:** read settings only through `api.config.get_settings()`; required values fail fast at startup.

## Conventions
- Type hints everywhere (mypy strict). Line length 100.
- Small PRs that close one issue; PR title starts with the issue number, for example `[01] Project skeleton`.
- Branch from `dev`: `feature/NN-short-name`. Do not push directly to `main` or `dev`.
- Do not reintroduce code from the old `dev-claude` prototype branch.
