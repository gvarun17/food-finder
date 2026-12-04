# Developer Onboarding

See the root `README.md` for setup. Quick start:
1. `docker compose up -d` (pgvector/pgvector:pg16)
2. `cp .env.example .env`, set `ANTHROPIC_API_KEY`
3. `uv sync` (or pip install from `pyproject.toml`)
4. `python scripts/init_db.py && python scripts/seed.py`
5. `python scripts/run_eval.py` then `python chat.py -v`

Read in this order: [vision](../01-product/vision.md) → [PRD](../01-product/prd.md) → [architecture](../03-technical/architecture-hld.md) → [ADRs](../03-technical/adr/README.md) → [definition of done](../05-quality/definition-of-done.md).
Branching and PRs: [CI/CD and branching](../07-operations/cicd-branching.md).
