# Release and Rollback Plan

## Release checklist
- [ ] Release PR green; changelog updated
- [ ] Staging smoke + canary eval pass
- [ ] Migrations are expand-only; rollback-safe
- [ ] Dashboards open; on-call aware
- [ ] Approval recorded

## Rollback triggers
5xx > 2% for 5 min · p95 TTFT > 2× target for 10 min · grounding-violation alert · DLQ depth rising · cost spike alarm.

## How
1. Stop the rollout (ECS circuit breaker usually does this).
2. Redeploy previous image tag.
3. If a migration is involved: leave expand changes; do not drop columns until after a stable release (contract step later).
4. Post status; open incident if user-visible; schedule postmortem.
