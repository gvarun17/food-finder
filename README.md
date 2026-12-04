# Hyderabad Food Finder

Chat-based search for Hyderabad restaurants and dishes. A diner types what they want ("veg biryani under 300 near Madhapur") and gets specific dishes with price, hours and how recently the menu was verified.

**Status:** Phase 0 (prove the core). This repo currently contains the project skeleton only: an API with a health check, a local Postgres database, and tests. Search and chat are not built yet.

## Documentation
Project docs (product, design, technical, security, quality, operations) are in [`docs/`](docs/README.md). Work is tracked in GitHub issues; see the [phases](docs/01-product/phases/README.md). An earlier prototype on the `dev-claude` branch is kept for reference only and is not used.

## Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- [Git](https://git-scm.com/)
- [`uv`](https://docs.astral.sh/uv/): `brew install uv` (it installs Python 3.12 for you)

## Setup
```bash
git clone https://github.com/gvarun17/food-finder.git
cd food-finder
git checkout dev

cp .env.example .env          # then edit .env if needed (see Configuration)
docker compose up -d          # starts Postgres 16 + pgvector
uv sync                       # creates .venv and installs dependencies
```

Check the database is healthy:
```bash
docker compose ps             # the db service should show "healthy"
docker compose exec db psql -U foodfinder -c "select version();"
```

## Run the API
```bash
uv run uvicorn api.main:app --reload
```
In another terminal:
```bash
curl localhost:8000/healthz   # {"status":"ok"}
```
Interactive API docs: http://localhost:8000/docs

Stop the database with `docker compose down` (add `-v` to also delete its data).

## Test and lint
```bash
uv run pytest                 # tests
uv run ruff check .           # lint
uv run ruff format --check .  # formatting (use `uv run ruff format .` to fix)
uv run mypy api tests         # type checks (strict)
```

## Configuration
Settings are read from environment variables, or from a `.env` file in the repo root (ignored by Git). See `.env.example`.

| Variable | Purpose | Example |
|---|---|---|
| `DATABASE_URL` | Postgres connection string | `postgresql://foodfinder:foodfinder@localhost:5432/foodfinder` |
| `ANTHROPIC_API_KEY` | Claude API key (not used yet; needed once chat is built) | _empty for now_ |

The database user, password and name (`foodfinder`) are for local development only. Never reuse them anywhere else, and never commit `.env`.

## Project layout
| Folder / file | Purpose |
|---|---|
| `api/` | Backend service (FastAPI): `main.py` routes, `config.py` settings |
| `ingest/` | Data loading pipeline (empty for now) |
| `eval/` | Search-quality evaluation harness (empty for now) |
| `tests/` | Unit tests |
| `web/` | Website (later phase; placeholder) |
| `infra/` | Terraform / AWS (later phase; placeholder) |
| `docs/` | Product, design, technical and operations docs |
| `docker-compose.yml` | Local Postgres + pgvector |
| `pyproject.toml`, `uv.lock` | Python dependencies and tool settings |

## Troubleshooting
- **Port 5432 already in use:** stop any other local Postgres, or change the left side of `"5432:5432"` in `docker-compose.yml` (and the port in `DATABASE_URL`).
- **`docker compose` cannot connect:** open Docker Desktop and wait until it says it is running.
- **`uv: command not found`:** open a new terminal after installing, or run `brew install uv` again.
- **Port 8000 already in use:** run `uv run uvicorn api.main:app --reload --port 8001`.
