# Product Requirements Document (PRD)

**Status:** v1.0 · **Supersedes:** PRD v0.1 (Claude Doc) · **Owner:** Varun
Related: [Vision](vision.md) · [User stories](user-stories.md) · [Roadmap](roadmap-mvp.md)

## 1. Goals
1. A diner finds a suitable dish in under 3 chat turns.
2. Answers are factually grounded: zero invented prices, dishes or restaurants.
3. Menu data stays fresh enough to trust.
4. (Phase 2) An owner updates a price in under 60 seconds by chat.

## 2. Non-goals (v1)
Delivery, ordering or payments; table booking; user reviews/ratings of our own; cities other than Hyderabad; native mobile apps; photos from third-party platforms.

## 3. Users
See [personas](../02-design/user-research-personas.md).

## 4. Functional requirements
| ID | Requirement | Priority | Phase |
|---|---|---|---|
| F1 | Chat input in English, Telugu, Hindi, Hinglish | Must | 1 |
| F2 | Extract filters from text: diet, budget, area, cuisine, open-now | Must | 1 |
| F3 | Hybrid search (SQL filters + vector + lexical) returning dishes grouped by restaurant | Must | 1 |
| F4 | Result cards: dish, price, restaurant, area, open/closed, last verified | Must | 1 |
| F5 | Follow-up refinement ("cheaper", "no onion") in same session | Must | 1 |
| F6 | "Report wrong info" on every card | Must | 1 |
| F7 | Restaurant detail page | Should | 1 |
| F8 | Consent notice and privacy policy | Must | 1 |
| F9 | Owner onboarding and verification | Must | 2 |
| F10 | Owner menu update by chat: propose, confirm, apply, undo | Must | 2 |
| F11 | WhatsApp channel (owners first, diners optional) | Should | 2 |
| F12 | Admin console: review queue, rollback, bans | Must | 2 |
| F13 | Owner analytics, promoted placement (labeled) | Could | 3 |

## 5. Non-functional requirements
Summarized here; full list in the [SRS](../03-technical/srs.md): grounding, latency, availability, security, privacy, accessibility, cost.

## 6. Success metrics
| Metric | Target (pilot) |
|---|---|
| Hard-filter violations | 0 |
| Ungrounded facts shown | 0 |
| recall@10 on golden set | ≥ 0.90 |
| Chat p95 time to first token | ≤ 2 s (planning target) |
| Menu freshness (verified in last 30 days) | ≥ 70% of listed restaurants |
| Chats resolved with a clicked result | tracked from day one; target set after pilot baseline |

## 7. Assumptions and open questions
Tracked in [risk register](../06-project-management/risk-register.md#open-decisions).
