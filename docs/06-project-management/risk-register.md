# Risk Register and Open Decisions

| ID | Risk | L | I | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Menu data stays thin (slow surveying/onboarding) | H | H | One neighborhood first; measure effort; easy owner updates | Varun |
| R2 | Stale menus erode trust | H | H | Freshness labels, weekly nudges, rank demotion, report button | Varun |
| R3 | Wrong diet/allergy info harms a user | L | Severe | Diet hard filter; unknown stays unknown; review of diet tags; disclaimers | Varun |
| R4 | Telugu/Hindi quality below expectation | M | M | Bake-off; per-language gates | Varun |
| R5 | LLM/WhatsApp costs exceed revenue | M | H | Grounded short answers, caching, budgets/alerts, web default | Varun |
| R6 | Licence or platform-term violation | M | H | Licensed data only; legal review; [licence register](../04-security-compliance/legal-terms-licence-register.md) | Varun |
| R7 | Owner sabotage/fraud | M | H | Verification, RLS, audit, undo, anomaly limits | Varun |
| R8 | Single-person operations burden | H | M | Managed services, automation, runbooks, modest SLOs | Varun |
| R9 | DPDP regulatory change | M | M | Privacy by design; counsel review | Varun |

## Open decisions
- [ ] Launch neighborhoods and surveyor model (own team, freelancers, students)
- [ ] Web-first or WhatsApp-first for diners
- [ ] Launch languages: English only, or English + Telugu + Hindi
- [ ] Embedding hosting: self-hosted or hosted API
- [ ] Legal entity; author of terms/privacy; counsel for DPDP, OSM, Google
- [ ] Monthly budget ceilings for LLM, WhatsApp, AWS (set alert thresholds)
- [ ] May OSM data be merged under its licence?
- [ ] Monetization sequence and timing
