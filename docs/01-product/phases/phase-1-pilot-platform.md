# Phase 1: Pilot-ready platform

**Duration:** weeks 3–8 · **Issues:** [#14](https://github.com/gvarun17/food-finder/issues/14) to [#68](https://github.com/gvarun17/food-finder/issues/68) (milestone "Phase 1: Pilot-ready platform")

## Goal
A real, safe, measured diner chat on the web, used by a small private group for 7 days. Diners ask in plain language and get specific dishes with price, hours and "verified N days ago". This is the MVP.

## What diners can do at the end
- Type a request in English, Telugu, Hindi or Hinglish ("veg biryani under 300 near Madhapur")
- See up to 5 restaurants with up to 2 dishes each, with price, open now and freshness
- Refine ("cheaper", "no onion") and open a restaurant page
- Report wrong information with one tap
- Accept a consent notice and read the privacy policy

## What we build
| Area | What it delivers | Issues |
|---|---|---|
| Data store | Versioned migrations, production tables, indexes for filters, text and vector search | [#14](https://github.com/gvarun17/food-finder/issues/14)–[#17](https://github.com/gvarun17/food-finder/issues/17) |
| Ingestion | Validate, clean, deduplicate, diet-tag, embed and load restaurant files with one command | [#18](https://github.com/gvarun17/food-finder/issues/18)–[#23](https://github.com/gvarun17/food-finder/issues/23) |
| Search | Filter extraction, exact filters, text + vector search, fusion, ranking, open-now, zero-result fallback | [#24](https://github.com/gvarun17/food-finder/issues/24)–[#30](https://github.com/gvarun17/food-finder/issues/30) |
| Chat and grounding | Model returns item ids only; validator rejects anything not in results; server renders facts; fallback cards; cost and input guards | [#31](https://github.com/gvarun17/food-finder/issues/31)–[#36](https://github.com/gvarun17/food-finder/issues/36) |
| API | Streaming chat, restaurant detail, feedback, rate limits, saved sessions, health checks | [#37](https://github.com/gvarun17/food-finder/issues/37)–[#42](https://github.com/gvarun17/food-finder/issues/42) |
| Web client | Next.js app: chat, cards, languages, consent, detail page, report dialog, accessibility | [#43](https://github.com/gvarun17/food-finder/issues/43)–[#50](https://github.com/gvarun17/food-finder/issues/50) |
| Infrastructure | AWS network, database, containers, load balancer, CDN and firewall, as code | [#51](https://github.com/gvarun17/food-finder/issues/51), [#52](https://github.com/gvarun17/food-finder/issues/52), [#54](https://github.com/gvarun17/food-finder/issues/54), [#55](https://github.com/gvarun17/food-finder/issues/55) |
| Delivery pipeline | Docker image, tests and eval on every change, security scans, auto-deploy to staging, approved production deploy with rollback | [#53](https://github.com/gvarun17/food-finder/issues/53), [#56](https://github.com/gvarun17/food-finder/issues/56)–[#60](https://github.com/gvarun17/food-finder/issues/60) |
| Observability | Traces, logs, dashboards, alerts | [#61](https://github.com/gvarun17/food-finder/issues/61), [#62](https://github.com/gvarun17/food-finder/issues/62) |
| Security and privacy | Secrets management, privacy notice, consent records, retention, erasure | [#63](https://github.com/gvarun17/food-finder/issues/63)–[#65](https://github.com/gvarun17/food-finder/issues/65) |
| Release checks | Adversarial test suite, restore and rollback drills, the pilot itself | [#66](https://github.com/gvarun17/food-finder/issues/66)–[#68](https://github.com/gvarun17/food-finder/issues/68) |

## What we do NOT build
Owner updates, WhatsApp, admin console, payments, promotion, more than one city. Data is loaded by us through the ingest command, not by owners.

## Done when (exit criteria)
- [ ] All release gates green on staging: 0 hard-filter violations, 0 ungrounded facts, recall@10 at or above the Phase 0 threshold
- [ ] Per-language quality meets its gate (do not advertise a language that misses it)
- [ ] Database restore drill and deploy rollback drill done and timed
- [ ] Privacy notice reviewed by counsel; consent and erasure work
- [ ] 100 to 300 real restaurants loaded
- [ ] 7-day private pilot finished with a written summary

## Decisions you make at the end
- Go or no-go to open the pilot to more people
- Which languages to launch with
- Monthly budget ceilings for AI, hosting and data (from the pilot's measured cost per chat)

## Biggest risks
Thin or stale data, wrong diet information, AI cost per chat, Telugu/Hindi quality. See the [risk register](../../06-project-management/risk-register.md).
