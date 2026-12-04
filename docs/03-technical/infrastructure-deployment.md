# Infrastructure and Deployment Design

Diagram: [C10](diagrams/C10_infrastructure.png).

## Environments
| Env | Purpose | Data |
|---|---|---|
| local | Docker Compose (pgvector/pgvector:pg16) | Fake seed data |
| staging | Pre-release checks, canary eval | Anonymized/real sample |
| prod | Users | Real, licensed |

## AWS layout (ap-south-1; ap-south-2 is a DR/latency candidate)
VPC, 3 AZs. Public subnets: ALB, NAT. Private subnets: ECS Fargate services (api, whatsapp-webhook, workers, embedding). Isolated subnets: RDS PostgreSQL Multi-AZ behind RDS Proxy. Managed: SQS + DLQs, S3, EventBridge Scheduler, Secrets Manager, KMS, ECR, VPC endpoints. Edge: Route 53, CloudFront, WAF.

## Provisioning
Terraform; remote state in S3 with locking; modules per concern (network, data, compute, edge, observability); `plan` posted on every PR.

## Deployment
Rolling or blue/green on ECS with deployment circuit breaker; migrations run before app (expand/contract); auto rollback on alarms for 15 min. See [CI/CD](../07-operations/cicd-branching.md).

## Scaling
API autoscaling on CPU and p95 latency; embedding service scales down off-peak; RDS vertical scale first, read replica for search later.
