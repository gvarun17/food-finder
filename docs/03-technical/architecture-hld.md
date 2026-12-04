# Architecture (High-Level Design)

**Status:** v1.0 summary. The full narrative version is the Claude Doc "Hyderabad Food Finder: Production Architecture and Component Design (v1.0)" (https://claude.ai/artifact/JE6FPcExnF3eLbba23TSXp). Diagrams are in [`diagrams/`](diagrams).

## Pattern
Retrieval-augmented generation over a **structured database**. No model training or fine-tuning. Claude chooses when to call a search tool; the server returns facts; Claude returns item ids and short reasons; the server renders the facts.

## Components
| ID | Component | Diagram |
|---|---|---|
| C1 | Data acquisition (owners, field survey, OSM, Google place_id only) | [C1](diagrams/C1_data_acquisition.png) |
| C2 | Ingestion pipeline (parse, normalize, dedupe, enrich, embed, upsert) | [C2](diagrams/C2_ingestion.png) |
| C3 | Data store (PostgreSQL 16 + pgvector + pg_trgm) | [C3](diagrams/C3_data_store.png) |
| C4 | Hybrid search and ranking | [C4](diagrams/C4_search.png) |
| C5 | LLM orchestration and grounding | [C5](diagrams/C5_llm_orchestration.png) |
| C6 | API service (FastAPI) | [C6](diagrams/C6_api.png) |
| C7 | Web client (Next.js) | [C7](diagrams/C7_web_client.png) |
| C8 | WhatsApp channel | [C8](diagrams/C8_whatsapp.png) |
| C9 | Identity, owner updates, admin | [C9](diagrams/C9_identity_owner_admin.png) |
| C10 | Infrastructure on AWS | [C10](diagrams/C10_infrastructure.png) |
| C11 | CI/CD | [C11](diagrams/C11_cicd.png) |
| C12 | Observability | [C12](diagrams/C12_observability.png) |
| C13 | Security, privacy, compliance | [C13](diagrams/C13_security_privacy.png) |
| C14 | Evaluation and quality gates | [C14](diagrams/C14_evaluation.png) |

Overall picture: [00_system_architecture.png](diagrams/00_system_architecture.png).

## Request path (diner chat)
Client → CloudFront/WAF → ALB → FastAPI → orchestrator → Claude ⇄ search tool (SQL filters → vector + lexical → fusion → rerank) → validator → server-side rendering → SSE stream to client.

## Stack
Python 3.12, FastAPI, SQLAlchemy 2 async, Alembic, Pydantic v2 · PostgreSQL 16 + pgvector 0.8 (HNSW, iterative scan), pg_trgm · Claude tool use with prompt caching · self-hosted multilingual embeddings · Next.js, TypeScript, Tailwind, SSE · AWS ap-south-1 (ECS Fargate, ALB, CloudFront, WAF, RDS Multi-AZ + RDS Proxy, SQS + DLQ, S3, EventBridge Scheduler, Secrets Manager, KMS, ECR) · Terraform · GitHub Actions with OIDC · OpenTelemetry.

## Key decisions
See [ADRs](adr/).
