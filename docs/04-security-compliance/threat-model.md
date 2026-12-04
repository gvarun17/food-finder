# Security and Threat Model

Diagram of controls: [C13](../03-technical/diagrams/C13_security_privacy.png).

## Assets
Menu/price integrity · owner accounts and phone numbers · conversation content · API keys (Anthropic, Meta) · availability · reputation for correct facts.

## Trust boundaries
Internet ↔ edge (CloudFront/WAF) · edge ↔ app (ALB, private subnets) · app ↔ DB (RDS Proxy, isolated subnets) · app ↔ third parties (Claude, Meta) · owners ↔ diners (different privileges).

## Threats (STRIDE-style) and controls
| # | Threat | Control |
|---|---|---|
| T1 | Prompt injection via menu text or user input | Menu text treated as data; tools read-only for diners; grounding validator; id-only model output |
| T2 | Hallucinated price/allergen harms user | Server-rendered facts; diet hard filter; allergen disclaimer |
| T3 | Owner impersonation / unauthorized edit | OTP + ownership proof, RLS, confirm token, audit + undo |
| T4 | Owner sabotage (competitor edits) | Edit only own restaurant (RLS); anomaly limits (price > 50% change, bulk edits) → review queue |
| T5 | Forged WhatsApp webhook | Verify X-Hub-Signature-256, constant-time compare, dedupe |
| T6 | Credential leak | Secrets Manager, rotation, no secrets in repo/env files, secret scanning in CI |
| T7 | SQL injection | Parameterized queries, Pydantic validation |
| T8 | DoS and cost abuse | WAF rate rules, per-user and per-IP limits, daily token budget |
| T9 | PII leakage in logs | Collector-side scrubbing, hashed phone numbers |
| T10 | Supply-chain compromise | Dependency/image/IaC scans, signed images, SBOM, pinned versions |
| T11 | Admin account takeover | MFA, RBAC, short sessions, audit |
| T12 | Data loss | Multi-AZ, PITR, cross-region backup copy, restore drills |

## Review cadence
Threat model reviewed before pilot and before phase 2; penetration test or independent review before owner writes go live.
