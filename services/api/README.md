# naledi-northstar API

FastAPI backend, managed with [uv](https://docs.astral.sh/uv/).

## Develop

```powershell
uv sync                                            # install deps
uv run uvicorn app.main:app --reload --port 8000   # run dev server
uv run pytest -q                                   # tests
uv run ruff check .                                # lint
uv run ruff format .                               # format
```

- Health: http://localhost:8000/health
- Docs:   http://localhost:8000/docs

## Layout

```
app/
├── main.py            # FastAPI app factory + middleware
├── core/
│   ├── config.py      # pydantic-settings (env-driven)
│   └── auth.py        # Supabase JWT verification → get_current_user
└── routers/
    ├── health.py      # GET /health
    └── me.py          # GET /me  (protected; verifies auth flow)
```

Later phases add `db/`, `ingest/`, `llm/`, `rag/`, `agents/`, `connectors/`,
and `evals/` packages under `app/`.
