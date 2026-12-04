# Incident Response Plan

| Sev | Meaning | Response |
|---|---|---|
| 1 | Outage, data exposure, or wrong safety-relevant info shown | Immediately; all hands |
| 2 | Major feature degraded (search, chat) | Within 30 min |
| 3 | Minor/degraded, workaround exists | Next business day |

## Steps
1. **Detect/declare:** alert or report → create incident note, assign commander.
2. **Contain:** roll back, disable feature flag, or block abuse at WAF.
3. **Communicate:** short status to affected users; for personal-data breach follow [privacy checklist](../04-security-compliance/privacy-dpdp.md) and counsel guidance on notification.
4. **Fix and verify:** confirm with dashboards and eval.
5. **Postmortem (blameless) within 5 business days:** timeline, root cause, what worked, actions with owners.

## Postmortem template
Summary · Impact · Timeline · Root cause · Detection · What went well/poorly · Action items.
