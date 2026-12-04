# Phase 0: Prove the core

**Duration:** weeks 1–2 · **Issues:** [#1](https://github.com/gvarun17/food-finder/issues/1) to [#13](https://github.com/gvarun17/food-finder/issues/13) (milestone "Phase 0: Prove the core")

## Goal
Find out cheaply whether the core idea works before building the platform. We build no product in this phase: no website, no chat screen, no cloud.

## Questions this phase must answer
1. **Data:** can we collect real menu data at a pace we can sustain? How many minutes does one restaurant take?
2. **Search:** does search return the right dishes for realistic questions, including Telugu, Hindi and Hinglish? We measure it, not guess.
3. **Model:** which embedding model (the component that matches meaning) works best for our queries?

## What we build
| Piece | What it is | Issues |
|---|---|---|
| Project skeleton | Empty project running on your Mac: database, API health check, tests, README | [#1](https://github.com/gvarun17/food-finder/issues/1) |
| Capture process | A form to record a restaurant and its menu, plus permission wording for owners | [#2](https://github.com/gvarun17/food-finder/issues/2), [#3](https://github.com/gvarun17/food-finder/issues/3) |
| Real data | 30 real restaurants from one neighborhood, with the effort per restaurant measured | [#4](https://github.com/gvarun17/food-finder/issues/4), [#5](https://github.com/gvarun17/food-finder/issues/5) |
| Test questions | About 100 realistic queries (English, Telugu, Hindi, Hinglish) with the dishes expected back | [#6](https://github.com/gvarun17/food-finder/issues/6), [#7](https://github.com/gvarun17/food-finder/issues/7) |
| Eval harness | A small program that scores any search against those questions (recall@10, MRR, filter violations) | [#8](https://github.com/gvarun17/food-finder/issues/8) |
| Model choice | Run candidate embedding models through the harness, pick one, record a baseline score | [#9](https://github.com/gvarun17/food-finder/issues/9), [#10](https://github.com/gvarun17/food-finder/issues/10), [#13](https://github.com/gvarun17/food-finder/issues/13) |
| Two quick experiments | Does database filtering keep search accurate? Does Claude reliably return only item ids? | [#11](https://github.com/gvarun17/food-finder/issues/11), [#12](https://github.com/gvarun17/food-finder/issues/12) |

## What we do NOT build
Website, chat, ranking logic, owner features, WhatsApp, AWS, CI/CD, monitoring. Throwaway test code is fine; do not polish it.

## Deliverables
- Working project skeleton in the repo
- 30 real restaurants in the capture format, each with source and licence
- Golden query set under `eval/`
- Eval harness and a baseline results table
- An ADR recording the embedding model choice
- Spike results (effort per restaurant, filtered search, structured output) in the [spikes log](../../03-technical/technical-spikes.md)

## Done when (exit criteria)
- [ ] Project skeleton runs from a clean clone (`/healthz` answers, `pytest` passes)
- [ ] 30 real restaurants loaded, with permission recorded
- [ ] Minutes per restaurant measured (median and worst)
- [ ] Recall@10, MRR and filter violations measured on real data
- [ ] Embedding model chosen and recorded as an ADR
- [ ] Pass thresholds for the release gates written in the [evaluation plan](../../05-quality/evaluation-plan.md)

## Decisions you make at the end
- Is the effort per restaurant acceptable? If not, change the data plan (owners self-serve, paid surveyors, fewer fields) before building more.
- Are Telugu and Hindi good enough to launch, or English first?
- Hosted or self-hosted embeddings?

## Biggest risk
Data effort. If one restaurant takes an hour, that changes the plan more than any code will.
