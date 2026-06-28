# naledi-northstar

> AI marketing ops platform — a RAG "agency brain" over campaigns, briefs, and
> brand guides, with multi-agent workflows (analysis → strategy → decks), real
> ad-platform connectors, and scheduled auto-reports.

## Stack

| Layer            | Choice                                                        |
| ---------------- | ------------------------------------------------------------- |
| Monorepo         | Turborepo + npm workspaces                                    |
| Frontend         | Next.js (App Router), Tailwind, shadcn/ui, Tremor — on Vercel |
| Backend          | FastAPI (Python, managed by `uv`) — on Railway                |
| Data / Auth      | Supabase (Postgres + Auth + Storage + pgvector)               |
| LLM              | OpenAI + Anthropic behind an in-app model router              |
| Orchestration    | LangGraph (in-process) + n8n (schedules, approvals, Slack)    |
| Cache            | Redis                                                         |
| CI               | GitHub Actions                                                |

## Repo layout

```
naledi-northstar/
├── apps/
│   └── web/                # Next.js frontend
├── services/
│   └── api/                # FastAPI backend (uv project)
├── packages/
│   └── types/              # Shared TS API-contract types
├── infra/
│   ├── supabase/migrations # SQL: schema, RLS, pgvector
│   ├── docker/             # Dockerfile.api
│   └── n8n/                # Exported n8n workflows
├── docs/adr/               # Architecture Decision Records
├── docker-compose.yml      # Local dev: api + redis + n8n
└── turbo.json
```

## Getting started

### Prerequisites

- Node.js ≥ 20 and npm
- [uv](https://docs.astral.sh/uv/) (Python toolchain)
- A [Supabase](https://supabase.com) project (free tier is fine)
- (optional) Docker Desktop for the local compose stack

### 1. Install dependencies

```powershell
npm install                 # JS workspaces (web, packages)
cd services/api; uv sync    # Python backend
```

### 2. Configure environment

```powershell
Copy-Item .env.example .env
Copy-Item .env.example apps/web/.env.local
```

Fill in the Supabase keys (see **Supabase setup** below).

### 3. Run locally

```powershell
# Backend (from services/api)
uv run uvicorn app.main:app --reload --port 8000

# Frontend (from repo root)
npm run dev --workspace apps/web
```

- Frontend: http://localhost:3000
- Backend health: http://localhost:8000/health
- API docs: http://localhost:8000/docs

## Supabase setup

1. Create a project at https://supabase.com.
2. **Project Settings → API**: copy the URL, `anon` key, `service_role` key, and JWT secret into your `.env` files.
3. **Database → Extensions**: enable `vector` (pgvector).
4. **Storage**: create a private bucket named `documents`.
5. **Authentication → Providers**: enable Email.

## Deployment

- **Backend → Railway**: deploy `services/api` using `infra/docker/Dockerfile.api`.
- **Frontend → Vercel**: import `apps/web`, set the `NEXT_PUBLIC_*` env vars.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) for the full phased plan (Foundations →
MVP RAG → Agents → Differentiators → Integrations → Production polish).

## License

[MIT](LICENSE)
