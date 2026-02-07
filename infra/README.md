# Infra (Local)

## Start full stack
```bash
docker compose -f infra/docker-compose.yml up --build
```

## Stop stack
```bash
docker compose -f infra/docker-compose.yml down
```

## Exposed services
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`
- PostgreSQL: `localhost:5432` (`langgraph_agent` database)
