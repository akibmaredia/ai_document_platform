SHELL := /bin/bash

.PHONY: infra-up infra-down infra-logs install-web install-backend web api worker lint typecheck test

infra-up:
	docker compose up -d

infra-down:
	docker compose down

infra-logs:
	docker compose logs -f

install-web:
	corepack enable
	corepack pnpm --dir apps/web install

install-backend:
	uv sync --project backend --extra dev

web:
	corepack pnpm --dir apps/web dev

api:
	uv run --project backend --extra dev uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

worker:
	uv run --project backend --extra dev python -m app.workers.runner

lint:
	corepack pnpm --dir apps/web lint
	uv run --project backend --extra dev ruff check backend/app backend/tests

typecheck:
	corepack pnpm --dir apps/web typecheck
	uv run --project backend --extra dev mypy backend/app

test:
	uv run --project backend --extra dev pytest backend/tests
