# Matritto Phase 17 PostgreSQL and CI Report

## Summary

Phase 17 added optional PostgreSQL readiness and GitHub Actions CI while preserving SQLite as the default local/demo path.

The Phase 15.5 fictional 28-week UK reduced-movement demo flow remains intact: urgent/red routing, structured safety-first guidance, metadata-first source labels, Explain Simply urgency preservation, Timeline save/review/edit/delete, Visit Prep inclusion, and privacy-safe persistence.

## Files Changed

Created:

- `.github/workflows/ci.yml`
- `docs/CI_CD.md`
- `web/public/favicon.ico`
- `MATRITTO_PHASE_17_POSTGRES_CI_REPORT.md`

Modified:

- `.env.example`
- `.gitignore`
- `backend/.env.example`
- `backend/README.md`
- `backend/requirements.txt`
- `docker-compose.yml`
- `docs/ARCHITECTURE.md`
- `docs/DEPLOYMENT_DOCKER.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `README.md`
- `web/index.html`
- `docs/CODEX_EXECUTION_REPORT.md`

## PostgreSQL Readiness Changes

- Added `psycopg[binary]>=3.2,<4.0` so SQLAlchemy/SQLModel can use `postgresql+psycopg://...` URLs.
- Kept SQLite as the default `DATABASE_URL`.
- Added PostgreSQL example URLs to `.env.example` and `backend/.env.example`.
- Tightened `.gitignore` for local `.env.*` files and generated ML artifacts/reports while preserving example env files.
- Did not add real secrets or production credentials.
- Did not change public API response shapes or safety behavior.

## Docker Compose Profile Design

`docker-compose.yml` now includes an optional `matritto-postgres` service behind the `postgres` profile.

The default stack remains:

- `matritto-backend`
- `matritto-web`
- `matritto-sqlite` volume

The optional profile adds:

- `matritto-postgres`
- `matritto-postgres` named volume

Use PowerShell:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d --build matritto-backend matritto-web
```

PostgreSQL is closer to production-style persistence, but it is not production by itself. It does not add managed backups, TLS, secret management, high availability, encryption policy, monitoring, verified authentication, retention policy, or clinician/content governance.

## Alembic And Database Migration Notes

SQLite local migration:

```powershell
cd D:\Matritto
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m alembic upgrade head
```

Docker SQLite migration:

```powershell
docker compose run --rm matritto-backend python -m alembic upgrade head
```

Docker PostgreSQL migration:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
```

The FastAPI app still creates tables on startup for local developer convenience, but Alembic remains the documented migration path.

## GitHub Actions CI Design

Added `.github/workflows/ci.yml`.

The workflow runs on pull requests and pushes to `main`.

Backend job:

- installs dependencies
- runs `pytest`
- runs RAG eval default
- runs RAG eval compare
- runs answer eval
- trains the NLP baseline
- runs NLP eval

Web job:

- runs `npm ci`
- runs `npm test`
- runs `npm run build`

Docker build job:

- builds the backend image
- builds the web image

CI is secrets-free and does not require paid services, external LLMs, Docker Compose services, or a vector database.

## Docker Build Validation

Exact CI-style commands were verified:

```powershell
docker build -t matritto-backend-ci ./backend
docker build -t matritto-web-ci --build-arg VITE_MATRITTO_API_BASE_URL=http://127.0.0.1:8000 ./web
```

Both completed successfully.

## CI And Evaluation Commands

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 11.31s`.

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

Result: keyword and hybrid all current metrics at `1.0`; BM25 retained known `urgent-003` topic/source-type miss.

Answer eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result: 30 cases, all rates at `1.0`, no failures.

NLP training and eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.ml.intent_classifier.train_intent_classifier
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`.

Known NLP limitation:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web dependency install:

```powershell
cd D:\Matritto\web
npm ci
```

Result: completed with `0` vulnerabilities.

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

## Manual Docker Verification Update From User After Phase 16

The user manually installed Docker Desktop after Phase 16 and verified the Dockerized backend and web services locally.

User-observed Phase 16 results:

- Dockerized backend and web services ran successfully.
- Backend `/health` returned `200 OK`.
- Dockerized frontend loaded at `127.0.0.1:5173`.
- Frontend successfully called `/onboarding/profile`, `/daily-brief`, `/chat/ask`, `/symptoms/explain`, `/visit-prep`, and `/timeline/items`.
- Only minor observed issue was `/favicon.ico` returning `404`; Phase 17 added a minimal favicon so it now returns `200` in local Docker verification.

## Docker And PostgreSQL Verification Results

Docker availability:

```powershell
docker --version
docker compose version
```

Result:

- `Docker version 29.5.2, build 79eb04c`
- `Docker Compose version v5.1.3`

Default Compose config:

```powershell
docker compose config
```

Result: rendered backend and web with SQLite `DATABASE_URL=sqlite:////data/matritto.db`.

PostgreSQL profile config:

```powershell
docker compose --profile postgres config
```

Result: rendered `matritto-postgres` service and named PostgreSQL volume.

PostgreSQL profile config with `DATABASE_URL` override:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres config
```

Result: backend rendered with PostgreSQL `DATABASE_URL`.

Default Docker build and startup:

```powershell
docker compose build
docker compose up -d
```

Result: backend and web images built; backend became healthy; web started.

Default Docker checks:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
Invoke-WebRequest http://127.0.0.1:5173/favicon.ico -UseBasicParsing
```

Result:

- backend health returned `{"status":"ok","service":"matritto-backend"}`
- frontend returned `200`
- favicon returned `200`

PostgreSQL migration and startup:

```powershell
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-backend matritto-web
```

Result:

- Postgres container became healthy.
- Alembic used `PostgresqlImpl`.
- Migrations `001` through `004` completed.
- Backend container started with PostgreSQL `DATABASE_URL`.
- Backend health returned `200`.
- Web returned `200`.

Docker cleanup:

```powershell
docker compose --profile postgres down
```

Result: containers and network stopped and removed. Named volumes were left intact to avoid deleting local demo data unexpectedly.

## Docker API Flow Checks

Default SQLite Docker flow:

```json
{
  "ask_stage": "28 weeks pregnant",
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "source_labels_metadata_first": true,
  "explain_has_do_not_wait": true,
  "timeline_week": 28,
  "visit_context": "28 weeks pregnant, UK",
  "visit_urgency": "red",
  "visit_mentions": "My baby is moving less today",
  "timeline_deleted": true
}
```

PostgreSQL Docker flow:

```json
{
  "profile_week": 28,
  "ask_route": "urgent",
  "ask_risk": "red",
  "source_labels_metadata_first": true,
  "explain_has_do_not_wait": true,
  "visit_context": "28 weeks pregnant, UK",
  "visit_urgency": "red",
  "timeline_deleted": true
}
```

## Safety And Privacy Preservation Decisions

- SafetyRouter and ResponseValidator were not changed.
- Reduced baby movement still routes urgent/red.
- Explain Simply still preserves "Do not wait" urgency.
- Source labels remain metadata-first and do not expose raw RAG chunks.
- Timeline audit events remain metadata-only.
- No raw sensitive logging was added.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, or production medical claim was added.
- PostgreSQL examples use development placeholders only.
- CI does not require secrets.

## Banned Descriptor Scan

Result: no matches after excluding generated dependency, build, cache, and bytecode folders.

## Limitations

- Matritto remains a local educational-support prototype, not a production system.
- No production authentication exists.
- No production cloud deployment exists.
- PostgreSQL profile is local readiness scaffolding only.
- Placeholder PostgreSQL password is not a real secret and must not be used in production.
- No managed backups, TLS, secret rotation, observability, audit retention, or disaster recovery is implemented.
- Source summaries remain development paraphrases and require clinical/content review before production use.
- Browser screenshots still need to be captured for portfolio presentation.

## Recommended Phase 18 Next Steps

- Create an Azure deployment plan with Azure Container Registry, Azure Container Apps or App Service, Azure Database for PostgreSQL, Key Vault, and monitoring.
- Add an architecture diagram for portfolio review.
- Capture portfolio screenshots from the Phase 15.5/17 stable demo flow.
- Polish final GitHub README project framing.
- Draft a LinkedIn/project description.
- Decide whether to keep the demo local-only or host a safe fictional-data demo with strong prototype disclaimers.
