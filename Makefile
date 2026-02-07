SHELL := /bin/bash

.PHONY: help setup install-hooks backend-dev backend-agent-smoke frontend-dev dev compose-up compose-down backend-test frontend-test check

help:
	@echo "Available commands:"
	@echo "  make setup         - install backend/frontend dependencies + pre-commit hooks"
	@echo "  make backend-dev   - run FastAPI in reload mode"
	@echo "  make backend-agent-smoke - call the universal-agent endpoint with a sample prompt"
	@echo "  make frontend-dev  - run Next.js dev server"
	@echo "  make dev           - run backend and frontend in parallel (2 terminals recommended)"
	@echo "  make compose-up    - start full stack with docker compose"
	@echo "  make compose-down  - stop docker compose stack"
	@echo "  make check         - run local quality gates"

setup:
	uv sync --group dev
	cd backend && uv sync --group dev
	cd frontend && npm install
	uv run --group dev pre-commit install --install-hooks --hook-type pre-commit --hook-type pre-push

backend-dev:
	cd backend && uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

backend-agent-smoke:
	curl -sS -X POST http://localhost:8000/api/v1/agent/run \
		-H 'Content-Type: application/json' \
		-d '{"message":"Think through an orchestration strategy for a custom MCP-enabled coding agent"}' | python -m json.tool

frontend-dev:
	cd frontend && npm run dev

dev:
	@echo "Run 'make backend-dev' and 'make frontend-dev' in separate terminals."

compose-up:
	docker compose -f infra/docker-compose.yml up --build

compose-down:
	docker compose -f infra/docker-compose.yml down

backend-test:
	cd backend && uv run --group dev pytest

frontend-test:
	cd frontend && npm run test

check:
	cd backend && uv run --group dev ruff check app tests
	cd backend && uv run --group dev mypy app
	cd backend && uv run --group dev pytest
	cd frontend && npm run lint
	cd frontend && npm run typecheck
	cd frontend && npm run test
