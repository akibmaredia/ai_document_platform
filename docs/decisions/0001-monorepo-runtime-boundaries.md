# ADR 0001: Monorepo with Shared Backend Codebase and Separate Runtimes

## Status
Accepted

## Context
The project needs clear service boundaries, but it is still early-stage and
should avoid the operational overhead of multiple repositories or premature
microservices.

The system also has two distinct backend execution modes:
- request/response API handling
- asynchronous background work for imports and ingestion

## Decision
Use a monorepo with:
- `frontend/` for the Next.js frontend
- `backend/` for a single Python codebase
- separate runtime entrypoints for the API and worker processes

## Consequences
Benefits:
- one repository for docs, code, and infrastructure
- shared backend domain logic between API and worker
- simpler onboarding and local development

Tradeoffs:
- stronger discipline is needed to keep module boundaries clean
- deployment configuration must preserve the logical split between API and worker

## Follow-up
Revisit this decision only if:
- the worker lifecycle diverges substantially from the API
- multiple product apps appear
- deployment or team boundaries create a clear need for a repo split
