# Docker Deployment Readiness

Matritto now includes a local Docker setup for portfolio review and repeatable demo runs. This is deployment-ready scaffolding for a prototype, not a production deployment.

The Docker setup keeps the existing architecture:

- FastAPI backend on port `8000`.
- Vite/React web app built as static files and served by Nginx on host port `5173`.
- SQLite as the default local database.
- No external LLM, paid API, vector database, production authentication, or production clinical content.

## Files

- `backend/Dockerfile`: builds the FastAPI backend image.
- `web/Dockerfile`: builds the Vite app and serves the production bundle with Nginx.
- `docker-compose.yml`: runs backend and web together for local review.
- `.env.example`, `backend/.env.example`, `web/.env.example`: safe example configuration only.

## Build Backend Image

From the repository root:

```powershell
docker build -t matritto-backend:local ./backend
```

Run the backend image:

```powershell
docker run --rm -p 8000:8000 `
  -e DATABASE_URL=sqlite:////data/matritto.db `
  -e RAG_RETRIEVAL_STRATEGY=hybrid `
  -v matritto-sqlite:/data `
  matritto-backend:local
```

Check health:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

## Build Web Image

The web app reads `VITE_MATRITTO_API_BASE_URL` at build time.

```powershell
docker build -t matritto-web:local `
  --build-arg VITE_MATRITTO_API_BASE_URL=http://127.0.0.1:8000 `
  ./web
```

Run the web image:

```powershell
docker run --rm -p 5173:80 matritto-web:local
```

Open:

```text
http://127.0.0.1:5173
```

## Run Full Stack With Docker Compose

From the repository root:

```powershell
docker compose build
docker compose up -d
```

Open:

```text
http://127.0.0.1:5173
```

Backend health:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

Stop the stack:

```powershell
docker compose down
```

Stop and remove the SQLite named volume:

```powershell
docker compose down -v
```

## Database Modes

SQLite remains the default local/demo database. Docker Compose uses:

```text
sqlite:////data/matritto.db
```

with the named volume:

```text
matritto-sqlite
```

This is the simplest portfolio demo path and is the recommended mode for quick local review.

PostgreSQL is optional and is available behind the Compose `postgres` profile. It is closer to a production-style database than SQLite because it uses a networked database service and a persistent Postgres data volume. It is still not production by itself: it does not add managed backups, TLS, secret management, encryption policy, monitoring, high availability, verified authentication, or clinical/content governance.

The profile defines:

- `matritto-postgres`
- named volume `matritto-postgres`
- development-only placeholder database settings

Start the PostgreSQL-backed stack from PowerShell:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d --build matritto-backend matritto-web
```

Check backend health:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

Return to SQLite-only demo mode:

```powershell
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose down
docker compose up -d --build
```

Remove the optional PostgreSQL volume when you want a clean local database:

```powershell
docker compose --profile postgres down -v
```

Do not use the placeholder PostgreSQL password for production.

## Alembic Migrations

The app still creates local tables on startup for developer convenience, but Alembic remains the documented migration path.

Run migrations locally against SQLite from the repository root:

```powershell
cd D:\Matritto
python -m alembic upgrade head
```

Run migrations in the backend container using the default SQLite volume:

```powershell
docker compose run --rm matritto-backend python -m alembic upgrade head
```

Run migrations with the optional PostgreSQL profile:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
```

If the backend starts before PostgreSQL is healthy in a local run, start `matritto-postgres` first, wait for its healthcheck, then rerun the backend or migration command. This is a local developer profile, not an orchestrated production startup sequence.

## Logs

View all logs:

```powershell
docker compose logs
```

Follow logs:

```powershell
docker compose logs -f
```

View one service:

```powershell
docker compose logs matritto-backend
docker compose logs matritto-web
```

Logs must not include raw sensitive health text. Timeline audit records remain metadata-only.

## Rebuild After Code Changes

Backend or web code changes require a rebuild:

```powershell
docker compose build
docker compose up -d
```

For a clean rebuild:

```powershell
docker compose build --no-cache
docker compose up -d
```

## Ports

- Backend container port `8000` maps to host `8000`.
- Web container port `80` maps to host `5173`.

The web app is served from:

```text
http://127.0.0.1:5173
```

The backend API is served from:

```text
http://127.0.0.1:8000
```

## Docker Networking

Inside Docker Compose, services can reach each other by service name. For example, the web container can resolve `matritto-backend`.

However, Matritto's frontend is a static Vite bundle that runs in the reviewer's browser, not inside the container. Because of that, the browser must call the host-mapped backend URL:

```text
http://127.0.0.1:8000
```

That is why `docker-compose.yml` sets the web build argument:

```yaml
VITE_MATRITTO_API_BASE_URL: http://127.0.0.1:8000
```

## SQLite Persistence

Docker Compose uses a named volume:

```text
matritto-sqlite
```

The backend stores SQLite at:

```text
/data/matritto.db
```

This keeps local demo data across container restarts. It is still a prototype persistence setup. Production should use a managed database with backup, access control, encryption, retention, and governance.

## Environment Variables

Backend:

- `DATABASE_URL`: defaults to local SQLite. Docker Compose uses `sqlite:////data/matritto.db`.
- Optional PostgreSQL example: `postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto`.
- `RAG_RETRIEVAL_STRATEGY`: `keyword`, `bm25`, or `hybrid`; Docker uses `hybrid`.
- `LOCAL_EXPORTS_DIR`: local export directory for deterministic prototype export flows.
- `CORS_ALLOWED_ORIGINS`: comma-separated local web origins.

Web:

- `VITE_MATRITTO_API_BASE_URL`: backend URL embedded at Vite build time.

Do not commit real `.env` files or secrets.

## Known Limitations

- This is not a production deployment.
- No production authentication or verified identity provider is implemented.
- SQLite remains the default for local demo persistence.
- Source summaries are development paraphrases and require clinical/content review before production use.
- No external LLM provider is integrated.
- No vector database is integrated.
- Docker Compose does not add monitoring, centralized logs, secret management, TLS, WAF, or production backup.

## Azure Readiness

Azure deployment is not implemented yet.

A future Azure path should use:

- Docker image builds for backend and web.
- Azure Container Registry for image storage.
- Azure Container Apps or Azure App Service for hosting.
- Azure Database for PostgreSQL when moving beyond local SQLite.
- Azure Key Vault for secrets and sensitive configuration.
- Azure Monitor or Application Insights for operational logs and metrics.

Before any production deployment, Matritto also needs verified authentication, production privacy governance, clinician/content review, retention policy, security review, and accessibility review.
