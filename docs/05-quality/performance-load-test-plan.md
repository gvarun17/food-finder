# Performance and Load Test Plan

**Objectives:** confirm chat p95 time-to-first-token ≤ 2 s and search stage p95 ≤ 300 ms (targets) at pilot load, and find the knee at 10× pilot load.

| Scenario | Load profile | Pass criteria |
|---|---|---|
| Search only (no LLM) | Ramp 5 → 100 rps | p95 ≤ 300 ms, no errors |
| Chat with LLM stubbed | 50 concurrent sessions | p95 TTFT ≤ 2 s |
| Chat with real LLM (short) | 10 concurrent, 15 min | Cost per chat measured; rate-limit behavior verified |
| Spike | 0 → 10× in 1 min | Autoscaling holds; no 5xx burst > 1% |
| Soak | Pilot load, 4 h | No memory growth, no connection leaks |
| Ingestion | Full re-embed of dataset | Completes within batch window; API unaffected |

Tool: k6 against staging. Record results in this file per release.
