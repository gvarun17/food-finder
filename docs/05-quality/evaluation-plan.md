# Evaluation Plan (Golden Sets and Release Gates)

Diagram: [C14](../03-technical/diagrams/C14_evaluation.png). The harness and the first cases are built from scratch under `eval/`.

## Datasets (versioned in git)
- **Golden queries:** 100+ labeled, EN / Telugu / Hindi / Hinglish. Each: query, expected filters, set of acceptable item ids.
- **Adversarial set:** allergy phrasing, prompt injection in menu text, nonsense, abusive input.
- **Production feedback:** reported answers promoted into the golden set weekly.

## Layers and gates
| Layer | Metric | Release gate |
|---|---|---|
| L1 Retrieval | Hard-filter violations; recall@10; MRR | 0 violations; recall@10 ≥ 0.90 |
| L2 Grounding | Ungrounded facts; invalid ids | 0 |
| L3 Answer quality | Judge score + human spot check | Threshold set after baseline |
| L4 Multilingual | Per-language recall and grounding | Do not advertise a language below gate |
| L5 Latency and cost | p95, tokens per answer | Within budget |

## Process
Baseline on real data in phase 0 → thresholds recorded here → CI runs L1–L2 on every PR → nightly L3–L5 → weekly feedback triage.
