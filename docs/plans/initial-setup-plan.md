# Initial Setup Plan

This document turns the architecture direction in [AI_DOCUMENT_PLATFORM_CODEX_BRIEF.md](../../AI_DOCUMENT_PLATFORM_CODEX_BRIEF.md) into a concrete setup plan for the repository, services, local development environment, and quality tooling.

This plan is about **foundations and scaffolding**, not the ingestion or retrieval implementation itself.

## Goals
- use a monorepo with clear service boundaries
- keep deployment simple while still modeling real production services
- support local development with the same core infrastructure used in production
- establish quality, CI, and configuration patterns before feature work begins

## Locked decisions
- Use a **monorepo**, not separate repos.
- Use **one Python backend codebase** with two runtime entrypoints:
  - API process
  - worker process
- Use **Next.js** for the web app and deploy it to **Vercel**.
- Run **Postgres**, **Redis**, and **S3-compatible object storage** locally with **Docker Compose**.
- Keep **source adapters** inside the backend codebase under `services/sources/`.
- Defer a true microservices split until there is a proven need.
- Keep the web app, API, and worker as separate deployable processes even if they share a codebase.

## Monorepo structure

```text
ai-document-platform/
  frontend/
  backend/
    app/
      api/
      core/
      db/
      models/
      schemas/
      services/
        ingestion/
        retrieval/
        sources/
      workers/
      evals/
    tests/
    pyproject.toml
  docs/
    concepts/
    decisions/
    plans/
  infra/
  .github/
    workflows/
  docker-compose.yml
  .editorconfig
  .env.example
  .gitignore
  .pre-commit-config.yaml
  Makefile
  package.json
  pnpm-workspace.yaml
  README.md
```

## Why this structure
- `frontend/` keeps the product-facing app explicit in a repo that currently only has one frontend surface.
- `backend/` stays as one Python project so API and worker logic can share domain code.
- `docs/` keeps the build brief, plans, decisions, and learning notes together.
- `infra/` gives us a place for deployment and environment-specific assets later.
- Root-level tooling files let us orchestrate local development from one place.

## Service topology

### Web app
- **Stack:** Next.js + TypeScript
- **Responsibility:** user-facing UI for login, upload, import, document browsing, and question answering
- **Deploy target:** Vercel

### API service
- **Stack:** FastAPI + SQLAlchemy + Pydantic
- **Responsibility:** auth, document intake endpoints, document listing, query endpoint, status endpoints
- **Deploy target:** managed Python host outside Vercel

### Worker service
- **Stack:** same Python codebase as the API, separate process entrypoint
- **Responsibility:** import jobs, ingestion jobs, retries, and asynchronous background processing
- **Deploy target:** same managed Python platform as the API, but as a separate process

### Postgres
- **Responsibility:** primary application database, relational data, and vector storage through `pgvector`

### Redis
- **Responsibility:** queue broker and transient job state

### Object storage
- **Responsibility:** canonical storage for uploaded and imported raw document files
- **Local option:** MinIO
- **Production option:** managed S3-compatible storage

### AI provider
- **Responsibility:** embeddings and answer generation
- **Approach:** external API integration behind a thin adapter

## Required setup items

### Repository and toolchain
- `pnpm` for JavaScript workspace management
- `uv` for Python dependency management
- root `Makefile` for common commands
- root `.env.example` documenting shared environment variables
- root `.editorconfig` and `.gitignore`
- `README.md` with setup instructions and architecture summary
- `infra/` scaffolding files for future deployment and operations work

### Frontend foundations
- Next.js app in `frontend/`
- TypeScript enabled from the start
- API base URL config
- placeholder routes or screens for:
  - login
  - upload
  - import
  - document list
  - ask question

### Backend foundations
- Python project in `backend/`
- FastAPI app bootstrap
- config management with environment-based settings
- structured logging
- health endpoint
- database session setup
- Alembic migrations
- queue/bootstrap wiring for worker jobs

### Local infrastructure
- `docker-compose.yml` with:
  - Postgres
  - Redis
  - MinIO
- named volumes for persistent local data
- clear port mappings for local development
- object storage bootstrap step or app-level bucket creation

### Quality and developer workflow
- backend:
  - `ruff`
  - `mypy`
  - `pytest`
- frontend:
  - `eslint`
  - `prettier`
  - TypeScript typecheck
- shared:
  - `pre-commit`
  - GitHub Actions CI
  - infrastructure validation for Docker Compose and required infra files

### Environment and configuration
- separate local, preview, and production environment values
- backend env for database, Redis, object storage, and AI provider credentials
- frontend env for public API base URL and any frontend-specific keys
- keep secrets out of the repo and document the required env vars in `.env.example`

### Hosting baseline
- web on Vercel
- API and worker on a managed Python host
- managed Postgres
- managed Redis
- managed object storage

The exact Python host can be chosen later. The important setup constraint is that the API and worker must run outside Vercel.

## Initial setup phases

### Phase 1 - repository foundation
- create the monorepo folder structure
- add root config files
- add `package.json` and `pnpm-workspace.yaml`
- add root `Makefile`
- add `README.md`

Deliverable:
- the repo structure exists and a new contributor can tell where web, backend, docs, and infra live

### Phase 2 - local development stack
- add Docker Compose for Postgres, Redis, and MinIO
- document startup and shutdown commands
- verify services boot locally

Deliverable:
- one command brings up the local infrastructure stack

### Phase 3 - backend skeleton
- initialize the Python project
- add FastAPI bootstrap
- add configuration loading
- add DB wiring and migration setup
- add health check endpoint

Deliverable:
- the API starts locally and can connect to configured infrastructure

### Phase 4 - worker skeleton
- add the worker runtime entrypoint
- connect it to Redis-backed job execution
- wire shared backend services so API and worker use the same domain code

Deliverable:
- the worker starts locally as a separate process and can consume a trivial test job

### Phase 5 - frontend skeleton
- initialize the Next.js app
- configure API base URL handling
- add placeholder screens and layout
- verify local communication with the backend

Deliverable:
- the web app starts locally and can call a backend health endpoint

### Phase 6 - quality rails
- add backend lint, typecheck, and tests
- add frontend lint and typecheck
- add frontend build verification
- add pre-commit hooks
- add GitHub Actions CI
- add infrastructure validation in CI

Deliverable:
- CI runs lint, typecheck, and basic tests on every push or pull request

## What is intentionally out of scope for this setup plan
- document parsing implementation
- chunking logic
- embeddings generation
- retrieval ranking
- answer generation
- citation mapping behavior
- provider-native connectors such as Google Drive

Those belong to the feature implementation phases after the foundation is in place.

## Acceptance checklist
- monorepo structure is created and consistent with the build brief
- `frontend/` and `backend/` are both present
- local Postgres, Redis, and MinIO can be started with one command
- backend API starts locally
- worker starts locally as a separate process
- frontend starts locally
- frontend can reach the backend in local development
- migrations can run successfully
- CI runs on push or pull request
- required environment variables are documented

## Notes and deferred decisions
- Do not introduce Turbo, Nx, or extra monorepo orchestration on day one unless the repo grows enough to justify it.
- Do not split the backend into separate API and worker repos.
- Queue framework choice can remain flexible during scaffolding:
  - start with the simplest Redis-backed option that keeps the worker model clear
  - lock the exact library during backend implementation
- The production host for the Python services can be decided after local scaffolding is complete.
