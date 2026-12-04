# Project Plan and Milestones

Phases and exit criteria: [roadmap](../01-product/roadmap-mvp.md). Estimates assume 1–2 engineers; re-estimate after Phase 0 measurements.

| Milestone | Target | Depends on | Done when |
|---|---|---|---|
| M0 Project skeleton | Week 1 | Mac setup | Repo layout, tooling, local Postgres and `/healthz` working from a clean clone |
| M1 Real data baseline | Week 2 | Field capture | 30 real restaurants; effort per restaurant measured |
| M2 Eval baseline + embedding choice | Week 2 | M1 | Thresholds recorded in [evaluation plan](../05-quality/evaluation-plan.md) |
| M3 Platform alpha | Week 5 | M2 | Schema, search, grounded chat, API on staging |
| M4 Web client + infra | Week 7 | M3 | Web chat live on staging; CI/CD, observability |
| M5 Private pilot | Week 8 | M4 | Gates green; drills done; 7-day pilot |
| M6 Owners + WhatsApp | Week 14 | M5 | Owner updates in production behind review |
