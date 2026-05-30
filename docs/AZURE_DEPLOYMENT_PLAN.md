# Azure Deployment Plan

Matritto is not deployed to Azure yet. This plan describes a future path for a safer recruiter-facing deployment while preserving the current local Docker demo as the default.

Matritto remains an educational-support prototype. It is not production-ready, not a medical device, not clinician-reviewed production content, not using production authentication, and not using external LLMs.

## Deployment Goals

Deploying Matritto could help reviewers see the project without local setup. A hosted demo could show:

- the fictional 28-week UK reduced-movement flow
- urgent/red safety routing
- structured answer cards
- metadata-first source labels
- Explain Simply preserving escalation
- Timeline and Visit Prep working together
- privacy-conscious persistence boundaries

Public access needs extra caution because maternal-health content can invite real symptom entry. A public app that accepts real pregnancy concerns can create safety, privacy, legal, and clinical-review expectations that this prototype does not meet.

Do not expose publicly:

- real user health-data collection
- unrestricted symptom entry for public users
- admin or database tooling
- raw logs, exports, or audit records
- source chunks beyond safe metadata labels
- any real cloud secrets

## Architecture Options

| Option | Benefits | Risks | Complexity | Privacy implications | Recruiter value | Cost category | Recommendation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. No hosted demo yet | Safest and cheapest; reviewers can run Docker locally; avoids public real-symptom entry | Requires Docker setup by reviewer; less instant than a URL | Low | Data stays local to reviewer machine; no cloud logs or hosted storage | Strong if README, screenshots, and case study are polished | Free tier possible / low | Recommended now |
| 2. Backend-only hosted demo | Shows FastAPI health/API readiness; smaller public surface than full app | Frontend still local or separate; API could still receive real symptom text if exposed | Medium | Needs strict CORS, rate limits, logging controls, and no raw request logging | Moderate for backend/DevOps reviewers | Low to medium | Possible later as restricted API demo only |
| 3. Full hosted demo | Most impressive end-to-end portfolio experience | Highest safety, privacy, auth, cost, monitoring, and content-governance burden | Medium to high | Requires demo-mode controls, no real health-data collection, secrets management, data retention, and log review | High if restricted and fictional-data-only | Medium / can become expensive | Defer until guardrails are stronger |

## Recommended Initial Path

Keep Matritto local/Docker for now. Prepare Azure deployment architecture and documentation, but do not deploy a public unrestricted app yet.

The safest future hosted path is a restricted fictional-data-only demo:

- lock or strongly constrain input to the known fictional scenarios
- show clear educational-support disclaimers
- disable or frequently reset persistence
- avoid collecting names, contacts, location precision, or real health histories
- protect the demo with a password, private route, or invite-only access
- keep logs metadata-only and free of raw symptom text
- complete auth, privacy, content, legal, and security review before accepting real user input

## Azure Service Mapping

| Matritto component | Azure service option | What it does | Why it fits | Needed now or later | Risks and costs |
| --- | --- | --- | --- | --- | --- |
| React/Vite web app | Azure Static Web Apps | Hosts static frontend assets and can integrate with GitHub workflows | Good fit for a static Vite build | Later | Public frontend can invite real use; configuration and custom domain may add operational work |
| React/Vite web app | Azure App Service | Hosts web apps, including static or container-based deployments | Useful if frontend needs server-side hosting later | Later | More configuration than simple static hosting |
| Static hosting alternative | Storage/static hosting or non-Azure static host | Serves built frontend files | Lower complexity for a portfolio demo | Later | Must still manage CORS, disclaimers, and demo restrictions |
| FastAPI backend | Azure Container Apps | Runs containerized FastAPI with scaling and managed ingress | Fits existing backend Dockerfile and future image pipeline | Later | Needs careful ingress, CORS, logs, scaling, secrets, and cost controls |
| FastAPI backend | Azure App Service for Containers | Runs backend container with platform-managed web hosting | Familiar deployment target for simple container apps | Later | App settings and logging must avoid real secrets or raw health text |
| Docker images | Azure Container Registry | Stores backend and web images for deployment | Fits CI/CD Docker build validation path | Later | Registry storage and retention need cleanup policies |
| Database | Azure Database for PostgreSQL Flexible Server | Managed PostgreSQL persistence | Matches optional local PostgreSQL profile more closely than SQLite | Later | Cost, backups, encryption, access rules, retention, and migration governance |
| Secrets | Azure Key Vault | Stores runtime secrets outside code and GitHub | Required for any real cloud deployment | Later | Access policies and secret rotation must be managed |
| Logs and monitoring | Azure Monitor and Application Insights | Captures app metrics, traces, and operational signals | Useful for uptime and error visibility | Later | Logs can become expensive and must not capture raw health text |
| CI/CD | GitHub Actions | Runs tests, evals, builds, and future deployment steps | Already used for CI; can later add manual CD | Current for CI, later for CD | Deployment credentials must live in GitHub Secrets, not repo files |
| Future RAG/search | Azure AI Search | Managed search service for retrieval | Possible future vector/hybrid retrieval option | Later only | Adds cost, indexing governance, and source-review burden |
| Future LLM provider | Azure OpenAI | Managed LLM provider | Possible future provider behind current safety/eval path | Later only, not enabled now | Paid service; requires prompt-injection, safety, privacy, and clinical review before use |

## Non-Goals For This Phase

- no real Azure deployment
- no production-auth implementation
- no Azure deployment workflow with live credentials
- no external LLM
- no vector database or Azure AI Search integration
- no public collection of real pregnancy symptoms

## Readiness Gates Before Any Hosted Demo

- restricted fictional-data demo mode
- visible educational-support disclaimer
- production-auth decision or access restriction
- privacy review of every stored field and log sink
- content and clinical-review plan
- CORS allowlist for the hosted frontend only
- rate limiting and abuse controls
- database backup, retention, and deletion plan
- Key Vault runtime secret management
- manual approval before deployment
