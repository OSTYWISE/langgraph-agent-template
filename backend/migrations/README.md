# Migrations (Alembic)

Create a migration:
```bash
cd backend
uv run alembic revision --autogenerate -m "create initial tables"
```

Apply migrations:
```bash
cd backend
uv run alembic upgrade head
```
