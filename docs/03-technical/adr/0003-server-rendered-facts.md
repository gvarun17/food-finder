# ADR 0003: Server renders facts; the model returns ids and reasons
**Status:** Accepted
**Context:** Wrong prices or invented dishes destroy trust.
**Decision:** Claude returns item ids and short reasons only. A validator rejects unknown ids, rupee amounts or names; the server renders names, prices and hours from the database. Fallback: template cards.
**Alternatives:** Free-text answers with post-hoc checking (leaky).
**Consequences:** Hallucinated facts are impossible by construction; answers are less free-form.
