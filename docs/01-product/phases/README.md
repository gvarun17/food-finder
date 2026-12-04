# Phases: what we achieve in each

Durations are planning estimates for one to two engineers. Each phase ends with a clear check; do not start the next phase until the check passes.

| Phase | Name | One-line goal | Weeks | You can say at the end | Issues |
|---|---|---|---|---|---|
| [0](phase-0-prove-the-core.md) | Prove the core | Learn whether the idea works: data effort, search quality, model choice | 1–2 | "We know it works, and what it costs to feed it data." | #1–#13 |
| [1](phase-1-pilot-platform.md) | Pilot-ready platform | A real, safe, measured diner chat on the web for a small group | 3–8 | "A small group of real diners can use it, and we can prove its answers are correct." | #14–#68 |
| [2](phase-2-owners-and-whatsapp.md) | Owners and WhatsApp | Restaurants keep their own menus fresh by chat | 9–14 | "Owners update prices in under a minute and diners see it." | Not created yet |
| [3](phase-3-scale-and-revenue.md) | Scale and revenue | More neighborhoods and the first revenue | 15+ | "It grows by itself and pays for itself." | Not created yet |

## How the phases connect
- Phase 0 produces facts (effort per restaurant, search scores, chosen model) that Phase 1 depends on.
- Phase 1 produces a trustworthy diner product and the platform (infrastructure, pipeline, monitoring) that Phase 2 builds on.
- Phase 2 produces fresh data at scale, which Phase 3 needs in order to grow.

## The rule that runs through every phase
Every fact shown to a diner (name, price, hours) comes from the database, never from the AI model's own words. Diet filters are exact. Unknown stays unknown. Every phase's checks protect this rule.

See also: [roadmap](../roadmap-mvp.md), [PRD](../prd.md), [risks](../../06-project-management/risk-register.md).
