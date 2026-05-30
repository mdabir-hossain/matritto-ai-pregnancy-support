# Matritto

Matritto is a local AI + RAG + NLP pregnancy-guidance prototype that shows how to build safety-aware educational support, appointment preparation, and privacy-conscious persistence without an external LLM.

> Matritto provides educational support only and does not replace medical advice.

## 60-Second Summary

Pregnancy guidance apps can be noisy, generic, or vague exactly when a user needs clear next steps. Matritto demonstrates a safer AI product architecture around one portfolio-ready scenario: a fictional 28-week pregnant mother in the UK asks, "My baby is moving less today. What should I do?"

The system routes the concern urgent/red, returns structured guidance, shows metadata-first source labels, preserves urgency in Explain Simply, saves the concern to Timeline, and includes it in Visit Prep.

This is a recruiter-facing engineering project, not a production medical product.

## Core Demo Flow

1. Onboarding creates a fictional 28-week UK demo profile.
2. Daily Guidance shows journey-aware guidance for the same profile.
3. Ask Matritto answers: "My baby is moving less today. What should I do?"
4. SafetyRouter classifies the concern as urgent/red.
5. The answer card shows what to do now, when to get help, questions to ask, and source labels.
6. Explain Simply keeps the urgent message and "Do not wait" wording.
7. Save to Timeline stores the concern in privacy-safe redacted persistence.
8. Timeline supports review, edit, and delete with confirmation.
9. Visit Prep includes the saved concern in a concise care-ready summary.

## Architecture

```text
User / React Web Prototype
|
FastAPI API
|
SafetyRouter
|
IntentClassifierService
|
RAGService + Hybrid Retrieval
|-- Keyword baseline
|-- BM25 baseline
`-- Metadata signals
|
EvidenceRanker
|
SafeStructuredAnswerGenerator
|
ResponseValidator
|
Structured Answer Card
|
Timeline + Visit Prep + Privacy-Safe Persistence
```

Deployment shape:

```text
Browser
|
Nginx static web container
|
FastAPI backend container
|
+-- SQLite default named volume
`-- Optional PostgreSQL Docker Compose profile
|
GitHub Actions CI
|-- backend tests
|-- RAG eval
|-- answer eval
|-- NLP eval
|-- web tests/build
`-- Docker image build checks
```

## AI Engineering Highlights

- Rules-first SafetyRouter for urgent pregnancy red flags and emotional-crisis language.
- Advisory NLP intent and safety classifier using local TF-IDF plus Logistic Regression.
- Metadata-aware RAG over local source-linked development summaries.
- Hybrid retrieval combining keyword, BM25, topic, urgency, stage, region, week, and review-status signals.
- EvidenceRanker to prioritize relevant source metadata before answer generation.
- Deterministic structured answer generator with a provider-agnostic path for future LLM work.
- ResponseValidator as the final safety gate for disclaimers, escalation wording, blocked diagnosis/reassurance phrases, and unsafe minimization.
- Deterministic evaluation runners for RAG retrieval, answer quality, and NLP classification.

## RAG And Retrieval

Matritto uses local Markdown development summaries linked to a metadata-first source registry. Source labels include citation label, citation URL, publisher, region, evidence level, review status, content status, and summary type.

Retrieval strategies:

- `keyword`: deterministic token-overlap baseline.
- `bm25`: local lexical scoring baseline.
- `hybrid`: default strategy combining BM25, keyword overlap, and metadata signals.
- `vector_ready`: explicit interface stub for future vector retrieval.

Vector search is intentionally deferred until source registry quality, chunk metadata, and evaluation fixtures are stable enough to make vector retrieval meaningful.

## Safety And Guardrails

Matritto must not diagnose, say symptoms are harmless, say everything is normal, replace clinician advice, recommend medication changes, or minimize urgent symptoms.

Current controls:

- SafetyRouter runs before retrieval and answer generation.
- Reduced baby movement routes urgent/red.
- Explain Simply reuses the same safety path and does not soften urgent escalation.
- ResponseValidator checks every generated sensitive response.
- Source labels are metadata-first and do not expose raw retrieved chunks.
- Timeline audit events are metadata-only.
- Free-text persistence uses redacted fields where storage is needed.

## Evaluation Results

Latest Phase 20 verification:

- Backend tests: `165 passed`.
- RAG hybrid eval: 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at `1.0`.
- RAG comparison: keyword and hybrid all current metrics at `1.0`; BM25 keeps the known `urgent-003` topic/source-type miss.
- Answer eval: 30 cases, all current rates at `1.0`.
- NLP eval: intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`.
- Web tests: 1 test file, 4 tests passed.
- Docker default stack: backend health and frontend checks passed.
- Optional PostgreSQL profile: migration and backend/frontend health checks passed.

Known NLP limitation: `partner_support-010` predicts `appointment_prep` instead of `partner_support`, while safety route remains `routine`.

## Docker, PostgreSQL, And CI

- SQLite remains the default local/demo database.
- Docker Compose runs the FastAPI backend and static Vite/React web app.
- Optional PostgreSQL readiness is available through the Docker Compose `postgres` profile.
- Alembic migrations run against SQLite or the optional PostgreSQL profile.
- GitHub Actions CI runs backend tests, RAG eval, answer eval, NLP train/eval, web tests/build, and Docker image build validation.

CI and Docker are readiness scaffolding. They do not make Matritto production-ready.

## Cloud/Azure Readiness

Azure deployment is planned but not implemented. The recommended future path would use Azure Container Registry, Azure Container Apps or App Service, Azure Database for PostgreSQL, Azure Key Vault, Azure Monitor, and GitHub Actions with manual approval.

A public hosted demo is intentionally deferred until safety, privacy, authentication, content review, and logging controls are stronger. For now, the Docker local demo plus portfolio docs is the safer review path.

See [Azure deployment plan](docs/AZURE_DEPLOYMENT_PLAN.md), [hosted demo decision](docs/HOSTED_DEMO_DECISION.md), [Azure architecture](docs/AZURE_ARCHITECTURE.md), and [Azure cost/risk notes](docs/AZURE_COST_AND_RISK_NOTES.md).

## Run Locally

Backend:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Web:

```powershell
cd web
npm install
npm run dev
```

Open:

```text
http://127.0.0.1:5173
```

The web client uses `VITE_MATRITTO_API_BASE_URL`, defaulting to `http://localhost:8000`.

## Run With Docker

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

Optional PostgreSQL profile:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d --build matritto-backend matritto-web
```

Return to SQLite-only demo mode:

```powershell
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose down
docker compose up -d --build
```

## Run Evaluations

```powershell
cd backend
python -m pytest
python -m app.evaluation.rag_eval_runner
python -m app.evaluation.rag_eval_runner --compare
python -m app.evaluation.answer_eval_runner
python -m app.ml.intent_classifier.train_intent_classifier
python -m app.evaluation.nlp_eval_runner
```

Web:

```powershell
cd web
npm test
npm run build
```

## Screenshots

Screenshots are not included yet. Use [docs/SCREENSHOT_CHECKLIST.md](docs/SCREENSHOT_CHECKLIST.md) to capture the fictional demo flow safely.

Expected filenames:

- `docs/screenshots/01_demo_top_backend_connected.png`
- `docs/screenshots/02_ask_red_answer_card.png`
- `docs/screenshots/03_explain_simply.png`
- `docs/screenshots/04_timeline_saved_concern.png`
- `docs/screenshots/05_visit_prep_summary.png`
- `docs/screenshots/06_mobile_layout.png`

## License

Repository code is licensed under the [MIT License](LICENSE). Matritto's source summaries are development paraphrases and require content/license review before production use; see [license and content notes](docs/LICENSE_AND_CONTENT_NOTES.md).

Matritto is educational support only, not production medical software or a medical device.

## Deeper Docs

- [Portfolio case study](docs/PORTFOLIO_CASE_STUDY.md)
- [Recruiter demo script](docs/RECRUITER_DEMO_SCRIPT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API spec](docs/API_SPEC.md)
- [RAG system design](docs/RAG_SYSTEM_DESIGN.md)
- [Safety and medical boundaries](docs/SAFETY_AND_MEDICAL_BOUNDARIES.md)
- [Privacy-first architecture](docs/PRIVACY_FIRST_ARCHITECTURE.md)
- [Auth/security design](docs/AUTH_SECURITY_DESIGN.md)
- [Threat model](docs/THREAT_MODEL.md)
- [Docker deployment guide](docs/DEPLOYMENT_DOCKER.md)
- [CI/CD](docs/CI_CD.md)
- [Azure deployment plan](docs/AZURE_DEPLOYMENT_PLAN.md)
- [Hosted demo decision](docs/HOSTED_DEMO_DECISION.md)
- [Azure architecture](docs/AZURE_ARCHITECTURE.md)
- [Azure cost and risk notes](docs/AZURE_COST_AND_RISK_NOTES.md)
- [Environment and secrets](docs/ENVIRONMENT_AND_SECRETS.md)
- [GitHub release checklist](docs/GITHUB_RELEASE_CHECKLIST.md)
- [GitHub first push guide](docs/GITHUB_FIRST_PUSH_GUIDE.md)
- [GitHub repository metadata](docs/GITHUB_REPO_METADATA.md)
- [License and content notes](docs/LICENSE_AND_CONTENT_NOTES.md)
- [LinkedIn project post draft](docs/LINKEDIN_PROJECT_POST_DRAFT.md)

## Limitations

- Not production-ready.
- No real authentication or verified identity provider.
- No external LLM.
- No vector database.
- No clinician-reviewed production content.
- No production cloud deployment.
- No production secret management, monitoring, backup, retention, or audit governance.
- SQLite is the default local/demo database; PostgreSQL is optional local readiness scaffolding.
- Deterministic evaluations are regression checks, not proof of clinical correctness.
- The web demo uses fictional pre-filled values and must not be used with real health data.
