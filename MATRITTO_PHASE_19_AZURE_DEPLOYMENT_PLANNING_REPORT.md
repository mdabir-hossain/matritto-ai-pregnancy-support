# Matritto Phase 19 Azure Deployment Planning Report

## Summary

Phase 19 created an Azure deployment plan and hosted-demo decision package for Matritto without deploying the app or changing product behavior.

The recommended path is to keep Matritto as a local Docker portfolio demo for now, prepare Azure architecture, and only consider a restricted fictional-data hosted demo later. Public unrestricted hosting is intentionally deferred because Matritto touches maternal-health scenarios and is not production-ready.

No medical/safety answer logic, RAG logic, persistence logic, frontend flow, or CI workflow behavior was changed.

## Files Changed

Created:

- `docs/AZURE_DEPLOYMENT_PLAN.md`
- `docs/AZURE_ARCHITECTURE.md`
- `docs/HOSTED_DEMO_DECISION.md`
- `docs/AZURE_COST_AND_RISK_NOTES.md`
- `docs/ENVIRONMENT_AND_SECRETS.md`
- `MATRITTO_PHASE_19_AZURE_DEPLOYMENT_PLANNING_REPORT.md`

Modified:

- `README.md`
- `docs/CI_CD.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Azure Deployment Plan Summary

`docs/AZURE_DEPLOYMENT_PLAN.md` explains why Matritto might be deployed later, what a recruiter-facing hosted demo could show, what should not be exposed publicly, and why maternal-health content requires extra caution.

It compares three options:

- no hosted demo yet
- backend-only hosted demo
- full hosted demo

The recommended initial path is no hosted public demo yet. Keep Docker local as the main review path, then consider a restricted fictional-data demo only after access, logging, persistence, content, privacy, legal, and safety controls are stronger.

## Architecture Decision Summary

`docs/AZURE_ARCHITECTURE.md` separates:

- current local Docker architecture
- possible future Azure architecture
- optional future AI services

The future Azure path is documented as planned only:

- Azure Static Web Apps or App Service for the web app
- Azure Container Apps or App Service for Containers for FastAPI
- Azure Container Registry for images
- Azure Database for PostgreSQL Flexible Server for managed persistence
- Azure Key Vault for runtime secrets
- Azure Monitor and Application Insights for operational monitoring
- GitHub Actions for CI/CD

Azure AI Search and Azure OpenAI are documented only as future options, not current implementation.

## Hosted Demo Recommendation

`docs/HOSTED_DEMO_DECISION.md` recommends against a public unrestricted hosted demo right now.

A safer future hosted demo should be:

- restricted or password-protected
- fictional-data-only
- constrained to known demo scenarios
- clear that it is educational support only
- free of raw health text in logs
- reset frequently or run with disabled persistence
- manually approved before deployment

Timeline and Visit Prep should be cleared automatically, session-scoped, or reset regularly in any hosted demo.

## Azure Service Mapping

The deployment plan maps Matritto components to Azure services:

- React/Vite web app: Azure Static Web Apps, Azure App Service, or static hosting alternative
- FastAPI backend: Azure Container Apps or Azure App Service for Containers
- Docker images: Azure Container Registry
- Database: Azure Database for PostgreSQL Flexible Server
- Secrets: Azure Key Vault
- Logs and monitoring: Azure Monitor and Application Insights
- CI/CD: GitHub Actions
- Future RAG/search: Azure AI Search later only
- Future LLM provider: Azure OpenAI later only

Each mapping includes fit, timing, risks, and cost considerations.

## Cost And Risk Notes

`docs/AZURE_COST_AND_RISK_NOTES.md` documents likely cost drivers:

- compute
- managed PostgreSQL
- container registry storage
- logs and traces
- future managed search
- future LLM provider usage
- inactive resources left running

The document uses cost categories only and says current Azure pricing must be verified before use.

## CI/CD Future Deployment Notes

`docs/CI_CD.md` now includes a future deployment section. It explains that current CI remains verification-only and that future CD could build images, push them to Azure Container Registry, deploy backend and frontend targets, use GitHub Secrets for deployment credentials, use Key Vault for runtime secrets, and require manual approval.

No real deployment workflow or credentials were added.

## Environment And Secrets Plan

`docs/ENVIRONMENT_AND_SECRETS.md` documents:

- local `.env.example` files
- backend environment variables
- web environment variables
- Docker Compose variables
- future Azure variables
- GitHub Secrets and Key Vault roles
- no-real-secrets rules
- no-real-health-data logging rules
- no raw RAG chunks in frontend

## README And Case Study Updates

README now has a short Cloud/Azure readiness section and links to:

- `docs/AZURE_DEPLOYMENT_PLAN.md`
- `docs/HOSTED_DEMO_DECISION.md`
- `docs/AZURE_ARCHITECTURE.md`
- `docs/AZURE_COST_AND_RISK_NOTES.md`
- `docs/ENVIRONMENT_AND_SECRETS.md`

The portfolio case study now includes a Deployment and Cloud-Readiness section explaining Docker Compose, optional PostgreSQL profile, GitHub Actions CI, the Azure plan, and why hosted demo access is deferred.

## Verification Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 3.80s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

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

Result: 30 cases, all current rates at `1.0`, no failures.

NLP training:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.ml.intent_classifier.train_intent_classifier
```

Result: intent accuracy `0.9737`, macro F1 `0.9524`, safety-route accuracy `1.0`, urgent safety-route recall `1.0`, emotional-crisis safety-route recall `1.0`.

NLP eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety-route accuracy `1.0`, urgent recall `1.0`, emotional-crisis recall `1.0`. Known `partner_support-010` intent miss remains with routine safety route.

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

Docker availability:

```powershell
docker --version
docker compose version
```

Result:

- `Docker version 29.5.2, build 79eb04c`
- `Docker Compose version v5.1.3`

Docker default stack:

```powershell
cd D:\Matritto
docker compose build
docker compose up -d
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
docker compose down
```

Result: backend and web images built, backend became healthy, `/health` returned `ok` for `matritto-backend`, frontend returned `200`, and the stack stopped cleanly.

Optional PostgreSQL profile:

```powershell
cd D:\Matritto
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres config
docker compose --profile postgres build
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d matritto-backend matritto-web
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose --profile postgres down
```

Result: Compose config rendered, images built, PostgreSQL profile started, Alembic used `PostgresqlImpl`, backend became healthy, `/health` returned `ok` for `matritto-backend`, frontend returned `200`, and the profile stack stopped cleanly.

Banned descriptor scan:

Result: no matches after excluding generated dependency, build, cache, artifact, report, and bytecode folders.

Git state:

```powershell
cd D:\Matritto
git status --short
```

Result: not available because this workspace is not currently a Git repository.

## Safety And Privacy Preservation

- SafetyRouter and ResponseValidator logic were not changed.
- Reduced baby movement behavior was not changed.
- Explain Simply behavior was not changed.
- Timeline, Visit Prep, and source-label code paths were not changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, raw sensitive logging, real cloud secret, or real Azure deployment was added.
- New Azure docs explicitly defer unrestricted public hosting.
- New hosted-demo docs recommend fictional data only and metadata-only logs.

## Limitations

- Matritto is still not production-ready.
- No real authentication or verified identity provider exists.
- No Azure resources were deployed.
- No active CD workflow was added.
- PostgreSQL remains local readiness scaffolding unless moved to a managed database with proper governance.
- Source summaries remain development paraphrases requiring clinician/content review.
- Screenshots still need to be captured before public portfolio publication.

## Recommended Phase 20 Next Steps

- Add screenshots to README and the case study using fictional data only.
- Perform final GitHub cleanup and public repo readiness review.
- Decide whether to add a disabled/reference-only Azure deployment workflow template.
- Continue production-auth design.
- Create an optional LLM-provider design document without enabling paid APIs by default.
