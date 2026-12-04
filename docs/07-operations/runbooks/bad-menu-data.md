# Runbook: bad or malicious menu data
1. Identify scope: one item, one restaurant, or a bulk edit (use `audit_log`).
2. Contain: set restaurant `status=hidden` if harmful; suspend the owner account if abusive.
3. Revert: undo the change request(s) or restore rows from audit `before` values.
4. Re-embed changed items; confirm search no longer returns bad data.
5. Add a rule to anomaly limits if a pattern was missed.
