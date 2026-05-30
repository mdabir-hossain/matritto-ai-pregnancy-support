# CI/CD

Matritto now includes a GitHub Actions CI workflow at `.github/workflows/ci.yml`. It is a quality gate for the local AI engineering prototype, not a production deployment pipeline.

## What CI Runs

Backend:

- Installs `backend/requirements.txt`.
- Runs the full backend test suite with `python -m pytest`.
- Runs default RAG evaluation with `python -m app.evaluation.rag_eval_runner`.
- Runs retrieval strategy comparison with `python -m app.evaluation.rag_eval_runner --compare`.
- Runs answer-quality evaluation with `python -m app.evaluation.answer_eval_runner`.
- Trains the local NLP classifier baseline.
- Runs NLP evaluation with `python -m app.evaluation.nlp_eval_runner`.

Web:

- Installs dependencies with `npm ci`.
- Runs Vitest with `npm test`.
- Builds the Vite app with `npm run build`.

Docker:

- Builds the backend image with `docker build -t matritto-backend-ci ./backend`.
- Builds the web image with `docker build -t matritto-web-ci --build-arg VITE_MATRITTO_API_BASE_URL=http://127.0.0.1:8000 ./web`.

## Why CI Matters For Matritto

Matritto has safety-sensitive behavior even though it is educational-support software. CI helps catch regressions in:

- SafetyRouter urgent and emotional-crisis routing.
- ResponseValidator disclaimers, escalation wording, and blocked-phrase checks.
- RAG retrieval metadata, route/topic/urgency matching, and source-label integrity.
- Answer evaluation for citation coverage, route-specific escalation, and development-status visibility.
- NLP evaluation for advisory intent classification and safety-route recall.
- Web demo rendering and build stability.

SafetyRouter remains the final authority for explicit red-flag and emotional-crisis terms. The NLP classifier is advisory only.

## Known NLP Limitation

The known `partner_support-010` fixture currently predicts `appointment_prep` instead of `partner_support`. Its safety route remains `routine`, so it is not an urgent/crisis safety downgrade. Treat this as an intent-model quality limitation, not as evidence that the classifier is production-ready.

## What Docker Build Validation Checks

Docker build validation checks that:

- Backend dependencies install in the backend image.
- Backend application, Alembic files, and runtime command are packageable.
- Web dependencies install in the Node build stage.
- The Vite production bundle builds and can be copied into the Nginx runtime image.

It does not run the full Compose stack, verify database migrations against PostgreSQL, run browser screenshots, or prove production deployment readiness.

## What CI Does Not Cover

CI does not cover:

- Production authentication or authorization.
- Production PostgreSQL hosting, backups, encryption, or retention policy.
- Secrets management.
- Cloud deployment.
- Browser screenshot capture.
- Clinical correctness or clinician review.
- Legal, privacy, accessibility, or security approval for real-world use.

## Future Deployment Plan

Current CI is verification only. It runs tests, deterministic evaluations, web build checks, and Docker image build validation without secrets or paid services.

A future manually approved CD path could:

- build backend and web Docker images
- push images to Azure Container Registry
- deploy the backend to Azure Container Apps or Azure App Service for Containers
- deploy the frontend to Azure Static Web Apps or Azure App Service
- run database migrations against Azure Database for PostgreSQL after review
- read deployment credentials from GitHub Secrets
- read runtime secrets from Azure Key Vault
- require manual approval before any production-like deployment

This repository does not include an active Azure deployment workflow. Any future workflow should be clearly separated from CI, use placeholders until real credentials exist, and avoid automatic public deployment from every push.

Deployment workflows must not print secrets, commit credentials, collect real health data, or log raw symptom text.

## Run The Same Commands Locally

Backend:

```powershell
cd D:\Matritto\backend
python -m pip install -r requirements.txt
python -m pytest
python -m app.evaluation.rag_eval_runner
python -m app.evaluation.rag_eval_runner --compare
python -m app.evaluation.answer_eval_runner
python -m app.ml.intent_classifier.train_intent_classifier
python -m app.evaluation.nlp_eval_runner
```

Web:

```powershell
cd D:\Matritto\web
npm ci
npm test
npm run build
```

Docker build checks:

```powershell
cd D:\Matritto
docker build -t matritto-backend-ci ./backend
docker build -t matritto-web-ci --build-arg VITE_MATRITTO_API_BASE_URL=http://127.0.0.1:8000 ./web
```

## Trigger Rules

The workflow runs on:

- Pull requests.
- Pushes to `main`.

No CI step requires paid services, external LLMs, real secrets, or a vector database.
