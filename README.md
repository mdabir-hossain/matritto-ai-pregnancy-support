# Matritto

Matritto is a local AI + ML + RAG + NLP pregnancy-guidance prototype that shows how to build safety-aware educational support, appointment preparation, and privacy-conscious persistence without requiring an external LLM.

> Matritto provides educational support only and does not replace medical advice.

## 60-Second Summary

Pregnancy guidance apps can be noisy, generic, or vague exactly when a user needs clear next steps. Matritto demonstrates a safer AI product architecture around one portfolio-ready scenario: a fictional 28-week pregnant mother in the UK asks, "My baby is moving less today. What should I do?"

The system routes the concern urgent/red, returns structured guidance, shows metadata-first source labels, preserves urgency in Explain Simply, saves the concern to Timeline, and includes it in Visit Prep.

This is a recruiter-facing engineering project, not a production medical product.

Phase 23.5 polishes that showcase into a more screenshot-ready product demo: the week-28 due date is generated dynamically, the hero and walkthrough are tighter, the urgent answer card has clearer hierarchy, Timeline can show a user-confirmed demo concern, Visit Prep receives stronger risk/source context, and the technical proof/evidence sections read as responsible engineering checks rather than clinical claims.

Phase 24 adds an optional local Ollama experiment behind `LLM_PROVIDER=ollama`. Deterministic generation remains the default; Ollama is used only when explicitly configured, requests structured JSON through the backend, and falls back safely when Ollama is unavailable, the model is missing, JSON parsing fails, or safety validation rejects the output.

## Core Demo Flow

1. Onboarding creates a fictional UK demo profile whose due date is recalculated so it stays at week 28.
2. Daily Guidance shows journey-aware guidance for the same profile.
3. Ask Matritto answers: "My baby is moving less today. What should I do?"
4. SafetyRouter classifies the concern as urgent/red.
5. The answer card makes the urgent key message and "what to do now" section most prominent, then shows supporting sections and source labels.
6. Explain Simply keeps the urgent message and "Do not wait" wording.
7. Save to Timeline stores the concern in privacy-safe redacted persistence.
8. Timeline supports review, edit, and delete with confirmation.
9. Visit Prep includes the saved concern or latest answer context in a concise care-ready summary.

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
LLM Provider Boundary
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
- Deterministic adaptive answer composer with a provider-agnostic LLM boundary, optional local Ollama comparison, and safe fallback.
- ResponseValidator as the final safety gate for disclaimers, escalation wording, blocked diagnosis/reassurance phrases, and unsafe minimization.
- Deterministic evaluation runners for RAG retrieval, answer quality, and NLP classification.

## RAG And Retrieval

Matritto uses local Markdown development summaries linked to a metadata-first source registry. Source labels include citation label, citation URL, publisher, region, evidence level, review status, content status, and summary type.

Phase 22 expands the local development corpus across pregnancy planning, early pregnancy, birth preparation, nutrition, emotional wellbeing, appointment preparation, postpartum recovery, feeding support, newborn sleep, baby urgent-care style routing, family support, UK context, and Bangladesh fallback context. These summaries remain short development paraphrases requiring review.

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

Latest Phase 24 verification:

- Backend tests: `182 passed`.
- RAG hybrid eval: 58 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at `1.0`.
- RAG comparison: hybrid and BM25 all current metrics at `1.0`; keyword keeps documented lexical baseline misses without urgent-route regression.
- Answer eval: 47 cases, all current rates at `1.0`, including source governance status, section, answer-style, escalation, and blocked-phrase checks.
- NLP eval: 58 cases, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`, intent accuracy `0.9828`, macro F1 `0.9841`.
- Local LLM comparison: 12 deterministic cases passed; 12 Ollama cases using `qwen2.5-coder:7b` passed with JSON parsing successful and one validator correction.
- Web tests: 1 test file, 5 tests passed.
- Web build: Vite production build completed successfully.
- Docker smoke-test status is recorded in the Phase 24 report.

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
python -m app.evaluation.local_llm_answer_comparison_runner --provider deterministic
```

Optional local Ollama comparison, if Ollama is running and the model is installed:

```powershell
ollama list
$env:LLM_PROVIDER="ollama"
$env:OLLAMA_MODEL="qwen2.5-coder:7b"
python -m app.evaluation.local_llm_answer_comparison_runner --provider ollama
$env:LLM_PROVIDER="deterministic"
```

Ollama is local, optional, and off by default. Do not use real health data for local LLM experiments, and do not commit real `.env` files.

Web:

```powershell
cd web
npm test
npm run build
```

## Screenshots

Screenshots are not included yet. Use [docs/SCREENSHOT_CHECKLIST.md](docs/SCREENSHOT_CHECKLIST.md) to capture the fictional Phase 23.5 demo flow safely.

Expected filenames:

- `docs/screenshots/01_recruiter_demo_hero.png`
- `docs/screenshots/02_safety_critical_answer_card.png`
- `docs/screenshots/03_explain_simply_accessibility.png`
- `docs/screenshots/04_ai_pipeline_technical_proof.png`
- `docs/screenshots/05_timeline_journey_memory.png`
- `docs/screenshots/06_visit_prep_care_summary.png`
- `docs/screenshots/07_project_evidence_section.png`
- `docs/screenshots/08_mobile_demo_flow.png`

## License

Repository code is licensed under the [MIT License](LICENSE). Matritto's source summaries are development paraphrases and require content/license review before production use; see [license and content notes](docs/LICENSE_AND_CONTENT_NOTES.md).

Matritto is educational support only, not production medical software or a medical device.

## Deeper Docs

- [Portfolio case study](docs/PORTFOLIO_CASE_STUDY.md)
- [Recruiter demo script](docs/RECRUITER_DEMO_SCRIPT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API spec](docs/API_SPEC.md)
- [RAG system design](docs/RAG_SYSTEM_DESIGN.md)
- [LLM provider design](docs/LLM_PROVIDER_DESIGN.md)
- [Ollama local provider experiment](docs/OLLAMA_LOCAL_PROVIDER_EXPERIMENT.md)
- [Answer quality roadmap](docs/ANSWER_QUALITY_ROADMAP.md)
- [Observability and evaluation](docs/OBSERVABILITY_AND_EVALUATION.md)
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
- No paid/cloud LLM.
- Optional local Ollama experiment is off by default.
- No vector database.
- No clinician-reviewed production content.
- No production cloud deployment.
- No production secret management, monitoring, backup, retention, or audit governance.
- SQLite is the default local/demo database; PostgreSQL is optional local readiness scaffolding.
- Deterministic evaluations are regression checks, not proof of clinical correctness.
- The web demo uses fictional pre-filled values and must not be used with real health data.
