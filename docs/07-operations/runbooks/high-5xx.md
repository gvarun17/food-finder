# Runbook: high 5xx rate
1. Check dashboard: which route, since when, last deploy?
2. If correlated with a deploy: [roll back](../release-rollback.md).
3. Check dependencies: RDS CPU/connections, RDS Proxy, Claude API errors, embedding service.
4. If DB connections exhausted: scale down worker concurrency; check slow queries.
5. If unknown after 15 min: declare Sev2 ([incident response](../incident-response.md)).
