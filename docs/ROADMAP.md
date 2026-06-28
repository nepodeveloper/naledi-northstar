# Roadmap — naledi-northstar

A portfolio-grade AI marketing ops platform, built to prove senior AI-engineering
skills end-to-end. Each phase ends green on CI and has a concrete "done when".

---

## Phase 0 — Foundations ✅ (in progress)
**Done when:** you can sign up, log in, and hit a deployed `/health` endpoint.

- [x] Turborepo monorepo (apps/web, services/api, packages/*, infra/*)
- [x] FastAPI backend with `/health`
- [x] Next.js frontend shell
- [ ] Supabase project: Postgres + Auth + Storage + pgvector
- [ ] Supabase Auth login/signup (frontend) + JWT verification (backend)
- [ ] Docker Compose for local dev (api + redis + n8n)
- [ ] Deploy backend (Railway) + frontend (Vercel)
- [ ] CI: lint + test on push (GitHub Actions)

## Phase 1 — MVP: Data + RAG + Reporting
**Done when:** upload a CSV + brand doc, ask "what should we change next month?",
get a grounded answer with sources.

- Multi-tenant schema (agency → clients → campaigns)
- Row-Level Security on all tenant tables
- CSV upload → normalize into `campaign_performance_daily`
- Campaign metrics dashboard (charts)
- Document upload → Supabase Storage
- Chunk + embed documents → pgvector
- RAG Q&A endpoint with source citations
- Written strategy report generation

## Phase 2 — Agents (LangGraph)
**Done when:** click "Generate Strategy Deck" → agents run → PPTX in Storage → human approves.

- LangGraph state machine + run/step trace tables
- Analyst → Strategist → Deck agents
- Human-in-the-loop approval step
- Agent trace/log viewer
- Deck generation (`python-pptx`) → Storage
- (then) Copywriter + Creative Review agents

## Phase 2.5 — Differentiators ⭐
**Done when:** you have a screenshot-able evals page and cost dashboard.

- Model router (cheap vs strong) over OpenAI + Anthropic
- Cost tracking middleware + dashboard (tokens, $/request, cache hit, routing)
- Response + embedding caching (Redis)
- Prompt versioning
- Eval harness: golden cases, rubrics, grounding/hallucination checks, regression in CI

## Phase 3 — Real Integrations
**Done when:** real Google Ads data flows into the dashboard on a schedule.

- `AdConnector` base interface
- Google Ads OAuth + metric pull → normalized tables
- Rate-limit handling + retry logic
- Scheduled sync jobs (n8n)
- Meta + LinkedIn connectors (clean mocks, real if approved)

## Phase 4 — Production Polish
**Done when:** auto-report flow + RBAC + monitoring + docs/demo exist.

- n8n weekly auto-report → Slack/email with approval gate
- Role-based access control
- Monitoring/observability dashboard
- Architecture diagrams + ADRs in repo
- 2–3 min demo video
