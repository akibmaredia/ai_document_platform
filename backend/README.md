# Backend

FastAPI API and worker scaffold for the AI Document Platform.

## Commands

```bash
uv sync --extra dev
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
uv run python -m app.workers.runner
uv run pytest tests
```
