# Runbook: database failover or restore
**Failover (Multi-AZ):** expect ~1–2 min blip; verify app recovers through RDS Proxy; check replica lag afterward.
**Restore (PITR):** 1) pick timestamp before the bad change; 2) restore to a new instance; 3) validate row counts and sample queries; 4) swap endpoint (Terraform variable) or copy back affected rows; 5) record time taken in [DR plan](../disaster-recovery.md).
