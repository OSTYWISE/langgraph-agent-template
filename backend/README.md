# Backend Service (FastAPI)

## Run locally
```bash
uv sync --group dev
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Run tests
```bash
uv run --group dev pytest
```

## Lint and type check
```bash
uv run --group dev ruff check app tests
uv run --group dev mypy app
```

## Database migrations
```bash
uv run alembic revision --autogenerate -m "create initial tables"
uv run alembic upgrade head
```
