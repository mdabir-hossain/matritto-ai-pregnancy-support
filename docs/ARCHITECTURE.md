# Architecture

## Backend-First MVP

Matritto begins as a modular FastAPI backend so Android, iOS, and web clients can consume the same guidance APIs.

## Phase 10 Web Prototype

The first visible client is a lightweight Vite + React + TypeScript prototype under `web/`. It consumes the existing deterministic backend and demonstrates onboarding, daily guidance, Ask Matritto, symptom explanation, and visit preparation. It does not add an external LLM, paid API, vector database, analytics logging, or client-side storage of user-entered health text.

## AI Request Architecture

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

Supporting services:

```text
FastAPI Backend
|-- User Context Builder
|-- Source Registry
|-- Recommendation Service
|-- Consent Service
|-- Data Rights Service
|-- Analytics Service
|-- AuditLogService
|-- RAG Evaluation Runner
|-- Answer Evaluation Runner
`-- NLP Evaluation Runner
```

## Deployment Architecture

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

## Layers

- API routes validate requests and return structured JSON.
- Service layer contains pregnancy stage, safety, RAG, orchestration, and recommendations.
- RAG layer loads seed corpus and metadata, then uses the configured retrieval strategy.
- Retrieval strategies include keyword, BM25, hybrid, and a vector-ready interface stub.
- Evaluation includes retrieval metrics and deterministic answer-quality proxy checks.
- NLP classification provides advisory intent, topic, and safety-route predictions for retrieval support.
- Source registry stores citation metadata and review status for candidate trusted sources.
- ML layer contains baseline feature and ranking logic.
- Safety layer controls red-flag and emotional crisis paths.
- Persistence layer stores privacy-aware records with redacted free text and separate analytics identifiers.

## Database Architecture

- SQLModel models define the table layer.
- SQLite is the default local database through `DATABASE_URL`.
- Optional PostgreSQL readiness is available through SQLAlchemy's `postgresql+psycopg` driver and the Docker Compose `postgres` profile.
- Alembic contains a manual initial migration for Phase 3 tables and a Phase 8 migration for daily brief records.
- Tests override the session dependency with an in-memory SQLite engine.

## Phase 8 API Foundation

- Public consent routes expose grant, revoke, active-list, and active-check behavior.
- Daily brief, visit prep, and weekly summary routes persist generated output with redacted fields where user-entered text may appear.
- Data export completion writes a deterministic local JSON snapshot using redacted stored data.
- Data deletion completion applies local scopes for full account, health records, chat history, or analytics data while preserving deletion request lineage.
- Analytics uses an event-name allowlist and nested blocked-key checks to avoid raw health text.

## Retrieval Architecture

- `RAG_RETRIEVAL_STRATEGY` selects `keyword`, `bm25`, or `hybrid`.
- `hybrid` is the default local strategy because it combines lexical retrieval with metadata signals.
- The vector-ready interface exists for a later retrieval upgrade but does not use embeddings or a vector database.
- The evaluation runner can compare all local strategies against the same fixture.

## Answer Evaluation Architecture

- `answer_eval_runner.py` calls the existing AIOrchestrator instead of duplicating answer generation.
- It checks disclaimer presence, citation coverage, source-label completeness, blocked phrase absence, escalation wording, development-status visibility, and a groundedness proxy.
- The groundedness proxy is deterministic and auditable; it is not a substitute for clinician review or future semantic evaluation.

## NLP Classifier Architecture

- Phase 9 trains local TF-IDF plus Logistic Regression pipelines for intent labels and safety-route labels.
- The saved artifact is `backend/app/ml/artifacts/intent_safety_classifier.joblib`.
- Metrics are saved under `backend/app/ml/reports/`.
- `IntentClassifierService` loads the artifact when present and falls back to deterministic keyword rules when missing.
- SafetyRouter remains final authority for urgent and emotional crisis routing. Model-only urgent or crisis concern can lift routine handling to caution, but cannot downgrade explicit SafetyRouter decisions.

## Replacement Points

- Hybrid retrieval can later be compared with vector retrieval behind the vector-ready interface.
- Template responses can be replaced by an LLM provider behind safety validation.
- Rule-based recommendations can be replaced by trained models.
- Development summaries can be replaced by reviewed trusted-source summaries.
- SQLite can be replaced by a production database using the same session dependency. The current PostgreSQL profile is local readiness scaffolding, not a production database deployment.
- External LLM use remains deferred until retrieval and answer-quality evaluation are stable.
