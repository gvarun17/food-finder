# Developer Onboarding

The application is built from scratch in this repo; start with GitHub issue 1 (project skeleton). The README in the repo root will hold the exact setup steps once that issue is done.

Expected local setup (to be confirmed by issue 1):
1. `docker compose up -d` (pgvector/pgvector:pg16)
2. Copy `.env.example` to `.env`; set `ANTHROPIC_API_KEY`
3. Install dependencies with `uv`
4. Run migrations (`alembic upgrade head`)
5. Run tests and the eval harness; start the API and check `/healthz`

Read in this order: [vision](../01-product/vision.md) → [PRD](../01-product/prd.md) → [architecture](../03-technical/architecture-hld.md) → [ADRs](../03-technical/adr/README.md) → [definition of done](../05-quality/definition-of-done.md).
Branching and PRs: [CI/CD and branching](../07-operations/cicd-branching.md).
