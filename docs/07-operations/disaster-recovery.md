# Disaster Recovery and Backup Plan

Targets: RPO ≤ 5 min (point-in-time recovery), RTO ≤ 1 h. Confirm in drills.

| Failure | Recovery |
|---|---|
| Instance/AZ failure | RDS Multi-AZ automatic failover; app reconnects via RDS Proxy |
| Bad deploy | [Rollback](release-rollback.md) |
| Data corruption / bad bulk edit | PITR to a new instance; or per-change undo via audit log |
| Region loss | Restore from cross-region backup copy into ap-south-2 (candidate DR region); Terraform recreates stack |
| Secret compromise | Rotate in Secrets Manager; redeploy; review audit |

**Backups:** automated RDS snapshots + PITR; S3 versioning for raw data; cross-region copies of backups.
**Drills:** restore test before pilot, then quarterly. Record time taken here.
