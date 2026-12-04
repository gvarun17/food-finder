# Roadmap and MVP Scope

Detailed goals, deliverables and exit checks for each phase: [phases/](phases/README.md).

Durations are planning estimates for one to two engineers.

| Phase | Weeks | Scope | Exit criteria |
|---|---|---|---|
| 0 Prove the core | 1–2 | Set up the project from scratch; 30 real restaurants in one neighborhood; 100-query eval set; embedding bake-off | Project skeleton runs (API health check, database, tests); retrieval gates green on real data; minutes per restaurant measured |
| 1 Pilot-ready platform | 3–8 | Production schema, hybrid search, grounded answers, API, web client, infra, CI/CD, observability, 100–300 restaurants | All eval gates green; restore and rollback drills done; privacy notice reviewed; 7-day private pilot |
| 2 Owners and WhatsApp | 9–14 | WhatsApp channel, identity, owner chat updates, admin console | Updates live in 60 s; zero unauthorized edits in testing; security review passed |
| 3 Scale and revenue | 15+ | New neighborhoods, owner analytics, labeled promotion | Freshness > 70% for two months; unit cost known; first paying restaurants |

## MVP = Phase 1 (diner web chat)
In: F1–F8. Out: owner chat, WhatsApp, payments, promotion.
