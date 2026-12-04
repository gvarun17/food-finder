# Observability, SLIs and SLOs

Diagram: [C12](../03-technical/diagrams/C12_observability.png). OpenTelemetry for traces, metrics and structured logs; PII scrubbed at the collector.

| SLI | SLO (target) |
|---|---|
| Chat API availability (non-5xx) | 99.5% monthly |
| Time to first token p95 | ≤ 2 s |
| Search stage p95 | ≤ 300 ms |
| Grounding violations shown to users | 0 |
| Data freshness (verified ≤ 30 days) | ≥ 70% |
| Ingestion DLQ depth | 0 sustained |

**Alerts:** error-budget burn rate, DLQ depth > 0 for 10 min, cost per hour spike, RDS CPU/connections/replica lag, certificate expiry.
**LLM spans:** model, tokens in/out/cached, latency, cost, validator result.
