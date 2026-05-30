# Azure Architecture

This document separates Matritto's current local Docker architecture from possible future Azure architecture. Azure deployment is planned, not implemented.

## Current Local Docker Architecture

```text
Browser
|
Nginx web container
|
FastAPI backend container
|
+-- SQLite default named volume
`-- Optional PostgreSQL Docker Compose profile
```

Current properties:

- SQLite is the default local/demo path.
- PostgreSQL is optional local readiness scaffolding behind a Compose profile.
- The web container serves the static Vite/React build through Nginx.
- The backend container runs FastAPI and the deterministic AI/RAG/NLP stack.
- No cloud secrets, external LLM, vector database, or paid API is required.

## Future Azure Architecture

```text
User browser
|
Azure Static Web Apps or Azure App Service
|
Azure Container Apps or App Service for Containers
|
FastAPI backend
|
Azure Database for PostgreSQL Flexible Server
|
Azure Key Vault
|
Azure Monitor / Application Insights
|
GitHub Actions CI/CD
```

Future deployment responsibilities:

- GitHub Actions builds, tests, evaluates, and later deploys only after manual approval.
- Azure Container Registry stores deployable images if container deployment is selected.
- Key Vault stores runtime secrets instead of committing secrets or placing production credentials in local files.
- Azure Monitor and Application Insights collect operational signals without raw health text.
- Azure Database for PostgreSQL provides managed persistence only after retention, backup, encryption, access-control, and deletion governance are defined.

## Future Optional AI Services

```text
FastAPI backend
|
SafetyRouter
|
RAGService
|
Azure AI Search later
|
Optional Azure OpenAI provider later
|
ResponseValidator
```

Azure AI Search and Azure OpenAI are future options only. They are not part of the current implementation.

Any future LLM provider must stay behind existing controls:

- SafetyRouter before retrieval or generation.
- Source-label and retrieval evaluation before answer generation changes.
- ResponseValidator after generation.
- Answer evaluation and safety fixtures in CI.
- No raw retrieved chunks exposed to the frontend.
- No real health data sent to external services without explicit governance, consent, and review.

## Hosted Demo Boundary

A future hosted demo should be restricted to fictional data. Public unrestricted symptom entry is not recommended until authentication, privacy governance, content review, legal review, and operational controls are much stronger.
