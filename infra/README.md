# Infrastructure

This directory holds deployment-facing assets and operational documentation for
the AI Document Platform.

At the current scaffold stage, these files are intentionally documentation-first
placeholders. They establish where production-facing configuration should live
before we commit to a specific hosting provider or infrastructure-as-code tool.

## What belongs here
- environment-specific infrastructure notes
- frontend hosting configuration and Vercel integration details
- backend service deployment notes for the API and worker
- shared data-service planning for Postgres, Redis, and object storage
- observability, security, and runbook documentation

## Directory map
- `environments/`
  - environment matrix, secret ownership, and promotion expectations
- `frontend/`
  - Vercel project setup, domains, preview/production behavior, and frontend env vars
- `backend/`
  - API/worker hosting model, runtime expectations, scaling, and deployment boundaries
- `data-services/`
  - Postgres, Redis, and object-storage provisioning expectations
- `observability/`
  - logging, metrics, dashboards, alerts, and tracing notes
- `security/`
  - secrets handling, auth boundaries, access controls, and operational safeguards
- `runbooks/`
  - deployment and incident procedures once the system is hosted

## What is intentionally not here yet
- Terraform or Pulumi code
- deployment manifests for a chosen Python host
- production secrets
- Vercel project IDs or cloud account identifiers

Those should be added after hosting choices are finalized.
