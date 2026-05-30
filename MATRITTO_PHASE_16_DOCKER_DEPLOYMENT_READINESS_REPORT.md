# Matritto Phase 16 Docker Deployment Readiness Report

## Summary

Phase 16 added Docker and Docker Compose readiness for the existing Matritto portfolio demo without changing the core AI, RAG, safety, privacy, or frontend demo behavior.

The Phase 15.5 fictional 28-week UK reduced-movement flow remains unchanged: urgent/red routing, structured safety-first answer, metadata-first sources, Explain Simply urgency preservation, Timeline save/review/edit/delete, Visit Prep inclusion, and privacy-safe persistence.

## Files Changed

Created:

- `backend/Dockerfile`
- `backend/alembic.ini`
- `web/Dockerfile`
- `docker-compose.yml`
- `.dockerignore`
- `.env.example`
- `backend/.dockerignore`
- `web/.dockerignore`
- `web/.env.example`
- `docs/DEPLOYMENT_DOCKER.md`
- `MATRITTO_PHASE_16_DOCKER_DEPLOYMENT_READINESS_REPORT.md`

Modified:

- `README.md`
- `backend/README.md`
- `backend/.env.example`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Backend Docker Changes

- Added `backend/Dockerfile` using `python:3.12-slim`.
- Installs dependencies from `backend/requirements.txt`.
- Copies `app`, `alembic`, and `alembic.ini` so local migration workflows remain available.
- Adds a container-local `backend/alembic.ini` because the standard local Alembic config remains at the repository root.
- Runs FastAPI with Uvicorn on port `8000`.
- Uses environment variables for `DATABASE_URL`, `RAG_RETRIEVAL_STRATEGY`, `CORS_ALLOWED_ORIGINS`, and `LOCAL_EXPORTS_DIR`.
- Defaults Docker SQLite storage to `/data/matritto.db`.
- Runs as a non-root `matritto` user.

## Frontend Docker Changes

- Added `web/Dockerfile` with a Node 20 build stage and Nginx runtime stage.
- Builds the Vite app with `VITE_MATRITTO_API_BASE_URL`.
- Serves the static build from Nginx on container port `80`.
- Does not add analytics, localStorage health-text persistence, or UI redesign.

## Docker Compose Design

`docker-compose.yml` defines:

- `matritto-backend`
- `matritto-web`
- named volume `matritto-sqlite`

Host ports:

- Backend: `8000:8000`
- Web: `5173:80`

The backend includes a simple `/health` healthcheck using Python standard library HTTP access.

## Docker Networking Explanation

Compose services can resolve each other by service name inside Docker. The static frontend bundle, however, runs in the reviewer’s browser on the host machine. For that reason, the built Vite app uses `http://127.0.0.1:8000` as `VITE_MATRITTO_API_BASE_URL`, while Docker maps the backend container to host port `8000`.

## Environment Variable Decisions

Documented safe example variables:

- `DATABASE_URL`
- `RAG_RETRIEVAL_STRATEGY`
- `LOCAL_EXPORTS_DIR`
- `CORS_ALLOWED_ORIGINS`
- `VITE_MATRITTO_API_BASE_URL`

No real secrets or real user data were added.

## SQLite Persistence Decision

SQLite remains the default for Phase 16. Docker Compose mounts a named volume at `/data` and sets `DATABASE_URL=sqlite:////data/matritto.db`.

This is appropriate for local portfolio review. PostgreSQL is intentionally deferred to avoid changing data behavior in this phase.

## Azure Readiness Notes

Azure deployment is not implemented or claimed.

Recommended future Azure path:

- Docker images for backend and web.
- Azure Container Registry.
- Azure Container Apps or Azure App Service.
- Azure Database for PostgreSQL in a later deployment phase.
- Azure Key Vault for secrets.
- Azure Monitor or Application Insights for operational logs and metrics.

## Safety and Privacy Decisions

- SafetyRouter and ResponseValidator behavior was not changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.
- Source labels remain metadata-first and do not expose raw RAG chunks.
- Timeline audit events remain metadata-only.
- Explain Simply still preserves urgent escalation wording.
- Reduced baby movement still routes urgent/red.
- The visible demo remains consistent at 28 weeks pregnant.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 3.74s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

RAG eval compare:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result: keyword and hybrid all current metrics at `1.0`; BM25 retained the known `urgent-003` topic/source-type miss.

Answer eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result: 30 cases, all rates at `1.0`, no failures.

NLP eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`. Known `partner_support-010` intent miss remains with routine safety route.

Web build:

```powershell
cd D:\Matritto\web
npm run build
```

Result: `tsc && vite build` completed successfully.

Web tests:

```powershell
cd D:\Matritto\web
npm test -- --run
```

Result: 1 test file passed, 4 tests passed.

Local API checks:

```json
{
  "profile_week": 28,
  "daily_mentions_week_28": true,
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_week": 28,
  "timeline_list_count": 1,
  "patched_week": 28,
  "visit_context": "28 weeks pregnant, UK",
  "visit_urgency": "red",
  "visit_mentions": "My baby is moving less today",
  "timeline_deleted": true
}
```

Standard banned descriptor scan:

Result: no matches after excluding generated dependency/build/cache folders.

## Docker Verification Results

Docker was not available in this environment:

```powershell
docker --version
docker compose version
```

Result: `docker` was not recognized as a command.

Because Docker was unavailable, image build, Compose startup, Docker healthcheck, Docker logs, and Compose shutdown could not be executed here. The Docker runbook and Compose files were still added and documented for a Docker-enabled environment.

## Limitations

- Docker build and Compose run were not executed in this environment because Docker was unavailable.
- This is not production deployment.
- SQLite remains local/demo persistence.
- No production auth, TLS, managed secrets, centralized logs, backup, retention tooling, or cloud deployment exists yet.
- Source summaries remain development paraphrases requiring clinical/content review.
- Browser screenshots still need to be captured in a browser-enabled session.

## Recommended Phase 17 Next Steps

- Add PostgreSQL support behind a Docker Compose profile.
- Add GitHub Actions CI for backend tests, evaluation runners, web build, and web tests.
- Add Docker build validation in CI.
- Draft an Azure deployment plan with Azure Container Registry, Container Apps or App Service, Azure PostgreSQL, Key Vault, and monitoring.
- Capture and package the Phase 15.5 screenshot set for the portfolio case study.
