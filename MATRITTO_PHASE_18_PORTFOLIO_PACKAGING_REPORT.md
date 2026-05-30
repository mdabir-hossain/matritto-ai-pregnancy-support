# Matritto Phase 18 Portfolio Packaging Report

## Summary

Phase 18 packaged Matritto as a recruiter-ready AI engineering portfolio project. The work focused on README polish, architecture diagrams, case-study storytelling, screenshot instructions, demo scripting, release readiness, and LinkedIn/project positioning.

No product behavior, safety routing, answer generation, RAG logic, persistence logic, or frontend flow was changed.

The fictional 28-week UK reduced-movement flow remains the anchor demo.

## Files Changed

Created:

- `docs/RECRUITER_DEMO_SCRIPT.md`
- `docs/GITHUB_RELEASE_CHECKLIST.md`
- `docs/LINKEDIN_PROJECT_POST_DRAFT.md`
- `docs/screenshots/README.md`
- `MATRITTO_PHASE_18_PORTFOLIO_PACKAGING_REPORT.md`

Modified:

- `README.md`
- `docs/ARCHITECTURE.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## README Updates

README was rewritten into a recruiter-first entry point with:

- one-line project summary
- educational-support disclaimer
- 60-second overview
- core demo flow
- architecture and deployment diagrams
- AI engineering highlights
- RAG and retrieval strategy
- safety and guardrails
- evaluation results
- Docker/PostgreSQL/CI readiness
- local and Docker run instructions
- screenshot TODO section
- links to deeper docs
- honest limitations

The README does not claim production readiness, real authentication, external LLM usage, vector database usage, clinician-reviewed production content, or cloud deployment.

## Architecture Diagram Updates

`docs/ARCHITECTURE.md` now includes:

- AI request architecture diagram from React web through SafetyRouter, NLP, RAG, EvidenceRanker, generator, ResponseValidator, and persistence.
- Supporting-services diagram for source registry, recommendations, consent, data rights, analytics, audit, and evaluation runners.
- Deployment architecture diagram for browser, Nginx web container, FastAPI backend container, SQLite/PostgreSQL paths, and GitHub Actions CI.

README includes compact versions of the request and deployment diagrams.

## Portfolio Case Study Updates

`docs/PORTFOLIO_CASE_STUDY.md` was rewritten with:

- stronger opening summary
- what was built
- why it matters
- system architecture
- AI safety architecture
- RAG design
- evaluation design
- Docker/PostgreSQL/CI work
- demo walkthrough
- screenshot TODO list
- limitations
- next steps

Tone was kept professional and recruiter-friendly without exaggerating clinical or production readiness.

## Screenshot Status

Screenshots are not available in this environment.

Browser automation was not callable through the available tool interface, and no manually captured screenshots were present.

Actions taken:

- Added `docs/screenshots/README.md` as a placeholder note.
- Updated `docs/SCREENSHOT_CHECKLIST.md` with exact expected filenames and Phase 18 fallback status.
- Added screenshot TODO references in README and case study.

No report or README section claims screenshots are included.

Expected future screenshot filenames:

- `01_demo_top_backend_connected.png`
- `02_ask_red_answer_card.png`
- `03_explain_simply.png`
- `04_timeline_saved_concern.png`
- `05_visit_prep_summary.png`
- `06_mobile_layout.png`

## Recruiter Demo Script Updates

Created `docs/RECRUITER_DEMO_SCRIPT.md` with:

- 2-minute demo script
- 5-minute technical walkthrough
- AI engineering interview talking points
- explanation for no external LLM
- explanation for deferring vector DB
- safety, RAG, evaluation, Docker, PostgreSQL, and CI talking points
- honest limitations to mention

## GitHub Readiness Checklist

Created `docs/GITHUB_RELEASE_CHECKLIST.md` with checks for:

- secrets and environment files
- generated artifacts
- safety and privacy
- screenshots
- README and docs
- verification commands
- CI status
- source and license review
- future issue list

## LinkedIn Draft Status

Created `docs/LINKEDIN_PROJECT_POST_DRAFT.md`.

The draft frames Matritto as a mature AI engineering portfolio project focused on RAG, safety, evaluation, Docker, PostgreSQL readiness, CI, and product judgment. It explicitly avoids clinical readiness claims.

## Verification Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 3.64s`.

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

Result:

- intent accuracy `0.9737`
- macro F1 `0.9524`
- safety route accuracy `1.0`
- urgent recall `1.0`
- emotional crisis recall `1.0`
- known `partner_support-010` intent miss remains with routine safety route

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

Result:

- backend image built
- web image built
- backend became healthy
- `/health` returned `{"status":"ok","service":"matritto-backend"}`
- frontend returned `200`
- stack stopped cleanly

Optional PostgreSQL profile:

```powershell
cd D:\Matritto
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d matritto-backend matritto-web
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose --profile postgres down
```

Result:

- PostgreSQL became healthy.
- Alembic used `PostgresqlImpl`.
- Backend became healthy.
- `/health` returned `{"status":"ok","service":"matritto-backend"}`.
- Frontend returned `200`.
- Stack stopped cleanly.

Banned descriptor scan:

Result: no matches after excluding generated dependency, build, cache, and bytecode folders.

## Safety And Privacy Preservation

- SafetyRouter and ResponseValidator logic were not changed.
- Reduced baby movement routing was not changed.
- Explain Simply behavior was not changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.
- Source labels remain metadata-first.
- Screenshot docs require fictional data only and prohibit raw retrieved chunks.

## Limitations

- Screenshots still need to be captured manually or in a browser-enabled environment.
- Matritto remains a local educational-support prototype.
- No real authentication exists.
- No cloud deployment exists.
- PostgreSQL profile remains local readiness scaffolding only.
- No clinician-reviewed production content exists.
- Evaluation remains deterministic regression coverage, not proof of clinical correctness.

## Recommended Phase 19 Next Steps

- Azure deployment plan.
- Optional hosted demo decision.
- Production-auth design continuation.
- Optional LLM-provider design without enabling paid APIs by default.
- Final screenshot capture and README image embedding after safe fictional captures exist.
