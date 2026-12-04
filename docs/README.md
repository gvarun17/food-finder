# Hyderabad Food Finder: Documentation

Everything a team writes before and while building the app, organized by the question each answers. **Status** shows what is real content vs. what needs your input.

| Folder | Answers | Docs | Status |
|---|---|---|---|
| [01-product](01-product) | Why and what | [vision](01-product/vision.md), [PRD](01-product/prd.md), [user stories](01-product/user-stories.md), [competitor analysis](01-product/competitor-analysis.md), [roadmap/MVP](01-product/roadmap-mvp.md), [phases 0 to 3](01-product/phases/README.md) | Written; competitor analysis is a skeleton needing research |
| [02-design](02-design) | How it looks and feels | [research & personas](02-design/user-research-personas.md), [flows & wireframes](02-design/user-flows-wireframes.md), [design system](02-design/design-system.md), [content guide](02-design/content-guide.md) | Starter versions; mockups to be produced in a design tool |
| [03-technical](03-technical) | How it is built | [SRS](03-technical/srs.md), [architecture](03-technical/architecture-hld.md), [component design](03-technical/component-design-lld.md), [ADRs](03-technical/adr/README.md), [data model](03-technical/data-model.md), [OpenAPI](03-technical/api-spec/openapi.yaml), [integrations](03-technical/integration-specs.md), [infrastructure](03-technical/infrastructure-deployment.md), [spikes](03-technical/technical-spikes.md), [diagrams](03-technical/diagrams) | Written; spike results pending |
| [04-security-compliance](04-security-compliance) | How it is protected and legal | [threat model](04-security-compliance/threat-model.md), [privacy/DPDP](04-security-compliance/privacy-dpdp.md), [terms & licence register](04-security-compliance/legal-terms-licence-register.md), [restaurant permission note](04-security-compliance/permission-note.md), [accessibility](04-security-compliance/accessibility.md) | Engineering drafts; **needs counsel review** |
| [05-quality](05-quality) | How quality is proven | [test strategy](05-quality/test-strategy.md), [evaluation plan](05-quality/evaluation-plan.md), [load test plan](05-quality/performance-load-test-plan.md), [definition of done](05-quality/definition-of-done.md) | Written; thresholds set after Phase 0 baseline |
| [06-project-management](06-project-management) | How work is run | [plan](06-project-management/project-plan.md), [risks & open decisions](06-project-management/risk-register.md), [RACI](06-project-management/raci-roles.md), [budget model](06-project-management/budget-cost-model.md), [backlog](06-project-management/backlog.md) | Written; budget needs real prices |
| [07-operations](07-operations) | How it is shipped and run | [CI/CD & branching](07-operations/cicd-branching.md), [release & rollback](07-operations/release-rollback.md), [observability/SLOs](07-operations/observability-slo.md), [incident response](07-operations/incident-response.md), [DR](07-operations/disaster-recovery.md), [support handoff](07-operations/support-handoff.md), [runbooks](07-operations/runbooks) | Written; drills pending |
| [08-user-and-developer-docs](08-user-and-developer-docs) | How people use and maintain it | [developer onboarding](08-user-and-developer-docs/developer-onboarding.md), [API docs](08-user-and-developer-docs/api-docs.md), [user guide](08-user-and-developer-docs/user-guide.md), [changelog](08-user-and-developer-docs/CHANGELOG.md), [release notes template](08-user-and-developer-docs/release-notes-template.md) | Written |

## Reading order
Vision → PRD → Architecture → ADRs → Definition of Done.

## External copies
Longer narrative versions live in Claude Docs: Product Requirements v0.1, Technical Design v0.1 (both contain outdated Google Places and WhatsApp claims, superseded by the ADRs here) and Production Architecture v1.0 (https://claude.ai/artifact/JE6FPcExnF3eLbba23TSXp).

## Conventions
Targets are planning values until measured. Decisions go in ADRs (never rewritten, only superseded). Update the status column when a doc matures.
