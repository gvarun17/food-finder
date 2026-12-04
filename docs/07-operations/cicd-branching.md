# CI/CD and Branching Strategy

Diagram: [C11](../03-technical/diagrams/C11_cicd.png).

## Branching
The application is built from scratch on `dev` (feature branches off `dev`). The old prototype on `dev-claude` is not used.

`main` = released · `dev` = integration · short-lived `feature/*`, `fix/*`, `docs/*` branches → PR to `dev` → release PR `dev` → `main`. Protected branches; PR review and green CI required. Conventional commit messages.

## Pipeline
PR: lint (ruff, mypy, tsc) → unit/integration tests → evaluation gates → security scans (deps, secrets, IaC, image) → build and sign image → Terraform plan comment.
Merge to `dev`: deploy to staging (migrations first), smoke + canary eval.
Release: manual approval → production rolling/blue-green deploy with circuit breaker → auto rollback if alarms fire within 15 min.
AWS access via GitHub OIDC; no long-lived keys.
