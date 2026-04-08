# AI Document Platform

This repository now contains the application scaffold described in `AI_DOCUMENT_PLATFORM_CODEX_BRIEF.md`: a monorepo with a Next.js frontend, a FastAPI API, a Redis-backed worker, and local infrastructure for Postgres, Redis, and MinIO.

## Current status

- `frontend/` contains a typed Next.js shell with placeholder product routes.
- `backend/` contains the FastAPI bootstrap, route skeletons, settings, database wiring, and worker entrypoint.
- `docker-compose.yml` starts the core local dependencies used by the backend.
- `infra/` contains deployment and operations scaffolding for environments, hosting, data services, observability, security, and runbooks.
- `.github/workflows/ci.yml` and `.pre-commit-config.yaml` establish the first pass of quality rails.

The product logic is intentionally thin. The goal of this stage is to make the repo runnable and easy to extend.

## Repository layout

```text
ai_document_platform/
  frontend/
  backend/
    app/
    tests/
    alembic/
    pyproject.toml
  docs/
  infra/
  .github/workflows/
  docker-compose.yml
  Makefile
  package.json
  pnpm-workspace.yaml
```

## Prerequisites

- Node.js 22+
- `pnpm` via Corepack
- Python 3.11+
- `uv`
- Docker with Compose support

## Quick start

1. Copy the environment template:

   ```bash
   cp .env.example .env
   ```

2. Start infrastructure:

   ```bash
   make infra-up
   ```

3. Install the frontend dependencies:

   ```bash
   make install-web
   ```

4. Install the backend dependencies:

   ```bash
   make install-backend
   ```

5. Run the API, worker, and web app in separate terminals:

   ```bash
   make api
   make worker
   make web
   ```

## Common commands

- `make lint`
- `make typecheck`
- `make test`
- `make infra-logs`
- `make infra-down`

## CI coverage

The current GitHub Actions pipeline verifies:
- frontend lint, typecheck, and build
- backend lint, typecheck, and tests
- Docker Compose configuration validity
- presence of the expected infrastructure scaffolding files

## Next steps

- Replace placeholder API responses with real auth, upload, import, and query flows.
- Add SQLAlchemy models and Alembic migrations.
- Connect the query UI to the backend.
- Implement ingestion, embeddings, retrieval, and citation generation.
