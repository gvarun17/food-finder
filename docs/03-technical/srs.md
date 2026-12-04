# Software Requirements Specification (SRS)

**Status:** v1.0. Numbers marked *target* are planning values to confirm in the pilot.
Functional requirements: see [PRD §4](../01-product/prd.md). This file adds system-level and non-functional requirements.

## 1. Scope
Diner chat (web), data pipeline, admin tooling, and (phase 2) owner updates and WhatsApp. Single city (Hyderabad).

## 2. Functional (system level)
| ID | Requirement |
|---|---|
| SR-1 | The system SHALL answer a query using only rows returned by the search tool. |
| SR-2 | The system SHALL apply diet, price and area as SQL hard filters before ranking. |
| SR-3 | The system SHALL render names, prices and hours from the database, not model text. |
| SR-4 | If validation of a model answer fails twice, the system SHALL fall back to template cards. |
| SR-5 | Every write by an owner SHALL be proposed, confirmed, applied, audited and undoable. |
| SR-6 | Each data row SHALL record its source and licence. |

## 3. Non-functional
| Area | Requirement (target) |
|---|---|
| Grounding | 0 ungrounded facts; 0 hard-filter violations (release gates) |
| Retrieval quality | recall@10 ≥ 0.90 on golden set |
| Latency | chat time-to-first-token p95 ≤ 2 s; search stage p95 ≤ 300 ms |
| Availability | 99.5% monthly for chat API |
| Scalability | Pilot: tens of concurrent chats; design to 10× without redesign |
| Data freshness | ≥ 70% of listed restaurants verified within 30 days |
| Security | See [threat model](../04-security-compliance/threat-model.md) |
| Privacy | DPDP-aligned consent, retention, erasure; see [privacy](../04-security-compliance/privacy-dpdp.md) |
| Accessibility | WCAG 2.1 AA |
| Languages | EN, Telugu, Hindi, Hinglish queries; per-language quality gates |
| Cost | Per-chat LLM + infra cost tracked; budget alarms ([budget](../06-project-management/budget-cost-model.md)) |
| Recoverability | RPO ≤ 5 min (PITR), RTO ≤ 1 h (targets; see [DR](../07-operations/disaster-recovery.md)) |
| Observability | Traces, metrics, structured logs for every request |

## 4. Constraints
- Google Places: store `place_id` only. No scraping of delivery or listing platforms.
- WhatsApp replies are billed per delivered message from Oct 1, 2026: design for one message per answer.
- Anthropic offers no embedding model: use a self-hosted multilingual model chosen by bake-off.

## 5. Out of scope
Ordering, payments, delivery, reviews, other cities.
