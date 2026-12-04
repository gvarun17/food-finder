# Test Strategy and Test Plan

| Level | What | Tooling | When |
|---|---|---|---|
| Unit | Filters, validators, renderers, parsers | pytest | Every PR |
| Integration | Search against real Postgres+pgvector; API routes | pytest + Postgres service container | Every PR |
| Contract | API matches [openapi.yaml](../03-technical/api-spec/openapi.yaml) | schemathesis / openapi validator | Every PR |
| Retrieval eval | Hard filters, recall@10, MRR | `scripts/run_eval.py`, [eval/](https://github.com/gvarun17/food-finder/tree/dev-claude/eval) (on `dev-claude`) | Every PR (gate) |
| Grounding eval | Ids valid, no foreign prices/names | eval harness | Every PR (gate) |
| LLM answer eval | Quality via judge + human spot check | eval harness | Nightly / pre-release |
| E2E | Chat flow in browser | Playwright | Pre-release |
| Security | SAST, dependency, secrets, IaC, image scans; webhook signature tests | CI scanners | Every PR |
| Accessibility | axe + manual | CI + checklist | Pre-release |
| Performance | See [load test plan](performance-load-test-plan.md) | k6 | Pre-release |
| Resilience | Failover, restore, rollback drills | Runbooks | Before pilot, quarterly |

## Release criteria
All gates in [evaluation plan](evaluation-plan.md) green; no open Sev1/Sev2; Definition of Done met.
