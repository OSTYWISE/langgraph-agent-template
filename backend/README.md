# Backend Service (FastAPI + LangGraph)

## What is included
- Universal agent graph: `app/agents/universal/`
- SGR schemas/planner: `app/agents/universal/core/sgr.py`
- Prompt pack: `app/agents/universal/core/prompts.py`
- LLM runtime adapter: `app/agents/universal/core/llm.py`
- API route: `POST /api/v1/agent/run`
- Health routes: `/healthz` and `/api/v1/health`

## Run locally
```bash
uv sync --group dev
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Universal-agent smoke request
```bash
curl -X POST http://localhost:8000/api/v1/agent/run \
  -H 'Content-Type: application/json' \
  -d '{"message":"Think through architecture tradeoffs for my custom agent"}'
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

## Key env vars
- `UNIVERSAL_AGENT_MAX_STEPS`: max orchestration loop iterations.
- `UNIVERSAL_AGENT_LLM_PROVIDER`: `mock` or `openai`.
- `UNIVERSAL_AGENT_LLM_MODEL`: provider model id.
- `UNIVERSAL_AGENT_LLM_TEMPERATURE`: temperature in `[0, 2]`.
- `OPENAI_API_KEY`: required when provider is `openai`.
- `CORS_ORIGINS`: comma-separated origins.
- `DATABASE_URL`: database DSN for persistence extensions.
