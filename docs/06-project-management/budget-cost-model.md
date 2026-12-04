# Budget and Cost Model

No prices are asserted here; fill the unit costs from vendor pricing pages on the date you model.

## Cost drivers
| Driver | Unit | Notes |
|---|---|---|
| Claude API | input / output / cached tokens per chat × chats per month | Prompt caching cuts repeated system prompt cost |
| Embeddings | Hosting CPU/GPU hours + re-embed runs | Self-hosted |
| AWS compute | Fargate vCPU/GB-hours | api, webhook, workers, embedding |
| AWS data | RDS Multi-AZ instance + storage + backups; RDS Proxy | Largest fixed cost |
| AWS other | NAT, ALB, CloudFront, WAF, S3, SQS, logs | NAT and logs often surprise |
| WhatsApp | Per delivered message (replies charged from Oct 1, 2026) | One message per answer |
| Data acquisition | Surveyor time per restaurant | Measure in Phase 0 |
| Tools | Grafana/Datadog, CI minutes | |

## Model
`cost_per_chat = (in_tokens × p_in + cached_tokens × p_cache + out_tokens × p_out) × turns + search/infra share`
`monthly = chats × cost_per_chat + fixed_infra + whatsapp_messages × p_msg + data_acquisition`

## Controls
Per-user daily token budget · monthly budget alarms at 50/80/100% · cost per request logged in traces · weekly cost review during pilot.
