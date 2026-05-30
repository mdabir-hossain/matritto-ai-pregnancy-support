# Environment And Secrets

Matritto uses safe example environment files for local setup. Real secrets must not be committed.

## Local Files

Root:

- `.env.example` documents Docker Compose variables.
- `.env` and `.env.*` local files should remain untracked.

Backend:

- `backend/.env.example` documents backend runtime variables.
- `DATABASE_URL` defaults to SQLite when unset.
- `RAG_RETRIEVAL_STRATEGY` defaults to `hybrid`.
- `LOCAL_EXPORTS_DIR` defaults to a local export path.
- `CORS_ALLOWED_ORIGINS` defaults to local Vite origins.

Web:

- `web/.env.example` documents `VITE_MATRITTO_API_BASE_URL`.
- The Docker web image bakes the API base URL into the static Vite build.

Docker Compose:

- default backend database: `sqlite:////data/matritto.db`
- optional PostgreSQL profile uses placeholder local credentials only
- named volumes store local SQLite and PostgreSQL data

## Future Azure Variables

Future Azure deployments would need environment settings such as:

- `DATABASE_URL`
- `CORS_ALLOWED_ORIGINS`
- `RAG_RETRIEVAL_STRATEGY`
- `LOCAL_EXPORTS_DIR`
- future `LLM_PROVIDER` if a provider is designed later
- future provider API keys only if explicitly enabled later

Runtime secrets should live in Azure Key Vault. Deployment credentials should live in GitHub Secrets.

## Local Development Rules

- Do not commit real `.env` files.
- Do not commit real database files.
- Do not commit export snapshots.
- Do not commit raw logs.
- Do not commit real health data.
- Do not commit production credentials in local files.

## Hosted Demo Rules

- Do not log raw symptom text.
- Do not log raw Timeline concerns.
- Do not log raw chat messages.
- Do not expose raw RAG chunks in the frontend.
- Keep source labels metadata-first.
- Keep health-like analytics properties blocked.
- Keep audit events metadata-only.

## Future GitHub Secrets

If deployment is added later, GitHub Secrets may hold deployment credentials such as Azure publish profiles, federated identity settings, or registry credentials.

Those secrets should be used only by manually approved deployment workflows. They should not be printed, committed, or copied into docs.

## Future Key Vault Use

Azure Key Vault should hold runtime secrets such as:

- production database connection strings
- API keys if a future provider is enabled
- signing or session secrets if production authentication is added

The application should read secrets through Azure-managed configuration rather than local files in a cloud environment.
