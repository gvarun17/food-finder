# Definition of Done

A story is done when:
- [ ] Acceptance criteria in [user stories](../01-product/user-stories.md) pass
- [ ] Unit/integration tests added and green; CI gates (incl. eval) green
- [ ] No new lint, type or security-scan findings
- [ ] Code reviewed and merged via PR
- [ ] Migrations are backward compatible (expand/contract)
- [ ] Telemetry added (traces/metrics/logs) and no PII logged
- [ ] Docs updated (API spec, ADR if a decision was made, runbook if operational)
- [ ] Accessibility checked for UI changes
- [ ] Deployed to staging and smoke-tested
