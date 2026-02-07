# Frontend App (Next.js)

## What is included
- Universal-agent playground UI on `/`
- Form that calls backend route `POST /api/v1/agent/run`
- Displays response, chosen route, tool/subagent selection, and execution trace

## Run locally
```bash
npm install
npm run dev
```

## Environment
- Copy `frontend/.env.example` to `frontend/.env.local`.
- `NEXT_PUBLIC_API_URL` should point to the backend API (for local dev: `http://localhost:8000`).

## Quality checks
```bash
npm run lint
npm run typecheck
npm run test
```
