# Matritto Backend

FastAPI backend scaffold for Matritto, an AI + RAG + ML pregnancy guidance system focused on trusted educational guidance, practical next steps, and medical safety boundaries.

## Run Locally

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The default local database is SQLite at `sqlite:///./matritto.db`. You can set `DATABASE_URL` for a different database URL. Optional PostgreSQL readiness uses SQLAlchemy URLs such as `postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto`.

For the Phase 10 web prototype, CORS defaults to `http://localhost:5173` and `http://127.0.0.1:5173`. Set `CORS_ALLOWED_ORIGINS` as a comma-separated list to change local allowed origins.

Set `RAG_RETRIEVAL_STRATEGY` to choose local retrieval:

- `keyword`
- `bm25`
- `hybrid` default

## Initialize Database

The app creates tables on startup for local development. For migration-driven setup, run Alembic from the repository root:

```powershell
cd D:\Matritto
python -m alembic upgrade head
```

## Run Tests

```powershell
cd backend
pytest
```

Tests use an in-memory SQLite database override.

## Docker

From the repository root:

```powershell
docker build -t matritto-backend:local ./backend
docker compose up -d matritto-backend
```

The backend container exposes FastAPI on host port `8000`. Docker Compose uses `sqlite:////data/matritto.db` with a named volume for local demo persistence. See `docs/DEPLOYMENT_DOCKER.md` for the full stack runbook.

The optional Compose PostgreSQL profile starts a local Postgres service for migration and startup checks:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d --build
```

SQLite remains the default demo path.

## Endpoints

- `GET /health`
- `POST /onboarding/profile`
- `POST /checkins/daily`
- `POST /symptoms/explain`
- `POST /chat/ask`
- `POST /recommendations/next-best-action`
- `POST /daily-brief`
- `POST /visit-prep`
- `POST /weekly-summary`
- `POST /privacy/consent/grant`
- `POST /privacy/consent/revoke`
- `GET /privacy/consent/{user_id}`
- `GET /privacy/consent/{user_id}/{consent_type}`
- `POST /privacy/export`
- `POST /privacy/export/{request_id}/complete`
- `POST /privacy/delete`
- `POST /privacy/delete/{request_id}/complete`

## RAG Evaluation

Run the deterministic RAG evaluation fixture set:

```powershell
python -m app.evaluation.rag_eval_runner
```

The runner reports overall and per-category route, topic, urgency, source-type, journey-stage, and region match rates.

Compare local retrieval strategies:

```powershell
python -m app.evaluation.rag_eval_runner --strategy keyword
python -m app.evaluation.rag_eval_runner --strategy bm25
python -m app.evaluation.rag_eval_runner --strategy hybrid
python -m app.evaluation.rag_eval_runner --compare
```

## Answer Evaluation

Run deterministic answer-quality checks:

```powershell
python -m app.evaluation.answer_eval_runner
python -m app.evaluation.answer_eval_runner --json
```

The runner reports disclaimer presence, citation coverage, source-label completeness, blocked phrase absence, urgent escalation, crisis support wording, development-status visibility, and a groundedness proxy. It calls existing services and does not use an external LLM.

## NLP Classifier

Train the deterministic local intent and safety classifier:

```powershell
python -m app.ml.intent_classifier.train_intent_classifier
```

Run the NLP eval runner:

```powershell
python -m app.evaluation.nlp_eval_runner
python -m app.evaluation.nlp_eval_runner --json
```

The classifier uses TF-IDF plus Logistic Regression. It is advisory only: SafetyRouter remains final authority for urgent and emotional crisis routing.

## Notes

This scaffold uses deterministic local logic and citation-linked development summaries. It is not production medical guidance and must be reviewed against trusted sources before release.

## Privacy Notes

- Free-text storage uses redacted fields.
- Analytics events are stored separately from health records.
- Daily brief, visit prep, and weekly summary generated outputs are persisted with redacted stored fields where user-entered text may appear.
- Export endpoints create request records and can complete deterministic local JSON snapshots.
- Deletion endpoints create request records and can complete local scopes: `full_account`, `health_records_only`, `chat_history_only`, and `analytics_only`.
- Consent routes expose grant, revoke, active-check, and active-list operations.
- Analytics rejects nested blocked health-like keys and unsupported event names.

## Source Registry

The local source registry is `app/rag/source_registry.json`. It stores source metadata and citation references only. Official source content still needs review and safe summary creation before production use.

## Seed Corpus Format

Seed chunks live in `app/rag/seed_corpus/` and use YAML-like frontmatter followed by a short paraphrased summary:

```yaml
---
chunk_id: appointment_prep_questions_001
source_id: seed-appointment-prep
title: Questions to bring to a visit
topic: appointment_prep
journey_stage: pregnancy
urgency: routine
trimester: all
week_start: 1
week_end: 42
language: en
region: UK
reviewed_status: needs_review
content_status: placeholder_summary
summary_type: development_paraphrase
---
```

Ingestion validates this metadata against the source registry, enriches chunks with citation labels and URLs, and excludes retired content from active retrieval.

## Retrieval Strategies

Phase 6 adds swappable local retrieval under `app/retrieval/`:

- Keyword retrieval preserves the original deterministic baseline.
- BM25 retrieval adds local lexical scoring with no network calls.
- Hybrid retrieval combines BM25, keyword overlap, and metadata signals for topic, urgency, journey stage, region, week relevance, and review/content status.
- The vector-ready retriever is a clear interface stub and does not add embeddings or a vector database.
