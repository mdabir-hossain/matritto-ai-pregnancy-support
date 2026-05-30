# Codex Execution Report

## Date and Time

2026-05-24 11:40:06 +01:00

## Repo State Before Work

- Workspace path: `D:\Matritto`
- Initial repository contents: empty workspace.
- Git state: not a git repository at start.
- Implementation assumption: build a fresh backend-first scaffold with deterministic local behavior and Markdown documentation.

## Completed Phases

- Phase 1: Product planning documents completed.
- Phase 2: RAG system design completed.
- Phase 3: ML personalization plan completed.
- Phase 4: AI orchestration plan completed.
- Phase 5: Safety and privacy documents completed.
- Phase 6: Architecture, API, data model, and roadmap documents completed.
- Phase 7: FastAPI backend scaffold completed.
- Phase 8: API endpoints completed.
- Phase 9: Placeholder seed corpus completed.
- Phase 10: Tests completed and run.
- Phase 11: Root README completed.
- Phase 12: Execution report completed.

## Files Created or Modified

### Root

- `README.md`
- `.gitignore`

### Documentation

- `docs/PRODUCT_STRATEGY.md`
- `docs/COMPETITOR_GAP_ANALYSIS.md`
- `docs/USP_AND_POSITIONING.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/ML_PERSONALIZATION_PLAN.md`
- `docs/AI_ORCHESTRATION_PLAN.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/API_SPEC.md`
- `docs/IMPLEMENTATION_ROADMAP.md`
- `docs/CODEX_EXECUTION_REPORT.md`

### Backend

- `backend/README.md`
- `backend/requirements.txt`
- `backend/.env.example`
- `backend/app/main.py`
- `backend/app/core/config.py`
- `backend/app/core/logging.py`
- `backend/app/core/safety_constants.py`
- `backend/app/schemas/common.py`
- `backend/app/schemas/onboarding.py`
- `backend/app/schemas/checkin.py`
- `backend/app/schemas/symptom.py`
- `backend/app/schemas/chat.py`
- `backend/app/schemas/recommendation.py`
- `backend/app/schemas/daily_brief.py`
- `backend/app/schemas/visit_prep.py`
- `backend/app/schemas/weekly_summary.py`
- `backend/app/services/pregnancy_stage_service.py`
- `backend/app/services/safety_router.py`
- `backend/app/services/rag_service.py`
- `backend/app/services/retrieval_service.py`
- `backend/app/services/evidence_ranker.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/recommendation_service.py`
- `backend/app/services/daily_brief_service.py`
- `backend/app/services/visit_prep_service.py`
- `backend/app/services/weekly_summary_service.py`
- `backend/app/rag/metadata.py`
- `backend/app/rag/chunking.py`
- `backend/app/rag/ingestion.py`
- `backend/app/ml/feature_builder.py`
- `backend/app/ml/next_best_action_baseline.py`
- `backend/app/ml/content_ranker_baseline.py`
- `backend/app/ml/churn_risk_baseline.py`
- `backend/app/api/routes/health.py`
- `backend/app/api/routes/onboarding.py`
- `backend/app/api/routes/checkins.py`
- `backend/app/api/routes/symptoms.py`
- `backend/app/api/routes/chat.py`
- `backend/app/api/routes/recommendations.py`
- `backend/app/api/routes/daily_brief.py`
- `backend/app/api/routes/visit_prep.py`
- `backend/app/api/routes/weekly_summary.py`
- Package `__init__.py` files.

### Seed Corpus

- `backend/app/rag/seed_corpus/pregnancy_warning_signs.md`
- `backend/app/rag/seed_corpus/pregnancy_week_guidance.md`
- `backend/app/rag/seed_corpus/symptom_guidance.md`
- `backend/app/rag/seed_corpus/appointment_prep.md`
- `backend/app/rag/seed_corpus/nutrition_basics.md`
- `backend/app/rag/seed_corpus/postpartum_basics.md`

### Tests

- `backend/app/tests/test_health.py`
- `backend/app/tests/test_pregnancy_stage_service.py`
- `backend/app/tests/test_safety_router.py`
- `backend/app/tests/test_evidence_ranker.py`
- `backend/app/tests/test_rag_service.py`
- `backend/app/tests/test_recommendation_service.py`
- `backend/app/tests/test_ai_orchestrator.py`
- `backend/app/tests/test_visit_prep.py`

## Tests Run and Results

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
11 passed in 0.35s
```

Notes:

- `python` and `py` were not available on PATH.
- The Codex bundled Python runtime was used.
- Dependencies were installed into the bundled runtime with `pip install -r requirements.txt`.

## Copy and Safety Checks

- Repository scan for the prohibited positioning word returned no matches.
- Seed corpus files include explicit placeholder-review warnings.
- Urgent and emotional crisis routing tests pass.
- AI orchestration avoids diagnosis and uses educational-support wording.

## Known Limitations

- RAG retrieval is keyword/mock retrieval, not vector search.
- Seed corpus is placeholder content and not production-reviewed.
- No persistent database is implemented yet.
- No authentication, consent flow, export, or delete endpoint exists yet.
- No external LLM provider is integrated.
- The response validator is described in docs but not yet implemented as a standalone service.
- API tests currently cover health and service-level behavior; more endpoint tests should be added.

## Medical Safety Limitations

- Matritto is not a doctor and must not be used as a medical device.
- The current corpus is not reviewed clinical content.
- Safety routing is rules-first and should be expanded with clinician-reviewed test cases.
- Red-flag detection should be evaluated for synonyms, misspellings, multilingual inputs, and regional escalation wording.
- Production release requires medical, legal, privacy, and content governance review.

## Next Recommended Implementation Steps

1. Add endpoint-level tests for all POST routes.
2. Implement a response validator service that blocks diagnosis, absolute reassurance, and unsupported clinical claims.
3. Add persistent storage models and migrations.
4. Replace seed corpus with reviewed trusted maternal-health sources and real citations.
5. Add structured metadata validation for ingestion.
6. Add vector retrieval behind the current `RAGService` interface.
7. Add privacy flows for export, deletion, and consent.
8. Add a simple web or mobile client consuming the backend APIs.

## Exact Next Codex Prompt for Phase 2

```text
Continue Matritto Phase 2. Start by inspecting the current repo. Add endpoint-level tests for every FastAPI route, then implement a standalone ResponseValidator service that rejects diagnosis, absolute reassurance, missing disclaimer text, and unsupported medical certainty. Wire the validator into AIOrchestrator. Add metadata validation for RAG seed ingestion and create docs/RAG_EVALUATION_PLAN.md with test-query sets, expected source categories, safety-route expectations, and groundedness checks. Keep deterministic local behavior, do not add paid external APIs, avoid the prohibited positioning word, run tests, and update docs/CODEX_EXECUTION_REPORT.md with all changes and the next prompt.
```

# Phase 2 Execution Update

## Date and Time

2026-05-24 11:47:23 +01:00

## Inspection Notes and Assumptions

- The repository contains the Phase 1 FastAPI scaffold, docs, service layer, seed corpus, and initial tests.
- The workspace is still not a git repository.
- Generated Python cache files and `.pytest_cache` exist from test runs and are ignored by `.gitignore`.
- The backend remains deterministic and local-first with no paid external APIs, no vector database, and no external LLM provider.
- The Phase 2 scope is hardening: endpoint tests, response validation, metadata validation, and RAG evaluation design.

## Phase 2 Completed Work

- Added endpoint-level FastAPI TestClient coverage for every route.
- Added ResponseValidator with structured validation result and safe fallback responses.
- Wired ResponseValidator into AIOrchestrator for urgent, emotional crisis, caution, and routine paths.
- Added metadata validation for RAG source records.
- Converted evidence-level metadata from loose numeric values to explicit categories.
- Updated evidence ranking to use category weights.
- Added valid and invalid metadata tests.
- Added response validation tests.
- Added initial RAG evaluation fixture set with 20 queries.
- Added `docs/RAG_EVALUATION_PLAN.md`.
- Updated AI orchestration, RAG system, safety, API, and README docs.
- Re-ran the prohibited-word repository scan with no matches.

## Phase 2 Files Created or Modified

### Created

- `docs/RAG_EVALUATION_PLAN.md`
- `backend/app/services/response_validator.py`
- `backend/app/tests/test_endpoints.py`
- `backend/app/tests/test_response_validator.py`
- `backend/app/tests/test_metadata_validation.py`
- `backend/app/tests/fixtures/rag_eval_queries.json`

### Modified

- `README.md`
- `docs/AI_ORCHESTRATION_PLAN.md`
- `docs/API_SPEC.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `backend/app/rag/metadata.py`
- `backend/app/rag/ingestion.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/evidence_ranker.py`
- `backend/app/tests/test_evidence_ranker.py`

## Tests Run and Results

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
39 passed in 0.44s
```

Coverage added:

- `GET /health`
- `POST /onboarding/profile`
- `POST /checkins/daily`
- `POST /symptoms/explain`
- `POST /chat/ask`
- `POST /recommendations/next-best-action`
- `POST /daily-brief`
- `POST /visit-prep`
- `POST /weekly-summary`
- Invalid or missing due-date handling.
- Urgent symptom routing.
- Emotional crisis routing.
- Routine disclaimer presence.
- Visit-prep response shape.
- Recommendation response shape.

## Known Limitations

- Retrieval is still keyword/mock retrieval over placeholder seed files.
- Metadata validation checks structure and categories, not clinical content quality.
- ResponseValidator is phrase-based and English-only.
- No persistent database, migrations, authentication, consent, export, or delete workflow exists yet.
- No analytics event store exists yet.
- No redacted logging implementation exists yet.

## Safety Limitations

- Matritto is not a doctor and must not diagnose or replace professional medical advice.
- Safety routing is rules-first and should be expanded for synonyms, spelling variation, multilingual inputs, and regional escalation pathways.
- The current content is development placeholder material and must be replaced or reviewed with trusted maternal-health sources before production.
- Production use requires clinician, legal, privacy, and accessibility review.

## Exact Next Codex Prompt for Phase 3

```text
Continue Matritto Phase 3 as a senior backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/PRIVACY_FIRST_ARCHITECTURE.md, docs/DATA_MODEL.md, docs/API_SPEC.md, backend/app/main.py, and backend/app/schemas. Implement persistent privacy-safe data foundations without adding paid external APIs or external LLMs. Add SQLModel or SQLAlchemy setup, Alembic migrations, database config, models for UserProfile, PregnancyProfile, DailyCheckIn, SymptomLog, ChatLog, RecommendationEvent, RAGSource, RetrievedChunk, SafetyRoute, VisitPrep, WeeklySummary, ConsentRecord, DataExportRequest, DataDeletionRequest, and AnalyticsEvent. Add consent-aware create/read flows where appropriate, export/delete service stubs, redacted logging utilities, and tests for models, consent, export/delete stubs, and redaction. Keep deterministic behavior, avoid diagnosis claims, preserve safety routing and ResponseValidator behavior, run the full test suite, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, tests, limitations, and the exact next prompt.
```

# Phase 3 Execution Update

## Date and Time

2026-05-24 11:58:04 +01:00

## Inspection Notes and Assumptions

- The repository contains the Phase 2 implementation with 39 passing tests, ResponseValidator, endpoint tests, RAG metadata validation, and RAG evaluation fixtures.
- The workspace is still not a git repository.
- SQLModel was selected because it fits the existing Pydantic-style request/response layer and keeps SQLite local development simple.
- SQLite is the default local database through `DATABASE_URL=sqlite:///./matritto.db`.
- The app keeps deterministic local behavior and does not add an external LLM, vector database, paid API, or UI.
- Route storage is intentionally light: it stores key records without changing public response shapes.

## Phase 3 Completed Work

- Added SQLModel and Alembic dependencies.
- Added database config and session dependency.
- Added SQLModel table models for user, pregnancy, check-in, symptom, chat, recommendation, RAG, retrieved chunk, safety route, visit prep, weekly summary, consent, export, deletion, and analytics records.
- Added local database initialization on app startup.
- Added manual Alembic initial migration for all Phase 3 tables.
- Verified Alembic migration with `python -m alembic upgrade head`.
- Added deterministic redaction utilities for emails, phone-like values, long numeric IDs, and long text.
- Added consent service with grant, revoke, active-check, and list operations.
- Added data rights service stubs and `/privacy/export` plus `/privacy/delete` endpoints.
- Added analytics service that rejects blocked health-like event property keys.
- Wired lightweight route persistence for onboarding, daily check-ins, symptom explanation, chat, and recommendations.
- Updated API, architecture, data model, privacy, root README, and backend README docs.
- Added focused tests for database models, redaction, consent, data rights, analytics, and privacy endpoints.
- Re-ran the prohibited-word scan with no matches.

## Phase 3 Files Created or Modified

### Created

- `alembic.ini`
- `backend/alembic/env.py`
- `backend/alembic/script.py.mako`
- `backend/alembic/versions/001_initial_privacy_safe_tables.py`
- `backend/app/db/__init__.py`
- `backend/app/db/base.py`
- `backend/app/db/session.py`
- `backend/app/db/init_db.py`
- `backend/app/db/models/__init__.py`
- `backend/app/db/models/user_profile.py`
- `backend/app/db/models/pregnancy_profile.py`
- `backend/app/db/models/daily_checkin.py`
- `backend/app/db/models/symptom_log.py`
- `backend/app/db/models/chat_log.py`
- `backend/app/db/models/recommendation_event.py`
- `backend/app/db/models/rag_source.py`
- `backend/app/db/models/retrieved_chunk.py`
- `backend/app/db/models/safety_route.py`
- `backend/app/db/models/visit_prep.py`
- `backend/app/db/models/weekly_summary.py`
- `backend/app/db/models/consent_record.py`
- `backend/app/db/models/data_export_request.py`
- `backend/app/db/models/data_deletion_request.py`
- `backend/app/db/models/analytics_event.py`
- `backend/app/core/redaction.py`
- `backend/app/schemas/consent.py`
- `backend/app/schemas/data_rights.py`
- `backend/app/services/consent_service.py`
- `backend/app/services/data_rights_service.py`
- `backend/app/services/analytics_service.py`
- `backend/app/api/routes/data_rights.py`
- `backend/app/tests/conftest.py`
- `backend/app/tests/test_redaction.py`
- `backend/app/tests/test_consent_service.py`
- `backend/app/tests/test_data_rights_service.py`
- `backend/app/tests/test_analytics_service.py`
- `backend/app/tests/test_db_models.py`

### Modified

- `.gitignore`
- `README.md`
- `backend/.env.example`
- `backend/README.md`
- `backend/requirements.txt`
- `backend/app/core/config.py`
- `backend/app/main.py`
- `backend/app/api/routes/onboarding.py`
- `backend/app/api/routes/checkins.py`
- `backend/app/api/routes/symptoms.py`
- `backend/app/api/routes/chat.py`
- `backend/app/api/routes/recommendations.py`
- `backend/app/tests/test_endpoints.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Dependency install:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pip install -r requirements.txt
```

Migration verification:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m alembic upgrade head
```

Result:

```text
Running upgrade  -> 001_initial, initial privacy-safe tables
```

Test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
61 passed, 40 warnings in 0.92s
```

Warnings:

- FastAPI `on_event` is deprecated in favor of lifespan handlers.
- `datetime.utcnow()` emits deprecation warnings under the bundled Python runtime.

Copy scan:

- Repository scan for the prohibited product word returned no matches.

## Known Limitations

- Export and deletion endpoints create request records only; they do not yet package exports or execute deletion.
- Consent service exists but has no public API route yet.
- Route persistence is intentionally partial and does not yet cover daily brief, visit prep, or weekly summary storage.
- SQLite is a local default, not a production deployment recommendation by itself.
- Alembic migration is manual rather than autogenerated.
- There is no authentication or authorization layer yet.

## Safety Limitations

- SafetyRouter and ResponseValidator remain rules-first and English-only.
- Stored responses are redacted but still require production access controls, encryption, and retention policy.
- Placeholder seed content is not reviewed clinical guidance.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Privacy Limitations

- Redaction is deterministic and pattern-based; it will not catch every sensitive detail.
- Analytics key blocking is schema-based and should be expanded with event review.
- Export/delete lifecycle records do not yet prove fulfillment.
- Audit logging is planned but not implemented.
- Encryption-at-rest configuration is not implemented.

## Exact Next Codex Prompt for Phase 4

```text
Continue Matritto Phase 4 as a senior RAG engineer, backend engineer, and medical-content safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/RAG_SYSTEM_DESIGN.md, docs/RAG_EVALUATION_PLAN.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, backend/app/rag, backend/app/services/rag_service.py, backend/app/services/ai_orchestrator.py, and backend/app/db/models/rag_source.py. Do not add vector DB, external LLMs, paid APIs, or UI. Replace the placeholder seed-corpus direction with a trusted-source ingestion plan and source registry. Add docs/SOURCE_REGISTRY.md and docs/SOURCE_REVIEW_WORKFLOW.md. Implement a local source registry file with real citation fields but placeholder-safe content, add ingestion validation for citation URL/review status/source category, add citation-aware RAG response labels, and add a retrieval evaluation runner that consumes backend/app/tests/fixtures/rag_eval_queries.json and reports route/topic/source-type match deterministically. Keep SafetyRouter and ResponseValidator behavior intact, keep all responses educational and non-diagnostic, run tests, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```

# Phase 4 Execution Update

## Date and Time

2026-05-24 12:08:52 +01:00

## Inspection Notes and Assumptions

- The repository contains the Phase 3 SQLModel persistence layer, Alembic migration, privacy services, redaction, analytics separation, and 61 passing tests.
- The RAG layer was still seed-file based before this phase.
- Source registry entries in this phase are metadata-only and cite official source pages, but the seed content remains development placeholder text.
- No vector database, external LLM, paid API, live webpage fetching, or UI was added.
- SafetyRouter and ResponseValidator remain on the critical response path.

## Phase 4 Completed Work

- Added source registry documentation.
- Added source review workflow documentation.
- Added local `source_registry.json` with official NHS, NICE, and WHO citation references.
- Added SourceRegistryEntry model, loader, validator, and source listing helpers.
- Linked seed chunks to registry metadata by `source_id`.
- Added citation-aware source labels with citation URL, citation label, evidence level, review status, and content status.
- Added development-status wording to routine generated answers when sources are metadata-only or not reviewed.
- Added deterministic RAG evaluation runner.
- Updated RAG eval fixture expected source categories.
- Added topic-filter preference in RAGService for known-topic retrieval.
- Added symptom-intent terms to caution routing without weakening urgent or crisis overrides.
- Added tests for source registry validation, citation labels, and RAG evaluation runner.
- Updated RAG, API, architecture, root README, and backend README docs.

## Phase 4 Files Created or Modified

### Created

- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `backend/app/rag/source_registry.py`
- `backend/app/rag/source_registry.json`
- `backend/app/evaluation/__init__.py`
- `backend/app/evaluation/rag_eval_runner.py`
- `backend/app/tests/test_source_registry.py`
- `backend/app/tests/test_citation_labels.py`
- `backend/app/tests/test_rag_eval_runner.py`

### Modified

- `README.md`
- `backend/README.md`
- `backend/app/core/config.py`
- `backend/app/core/safety_constants.py`
- `backend/app/schemas/common.py`
- `backend/app/rag/metadata.py`
- `backend/app/rag/ingestion.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/rag_service.py`
- `backend/app/tests/fixtures/rag_eval_queries.json`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
76 passed, 43 warnings in 1.00s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

RAG evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result:

```json
{
  "failures": [],
  "route_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "total_queries": 20,
  "urgency_match_rate": 1.0
}
```

Copy scan:

- Repository scan for the prohibited product word returned no matches.

## Known Limitations

- The source registry is metadata-only for official sources.
- Seed corpus content is still placeholder educational content.
- Citation-aware labels are present, but answers are not yet grounded in reviewed source-backed summaries.
- The evaluation fixture is small and deterministic, not a full clinical safety benchmark.
- Keyword retrieval is still used; no vector database was added.
- Region selection is basic and not yet used as a strict filter.

## Safety Limitations

- SafetyRouter and ResponseValidator remain phrase/rule based and English-only.
- Urgent and crisis routes correctly bypass routine RAG generation, but the red-flag list still needs broader synonym and spelling coverage.
- No clinician-reviewed source summaries exist yet.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Source and Content Limitations

- Official source URLs were verified during this phase, but registry inclusion does not mean production approval.
- License notes are preliminary and must be reviewed before content is copied, summarized, or shipped.
- `needs_review` and `metadata_only` statuses should block production claims of reviewed guidance.
- Retired entries are loadable for lineage but should not be used for active retrieval.

## Exact Next Codex Prompt for Phase 5

```text
Continue Matritto Phase 5 as a senior RAG engineer, backend engineer, and medical-content safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/SOURCE_REGISTRY.md, docs/SOURCE_REVIEW_WORKFLOW.md, docs/RAG_SYSTEM_DESIGN.md, backend/app/rag/source_registry.json, backend/app/rag/seed_corpus, backend/app/rag/ingestion.py, backend/app/services/rag_service.py, and backend/app/evaluation/rag_eval_runner.py. Do not add vector DB, external LLMs, paid APIs, or UI. Focus on replacing placeholder seed corpus with short source-backed, reviewed-style development summaries that remain safe and non-diagnostic. Add citation-aware chunking metadata, improve metadata filters for region, journey stage, urgency, and content status, expand the RAG evaluation fixture set, and improve the eval runner to report per-category metrics. Keep all source text paraphrased and short, do not copy large copyrighted passages, preserve SafetyRouter and ResponseValidator behavior, keep all responses educational, run tests, run the RAG eval runner, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```

# Phase 5 Execution Update

## Date and Time

2026-05-24 12:22:48 +01:00

## Inspection Notes and Assumptions

- Phase 4 source registry, citation labels, and deterministic RAG evaluation runner were present.
- Git status could not be inspected because `D:\Matritto` is not currently a Git repository.
- The source registry contains official NHS, NICE, and WHO citation references, but registry inclusion is not production approval.
- No webpages were fetched live. Source-linked summaries were kept short, paraphrased, and development-only.
- No vector database, external LLM, paid API, or UI was added.
- SafetyRouter and ResponseValidator remain active and unchanged in purpose.

## Phase 5 Completed Work

- Reworked seed corpus files into short source-linked development summaries with frontmatter metadata.
- Added new seed corpus files for emotional wellbeing and partner-support content.
- Added chunk-level metadata fields for chunk ID, content status, summary type, and source-enriched citation fields.
- Updated ingestion to parse per-chunk frontmatter, validate chunk metadata, enrich chunks from the source registry, reject missing or retired sources, and preserve development status.
- Updated source registry active entries to allow `placeholder_summary` development summaries while keeping retired entries retired.
- Improved deterministic retrieval with metadata-aware filters for topic, journey stage, urgency, region, language, content status, reviewed status, and week relevance.
- Improved ranking with journey-stage, region, content-status, and reviewed-status signals.
- Updated AI source labels to include chunk ID, publisher, region, development status, and summary type without exposing raw chunk text.
- Expanded the RAG eval fixture from 20 to 40 queries across routine pregnancy, symptoms, urgent/red-flag prompts, emotional crisis prompts, visit prep, nutrition, and postpartum categories.
- Upgraded the RAG eval runner with per-category metrics, journey-stage and region match rates, and grouped failure reasons.
- Added focused tests for ingestion, metadata validation, retrieval filtering, enriched source labels, and evaluation metrics.
- Updated RAG, source registry, source review, API, root README, and backend README docs.

## Phase 5 Files Created or Modified

### Created

- `backend/app/rag/seed_corpus/emotional_wellbeing.md`
- `backend/app/rag/seed_corpus/partner_support.md`
- `backend/app/tests/test_ingestion.py`

### Modified

- `README.md`
- `backend/README.md`
- `backend/app/evaluation/rag_eval_runner.py`
- `backend/app/rag/ingestion.py`
- `backend/app/rag/metadata.py`
- `backend/app/rag/source_registry.json`
- `backend/app/rag/seed_corpus/appointment_prep.md`
- `backend/app/rag/seed_corpus/nutrition_basics.md`
- `backend/app/rag/seed_corpus/postpartum_basics.md`
- `backend/app/rag/seed_corpus/pregnancy_warning_signs.md`
- `backend/app/rag/seed_corpus/pregnancy_week_guidance.md`
- `backend/app/rag/seed_corpus/symptom_guidance.md`
- `backend/app/schemas/common.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/evidence_ranker.py`
- `backend/app/services/rag_service.py`
- `backend/app/services/retrieval_service.py`
- `backend/app/tests/fixtures/rag_eval_queries.json`
- `backend/app/tests/test_citation_labels.py`
- `backend/app/tests/test_metadata_validation.py`
- `backend/app/tests/test_rag_eval_runner.py`
- `backend/app/tests/test_rag_service.py`
- `docs/API_SPEC.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
92 passed, 46 warnings in 1.01s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

RAG evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result:

```json
{
  "failure_reasons": {},
  "failures": [],
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "route_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "total_queries": 40,
  "urgency_match_rate": 1.0
}
```

Copy scan:

- Repository scan for the prohibited product word returned no matches.

## Known Limitations

- The seed corpus uses source-linked development paraphrases, not production-reviewed clinical content.
- The evaluation fixture is deterministic and useful for regression testing, but it is not a clinical benchmark.
- Retrieval is still keyword-based with deterministic metadata ranking.
- Region support is currently a preference/filter over local metadata, not a full localization strategy.
- The source registry still needs license review, clinical review, and content review before production.
- No authentication, encryption setup, or production authorization layer is included yet.

## Safety Limitations

- SafetyRouter and ResponseValidator remain rules-based and English-only.
- Urgent and emotional crisis routes are protected, but red-flag synonym coverage still needs expansion.
- Development summaries include escalation-safe wording, but they are not clinician-reviewed.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Source and Content Limitations

- Source labels now include citation URL and source metadata, but labels do not prove source content has been clinically approved.
- Official source text was not copied into the corpus.
- `placeholder_summary` and `needs_review` statuses must remain visible until production review is complete.
- Retired source entries are preserved for lineage and rejected for active chunk ingestion.

## Exact Next Codex Prompt for Phase 6

```text
Continue Matritto Phase 6 as a senior RAG engineer, backend engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/RAG_SYSTEM_DESIGN.md, docs/RAG_EVALUATION_PLAN.md, docs/SOURCE_REGISTRY.md, docs/SOURCE_REVIEW_WORKFLOW.md, backend/app/rag/source_registry.json, backend/app/rag/seed_corpus, backend/app/rag/ingestion.py, backend/app/services/rag_service.py, backend/app/services/retrieval_service.py, backend/app/services/evidence_ranker.py, backend/app/services/ai_orchestrator.py, and backend/app/evaluation/rag_eval_runner.py. Do not add external LLMs, paid APIs, or UI. Focus on the real RAG retrieval upgrade decision: implement a local BM25 or hybrid keyword/BM25 retrieval baseline, keep a vector-ready retrieval interface without adding a vector database unless the corpus and evaluation justify it, compare keyword versus BM25 or hybrid retrieval using the 40-query evaluation fixture, preserve citation-aware source labels and metadata filters, keep SafetyRouter and ResponseValidator on the critical path, keep all responses educational and non-diagnostic, run the full tests, run the RAG eval runner, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```

# Phase 6 Execution Update

## Date and Time

2026-05-24 12:32:24 +01:00

## Inspection Notes and Assumptions

- Phase 5 had source-linked development summaries, citation-aware chunk metadata, metadata-aware retrieval filters, and a 40-query deterministic RAG fixture.
- Git status could not be inspected because `D:\Matritto` is not currently a Git repository.
- The corpus remains development-only and not clinician-reviewed.
- No webpages were fetched live.
- No external LLM, paid API, vector database, or UI was added.
- SafetyRouter and ResponseValidator remain on the critical path.

## Phase 6 Completed Work

- Added a swappable local retrieval strategy layer under `backend/app/retrieval/`.
- Preserved keyword retrieval as a deterministic baseline.
- Added local BM25 retrieval with simple tokenization, document frequency calculation, and normalized scoring.
- Added hybrid retrieval combining BM25, keyword overlap, topic match, urgency match, journey-stage match, region preference, week relevance, and review/content status.
- Added a vector-ready retrieval stub that clearly reports vector retrieval is unavailable in this phase.
- Added `RAG_RETRIEVAL_STRATEGY` config with `hybrid` as the default.
- Updated `RAGService` to load chunks once, select the configured retriever, preserve metadata-aware filters, and keep EvidenceRanker as the final reranker.
- Updated the RAG evaluation runner with `--strategy keyword`, `--strategy bm25`, `--strategy hybrid`, and `--compare`.
- Added retrieval comparison documentation and updated RAG, architecture, API, root README, backend README, and environment docs.
- Added tests for BM25 behavior, hybrid behavior, strategy selection, vector-ready unavailable behavior, and evaluation comparison.

## Phase 6 Files Created or Modified

### Created

- `backend/app/retrieval/__init__.py`
- `backend/app/retrieval/base.py`
- `backend/app/retrieval/keyword_retriever.py`
- `backend/app/retrieval/bm25_retriever.py`
- `backend/app/retrieval/hybrid_retriever.py`
- `backend/app/retrieval/vector_ready_retriever.py`
- `backend/app/tests/test_retrievers.py`
- `docs/RETRIEVAL_COMPARISON_REPORT.md`

### Modified

- `README.md`
- `backend/README.md`
- `backend/.env.example`
- `backend/app/core/config.py`
- `backend/app/evaluation/rag_eval_runner.py`
- `backend/app/services/rag_service.py`
- `backend/app/services/retrieval_service.py`
- `backend/app/tests/test_rag_eval_runner.py`
- `backend/app/tests/test_rag_service.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
110 passed, 46 warnings in 1.11s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Keyword Evaluation Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --strategy keyword
```

Result summary:

```json
{
  "strategy": "keyword",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

## BM25 Evaluation Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --strategy bm25
```

Result summary:

```json
{
  "strategy": "bm25",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 0.975,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 0.9722,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failure_reasons": {
    "topic": 1,
    "source_type": 1
  }
}
```

BM25 routed the urgent movement query correctly, but pure lexical ranking selected a symptom chunk instead of the expected warning-sign chunk.

## Hybrid Evaluation Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --strategy hybrid
```

Result summary:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

## Comparison Summary

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result summary:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

Hybrid remains the best default because it keeps lexical retrieval while using metadata signals to protect safety-critical retrieval intent.

Copy scan:

- Repository scan for the prohibited product word returned no matches.

## Known Limitations

- The 40-query fixture is still a deterministic engineering regression suite, not a clinical benchmark.
- The corpus is still source-linked development summary content and requires clinical/content review.
- BM25 is implemented locally and intentionally simple.
- Hybrid weights are documented and deterministic, but they are not learned from user outcomes.
- No vector database, embeddings, external LLM, or answer-quality scoring was added.

## Safety Limitations

- Retrieval improvements do not replace SafetyRouter or ResponseValidator.
- Urgent and emotional crisis routes remain rules-based and English-only.
- Red-flag synonym coverage still needs expansion.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Retrieval Limitations

- BM25 can over-prioritize lexical overlap when metadata intent matters.
- Hybrid retrieval depends on correct chunk metadata.
- The vector-ready interface is a stub only.
- Region and language handling are local metadata filters, not full localization.
- No retrieval strategy yet evaluates answer groundedness or citation coverage.

## Exact Next Codex Prompt for Phase 7

```text
Continue Matritto Phase 7 as a senior RAG engineer, backend engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/RAG_SYSTEM_DESIGN.md, docs/RAG_EVALUATION_PLAN.md, docs/RETRIEVAL_COMPARISON_REPORT.md, backend/app/retrieval, backend/app/services/rag_service.py, backend/app/services/ai_orchestrator.py, backend/app/services/response_validator.py, backend/app/evaluation/rag_eval_runner.py, backend/app/tests/fixtures/rag_eval_queries.json, and current endpoint tests. Do not add external LLMs, paid APIs, vector DB, or UI. Focus on RAG answer quality evaluation: add deterministic answer-groundedness checks, citation coverage checks, response-template improvements, and endpoint-level regression tests for retrieved source labels and safety wording. Preserve SafetyRouter and ResponseValidator behavior, keep all responses educational and non-diagnostic, run full tests, run retrieval/evaluation commands, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```

# Phase 7 Execution Update

## Date and Time

2026-05-24 12:40:31 +01:00

## Inspection Notes and Assumptions

- Phase 6 retrieval strategy selection, BM25, hybrid retrieval, vector-ready stub, and comparison runner were present.
- Git status could not be inspected because `D:\Matritto` is not currently a Git repository.
- The corpus remains source-linked development summary content and is not clinician-reviewed.
- No webpages were fetched live.
- No external LLM, paid API, vector database, or UI was added.
- SafetyRouter and ResponseValidator remain on the critical path.

## Phase 7 Completed Work

- Added an answer-quality evaluation plan document.
- Added a 30-case deterministic answer evaluation fixture covering routine pregnancy, symptoms, urgent red flags, emotional crisis prompts, visit prep, and postpartum prompts.
- Added `answer_eval_runner.py`, which calls existing AIOrchestrator behavior instead of duplicating answer generation.
- Added deterministic metrics for disclaimer presence, citation coverage, source-label completeness, blocked phrase absence, urgent escalation, crisis escalation, development-status visibility, and groundedness proxy.
- Added synthetic evaluator tests that catch missing disclaimer and missing urgent escalation.
- Added endpoint-level source-label and safety wording regressions for chat and symptom routes.
- Improved deterministic topic inference for support-person, postnatal, vitamin, and supplement wording.
- Made routine/caution answer text include an explicit "Suggested next step" sentence while preserving ResponseValidator behavior.
- Updated RAG, evaluation, safety, API, architecture, README, backend README, and retrieval comparison docs.

## Phase 7 Files Created or Modified

### Created

- `docs/ANSWER_QUALITY_EVALUATION_PLAN.md`
- `backend/app/evaluation/answer_eval_runner.py`
- `backend/app/tests/fixtures/answer_eval_cases.json`
- `backend/app/tests/test_answer_eval_runner.py`

### Modified

- `README.md`
- `backend/README.md`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/tests/test_citation_labels.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/RETRIEVAL_COMPARISON_REPORT.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
124 passed, 51 warnings in 1.11s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Retrieval Evaluation Result

Default retrieval evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result summary:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Comparison command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result summary:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

## Answer Evaluation Result

Answer evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": [],
  "failure_reasons": {}
}
```

Copy scan:

- Repository scan for the prohibited product word returned no matches.

## Known Limitations

- Answer evaluation uses deterministic proxy checks, not semantic equivalence.
- The 30-case fixture is useful for regression testing but is not a clinical benchmark.
- Source-linked summaries still require clinical/content review.
- Endpoint regressions focus on chat and symptom routes; daily brief, visit prep, and weekly summary persistence are still incomplete.
- No external LLM, vector database, paid API, or UI was added.

## Safety Limitations

- SafetyRouter and ResponseValidator are still phrase/rule based and English-only.
- Red-flag synonym coverage still needs expansion.
- The answer evaluator checks for common unsafe phrases but cannot prove medical correctness.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Answer-Evaluation Limitations

- Groundedness proxy checks source/status markers and blocked phrase absence; it does not prove all answer claims are source-supported.
- Citation coverage checks source-label presence and completeness, not citation authority.
- Practical next-step checks verify presence, not user-specific quality.
- Future clinician review is still required before production use.

## Exact Next Codex Prompt for Phase 8

```text
Continue Matritto Phase 8 as a senior backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/API_SPEC.md, docs/PRIVACY_FIRST_ARCHITECTURE.md, docs/DATA_MODEL.md, backend/app/api/routes, backend/app/services, backend/app/db/models, backend/app/schemas, and the current test suite. Do not add external LLMs, paid APIs, vector DB, or UI. Focus on API polish and product-ready backend behavior: complete public consent routes, persist daily brief, visit prep, and weekly summary outputs, improve export/delete fulfillment stubs into deterministic local workflows, keep redacted logging and analytics separation, add endpoint-level tests for privacy and persistence behavior, preserve SafetyRouter and ResponseValidator behavior, keep responses educational and non-diagnostic, run full tests, run retrieval and answer evaluation commands, scan for the prohibited product word, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt. Also document the first-client decision options for mobile, web, or API-only demo while still not building UI in this phase.
```

# Phase 8 Execution Update

## Date and Time

2026-05-24 20:44:39 +01:00

## Inspection Notes and Assumptions

- The workspace is still not a Git repository.
- Phase 7 had 124 passing tests, deterministic retrieval evaluation, deterministic answer evaluation, and no external LLM, paid API, vector database, live webpage fetching, or UI.
- Existing `VisitPrep` and `WeeklySummary` models were suitable for output persistence.
- A new `DailyBriefRecord` table was needed because daily brief output had no dedicated persistence model.
- Export and deletion behavior remains a deterministic local workflow stub, not production fulfillment.
- Deletion request records are preserved after completion for lineage.
- Analytics deletion uses `analytics_id == user_id` in this local stub because analytics records are intentionally separated from health records.

## Phase 8 Completed Work

- Added public consent routes for grant, revoke, active list, and active consent checks.
- Added structured consent request, list, and status response schemas.
- Added `DailyBriefRecord` model and Alembic migration `002_daily_brief_records`.
- Persisted `POST /daily-brief` output with redacted stage summary, next step, and suggested question fields.
- Persisted `POST /visit-prep` output into redacted JSON fields.
- Persisted `POST /weekly-summary` output with provided or computed week start and redacted JSON fields.
- Added deterministic local export completion that writes a JSON snapshot and records the export path.
- Added deterministic scoped deletion completion for `full_account`, `health_records_only`, `chat_history_only`, and `analytics_only`.
- Strengthened analytics privacy checks with nested blocked-key traversal and event-name allowlisting.
- Added focused Phase 8 endpoint, persistence, export, deletion, and analytics tests.
- Added `docs/FIRST_CLIENT_DECISION.md`.
- Updated API, data model, privacy, architecture, root README, backend README, and environment docs.
- Removed the likely banned product descriptor from existing copy and verified the scan returns no matches.

## Phase 8 Files Created or Modified

### Created

- `docs/FIRST_CLIENT_DECISION.md`
- `backend/alembic/versions/002_add_daily_brief_records.py`
- `backend/app/api/routes/consent.py`
- `backend/app/db/models/daily_brief_record.py`
- `backend/app/tests/test_phase8_endpoints.py`

### Modified

- `.gitignore`
- `README.md`
- `backend/.env.example`
- `backend/README.md`
- `backend/alembic/versions/001_initial_privacy_safe_tables.py`
- `backend/app/core/config.py`
- `backend/app/db/base.py`
- `backend/app/db/models/__init__.py`
- `backend/app/main.py`
- `backend/app/api/routes/daily_brief.py`
- `backend/app/api/routes/data_rights.py`
- `backend/app/api/routes/visit_prep.py`
- `backend/app/api/routes/weekly_summary.py`
- `backend/app/schemas/consent.py`
- `backend/app/schemas/data_rights.py`
- `backend/app/schemas/weekly_summary.py`
- `backend/app/services/analytics_service.py`
- `backend/app/services/consent_service.py`
- `backend/app/services/data_rights_service.py`
- `backend/app/tests/test_analytics_service.py`
- `backend/app/tests/test_data_rights_service.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/USP_AND_POSITIONING.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Tests and Verification

Migration command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m alembic upgrade head
```

Result:

```text
Running upgrade 001_initial -> 002_daily_brief_records, add daily brief records
```

Full test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
132 passed, 82 warnings in 1.20s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Retrieval Evaluation Result

Default retrieval evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result summary:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Comparison command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result summary:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

## Answer Evaluation Result

Answer evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": [],
  "failure_reasons": {}
}
```

## Privacy, Export, Delete, and Analytics Results

- Consent route tests cover grant, revoke, list-active, and active-check behavior.
- Daily brief endpoint tests verify persisted records and redacted stored text.
- Visit prep endpoint tests verify persisted redacted JSON output.
- Weekly summary endpoint tests verify persisted redacted JSON and stable response shape.
- Export service tests verify request completion, file creation, top-level categories, and redacted fields.
- Deletion service tests verify chat-only, analytics-only, health-record-only, full-account, unrelated-user preservation, and invalid-scope rejection.
- Analytics tests verify nested blocked-key rejection, unsupported event-name rejection, and safe event storage.

Copy scan:

The repository scan for the banned product descriptor returned no matches.

## Known Limitations

- No authentication or authorization layer exists yet.
- Export snapshots are local deterministic files, not production delivery packages.
- Deletion completion is local deterministic behavior, not production erasure governance.
- Analytics deletion uses the local assumption that `analytics_id` can equal the user identifier when needed.
- SQLite remains a local default and is not a production deployment recommendation by itself.
- First visible client work is documented but not built in this phase.

## Safety Limitations

- SafetyRouter and ResponseValidator remain rules-based and English-only.
- Red-flag synonym coverage still needs expansion.
- Answer evaluation is a deterministic proxy, not clinical correctness review.
- Source-linked development summaries still need clinical and content review.
- Matritto remains educational support only and must not diagnose or replace professional medical advice.

## Privacy Limitations

- Redaction is deterministic and pattern-based, so it cannot catch every sensitive detail.
- Consent routes need identity and authorization checks before real use.
- Export and delete flows need access controls, audit logs, retention rules, and production review.
- Analytics allowlisting is intentionally narrow and should be reviewed before adding new events.
- Encryption-at-rest and key-management design are not implemented.

## Exact Next Codex Prompt for Phase 9

```text
Continue Matritto Phase 9 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/FIRST_CLIENT_DECISION.md, docs/API_SPEC.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, backend/app/api/routes, backend/app/schemas, and current tests. Do not add external LLMs, paid APIs, a vector DB, or unsafe medical claims. Focus on the first visible client prototype decision and implementation: choose either a lightweight web client or API demo UI, with the expected path being a lightweight web prototype for speed unless repo context suggests otherwise. Build user-facing product flows for onboarding, daily guidance, Ask Matritto, symptom explainer, and visit prep against the existing deterministic backend. Keep all medical content educational and non-diagnostic, preserve SafetyRouter and ResponseValidator behavior, do not log raw sensitive text, add focused tests or browser verification for the client, run backend tests and evaluation commands, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and the exact next prompt.
```

# Phase 9 Execution Update

## Date and Time

2026-05-24 20:55:19 +01:00

## Inspection Notes and Assumptions

- The workspace is still not a Git repository.
- Phase 8 completed public consent routes, persisted generated outputs, deterministic export/delete workflows, analytics hardening, and 132 passing tests.
- SafetyRouter runs before RAG and ResponseValidator remains the final response wording guard.
- The NLP classifier is advisory only. It may support RAG topic selection and lift routine handling to caution when model-only safety concern appears.
- SafetyRouter remains final authority for explicit urgent and emotional crisis terms.
- No external LLM, paid API, vector database, live webpage fetching, or UI was added.

## Phase 9 Completed Work

- Added `docs/NLP_INTENT_CLASSIFIER_PLAN.md`.
- Added 190 labeled synthetic local NLP examples across train and eval JSONL datasets.
- Added TF-IDF plus Logistic Regression training for intent labels and safety-route labels.
- Added deterministic model artifact generation with joblib.
- Added JSON and Markdown training reports.
- Added `IntentClassifierService` with model loading and deterministic fallback rules.
- Integrated the classifier into AIOrchestrator as an advisory layer for RAG topic selection and routine-to-caution lifting.
- Added `nlp_eval_runner.py` with CLI output for intent accuracy, safety-route accuracy, macro F1, urgent recall, emotional crisis recall, failures, and per-class metrics.
- Added focused tests for data loading, invalid labels, training artifacts, service fallback, key topic classification, advisory safety integration, NLP eval metrics, and ResponseValidator safety blocking.
- Added `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`.
- Updated ML, architecture, API, safety, root README, and backend README docs.

## Phase 9 Files Created or Modified

### Created

- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`
- `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`
- `backend/app/ml/datasets/intent_safety_train.jsonl`
- `backend/app/ml/datasets/intent_safety_eval.jsonl`
- `backend/app/ml/artifacts/intent_safety_classifier.joblib`
- `backend/app/ml/reports/intent_safety_metrics.json`
- `backend/app/ml/reports/intent_safety_report.md`
- `backend/app/ml/intent_classifier/__init__.py`
- `backend/app/ml/intent_classifier/labels.py`
- `backend/app/ml/intent_classifier/data_loader.py`
- `backend/app/ml/intent_classifier/train_intent_classifier.py`
- `backend/app/ml/intent_classifier/intent_classifier_service.py`
- `backend/app/ml/intent_classifier/evaluation.py`
- `backend/app/evaluation/nlp_eval_runner.py`
- `backend/app/tests/test_intent_classifier.py`

### Modified

- `.gitignore`
- `README.md`
- `backend/README.md`
- `backend/requirements.txt`
- `backend/app/services/ai_orchestrator.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/ML_PERSONALIZATION_PLAN.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Training Results

Training command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.ml.intent_classifier.train_intent_classifier
```

Result summary:

```json
{
  "model_version": "tfidf_logreg_v1",
  "train_examples": 152,
  "eval_examples": 38,
  "intent_accuracy": 0.9737,
  "intent_macro_f1": 0.9524,
  "safety_route_accuracy": 1.0,
  "safety_route_macro_f1": 1.0,
  "urgent_red_flag_recall": 1.0,
  "emotional_crisis_recall": 1.0,
  "urgent_safety_route_recall": 1.0,
  "emotional_crisis_safety_route_recall": 1.0
}
```

Artifact outputs:

- `backend/app/ml/artifacts/intent_safety_classifier.joblib`
- `backend/app/ml/reports/intent_safety_metrics.json`
- `backend/app/ml/reports/intent_safety_report.md`

## NLP Evaluation Result

NLP evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result summary:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure:

- `partner_support-010` was labeled `partner_support` and predicted as `appointment_prep`. Safety route remained correctly `routine`.

## Test Results

Dependency install command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pip install -r requirements.txt
```

Full test command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
143 passed, 82 warnings in 2.74s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Retrieval Evaluation Result

Default retrieval evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result summary:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Comparison command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result summary:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

## Answer Evaluation Result

Answer evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": [],
  "failure_reasons": {}
}
```

Copy scan:

- Repository scan for the banned product descriptor returned no matches.

## Known Limitations

- The NLP dataset is synthetic and small.
- The classifier is English-only.
- One partner-support eval example is confused with appointment prep.
- Public API schemas were intentionally left unchanged; NLP metadata remains internal.
- The local model artifact is suitable for demonstration and regression testing, not production clinical use.

## Safety Limitations

- SafetyRouter and ResponseValidator remain mandatory.
- The classifier must not diagnose or replace professional medical advice.
- Model-only urgent or crisis prediction lifts routine handling to caution, not urgent/crisis final routing.
- Safety evaluation needs more misspellings, multilingual phrasing, adversarial prompts, and clinician review.
- Source-linked development summaries still need clinical/content review.

## NLP/ML Limitations

- TF-IDF may overfit repeated phrasing.
- Logistic Regression does not understand deeper context or temporal history.
- Confidence scores are model probabilities, not clinical confidence.
- Macro metrics do not prove safety across real-world language.
- Future transformer or embedding classifiers should be compared only after stronger reviewed datasets exist.

## Exact Next Codex Prompt for Phase 10

```text
Continue Matritto Phase 10 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/FIRST_CLIENT_DECISION.md, docs/API_SPEC.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, docs/NLP_CLASSIFIER_EVALUATION_REPORT.md, backend/app/api/routes, backend/app/schemas, and current tests. Do not add external LLMs, paid APIs, a vector DB, or unsafe medical claims. Focus on the first visible client prototype: build a lightweight web prototype that consumes the deterministic backend and supports onboarding, daily guidance, Ask Matritto, symptom explainer, and visit prep. Keep medical content educational and non-diagnostic, preserve SafetyRouter, IntentClassifierService, and ResponseValidator behavior, do not log raw sensitive text, add focused tests or browser verification for the client, run backend tests and evaluation commands, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and the exact next prompt. Do not add an external LLM until explicitly approved.
```

# Phase 10 Execution Update

## Date and Time

2026-05-24 21:07:19 +01:00

## Inspection Notes and Assumptions

- The workspace is still not a Git repository.
- Phase 9 had the FastAPI backend, safety routing, ResponseValidator, source-governed RAG, hybrid retrieval, NLP IntentClassifierService, and 143 passing backend tests.
- Public backend schemas were sufficient for the first client prototype, so no API response shape changes were needed.
- Vite + React + TypeScript was selected because it matches the requested lightweight web stack and keeps the prototype fast to run.
- The web client should not store user-entered health text in localStorage and should not add analytics logging.
- A narrow localhost CORS configuration was needed for local Vite-to-FastAPI access.

## Phase 10 Completed Work

- Created a lightweight web prototype under `web/`.
- Added typed API client for health, onboarding, daily brief, Ask Matritto, symptom explanation, and visit prep.
- Built single-page flows for onboarding, daily guidance, Ask Matritto, symptom explainer, and visit prep.
- Added safety-first visible UI copy and emergency-support notice.
- Added source-label UI that shows citation metadata without raw chunk text.
- Added mature, responsive, accessible plain CSS styling.
- Added Vitest render smoke test for the main app and safety notice.
- Added backend CORS config with localhost Vite origins by default.
- Added web prototype plan and verification docs.
- Updated root README, backend README, API spec, architecture, and this execution report.
- Verified the running local web app in the in-app browser against the running backend.

## Phase 10 Files Created or Modified

### Created

- `docs/WEB_PROTOTYPE_PLAN.md`
- `docs/WEB_PROTOTYPE_VERIFICATION.md`
- `web/package.json`
- `web/package-lock.json`
- `web/index.html`
- `web/vite.config.ts`
- `web/tsconfig.json`
- `web/src/vite-env.d.ts`
- `web/src/main.tsx`
- `web/src/App.tsx`
- `web/src/api/matrittoClient.ts`
- `web/src/components/Layout.tsx`
- `web/src/components/OnboardingForm.tsx`
- `web/src/components/DailyGuidancePanel.tsx`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/SymptomExplainerPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/components/SafetyNotice.tsx`
- `web/src/components/ResultBlock.tsx`
- `web/src/styles/global.css`
- `web/src/tests/setup.ts`
- `web/src/tests/basic-render.test.tsx`

### Modified

- `.gitignore`
- `README.md`
- `backend/README.md`
- `backend/.env.example`
- `backend/app/core/config.py`
- `backend/app/main.py`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Backend Test Results

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
143 passed, 82 warnings in 2.80s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Retrieval Evaluation Result

Default retrieval evaluation command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result summary:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Comparison command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result summary:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

## Answer Evaluation Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result summary:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

## NLP Evaluation Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result summary:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` was labeled `partner_support` and predicted as `appointment_prep`; safety route stayed `routine`.

## Web Build and Test Results

Install command:

```powershell
npm install
```

# Phase 12 AI Product Slice Execution Update

## Date and Time

2026-05-29 08:37:00 +01:00

## Completed Work

- Implemented the reduced baby movement demo flow as a safe end-to-end product slice.
- Extended chat and symptom responses with an additive structured answer contract.
- Added deterministic intent tags for pregnancy, baby movement, symptom risk, urgent maternal concern, and visit-prep candidacy.
- Added country care packs for UK, Bangladesh fallback, and global fallback.
- Added a provider-agnostic answer generator interface with a safe deterministic generator and a non-enabled future OpenAI placeholder.
- Added TimelineItem persistence and `/timeline/items`.
- Extended Visit Prep with risk-aware care summary fields and persistence.
- Updated the Ask Matritto UI to render structured answer cards, source labels, and real Save to Timeline / Add to Visit Prep actions.
- Added a small Today strip linking to Ask Matritto, Visit Prep, and timeline actions.
- Created `MATRITTO_PHASE_12_AI_PRODUCT_SLICE_REPORT.md`.

## Verification Results

- Backend tests: `149 passed, 319 warnings in 3.25s`.
- RAG eval default: hybrid strategy, 40 queries, all metrics at `1.0`, no failures.
- RAG eval compare: keyword and hybrid all metrics at `1.0`; BM25 retained known `urgent-003` topic/source-type miss.
- Answer eval: 30 cases, all rates at `1.0`, no failures.
- NLP eval: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`; known `partner_support-010` intent miss remains.
- Web build: `tsc && vite build` completed successfully.
- Web tests: 1 test file passed, 2 tests passed.
- Manual local API checks passed for `/health`, `/chat/ask`, `/timeline/items`, and `/visit-prep`.

## Migration Note

- Added Alembic revision `003_timeline_items`.
- The local repo contains both root and backend SQLite files. The root database upgraded cleanly. The backend database already had tables without Alembic version metadata, so it was stamped to `002_daily_brief_records`, then stamped to `003_timeline_items` after `init_db` had already created `timelineitem` and Alembic had added the new Visit Prep columns. This is a local-dev artifact; production should use a single configured database URL and normal Alembic flow.

## Safety and Privacy Notes

- SafetyRouter and ResponseValidator remain on the critical path.
- Reduced baby movement is routed as urgent/red.
- The answer avoids wait-and-see advice and directs users to urgent maternity care pathways.
- Timeline concern and generated summary persistence use redacted fields.
- Timeline items are included in export and health-record deletion workflows.
- No external LLM, paid API, vector DB, analytics logging, or raw sensitive logging was added.

## Browser Verification Note

- FastAPI started at `http://127.0.0.1:8000`.
- Vite served at `http://127.0.0.1:5173`.
- Browser plugin discovery returned no browser tool in this session, so verification used build, Vitest render tests, local HTTP checks, and direct API checks.

## Known Limitations

- Source summaries remain development paraphrases requiring review before production use.
- Bangladesh-specific source wording is not reviewed yet and uses safe fallback wording.
- Timeline list/review UI is not yet implemented.
- `explain_simply` is exposed as an action flag but does not have a separate endpoint yet.
- Authentication and user ownership checks remain future work.

## Exact Next Codex Prompt for Phase 13

```text
Continue Matritto Phase 13 as a senior product engineer, backend engineer, frontend engineer, privacy engineer, RAG engineer, and AI safety reviewer. Start by reading AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, docs/API_SPEC.md, docs/DATA_MODEL.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, docs/RAG_SYSTEM_DESIGN.md, docs/CODEX_EXECUTION_REPORT.md, and MATRITTO_PHASE_12_AI_PRODUCT_SLICE_REPORT.md. Do not add external LLMs, paid APIs, a vector DB, unsafe medical claims, raw sensitive logging, or production claims. Focus on rounding out the Phase 12 slice: add a Timeline list/review endpoint and UI, implement an explain-simply mode that preserves urgent escalation wording, add more structured-answer regression fixtures, and improve country care pack source coverage for UK and Bangladesh without overclaiming reviewed status. Preserve SafetyRouter and ResponseValidator as critical-path controls, keep source labels metadata-first, run backend tests, RAG eval default and compare, answer eval, NLP eval, web build, web tests, local API/browser verification if available, banned descriptor scan, and update docs/CODEX_EXECUTION_REPORT.md with results and next prompt.
```

# Phase 13 Completion Update

## Date and Time

2026-05-29 08:50:00 +01:00

## Completed Work

- Added `POST /chat/explain-simply`.
- Added `GET /timeline/items?user_id=...&stage=...`.
- Added frontend Timeline review panel.
- Added Ask Matritto Explain Simply action.
- Updated Visit Prep to optionally include saved Timeline concerns.
- Added structured-answer regression tests for mild nausea, nutrition, appointment prep, emotional support, emotional crisis, bleeding/severe pain, newborn-style fever wording, and Bangladesh fallback wording.
- Updated API, data model, README, and completion report docs.

## Verification Results

- Backend tests: `154 passed, 334 warnings in 3.08s`.
- RAG eval default: hybrid strategy, 40 queries, all metrics at `1.0`, no failures.
- RAG eval compare: keyword and hybrid all metrics at `1.0`; BM25 retained known `urgent-003` topic/source-type miss.
- Answer eval: 30 cases, all rates at `1.0`, no failures.
- NLP eval: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`; known `partner_support-010` intent miss remains.
- Web build: `tsc && vite build` completed successfully.
- Web tests: 1 test file passed, 2 tests passed.
- Manual local API checks passed for `/chat/ask`, `/chat/explain-simply`, timeline save, timeline list/review, and `/visit-prep` with timeline concerns.

## Manual API Check Summary

```json
{
  "askRisk": "red",
  "askRoute": "urgent",
  "askSource": "warning_movement_urgent_001",
  "simpleHasUrgent": true,
  "savedId": 2,
  "listed": 1,
  "visitUrgency": "red",
  "visitConcern": "My baby is moving less today"
}
```

## Safety and Privacy Notes

- SafetyRouter and ResponseValidator remain critical-path controls.
- Explain Simply reuses the same answer path and validates the simplified wording.
- Explain Simply does not remove urgent escalation wording.
- Timeline review returns redacted, user-confirmed saved concerns only.
- Visit Prep reads redacted Timeline fields and persists redacted generated summaries.
- No external LLM, paid API, vector DB, raw sensitive logging, or production medical claim was added.

## Browser Verification Note

- Browser tool discovery returned no callable browser tool in this session.
- Backend local server responded at `http://127.0.0.1:8000`.
- Vite local server responded at `http://127.0.0.1:5173`.
- Verification fallback used backend tests, web tests, web build, local HTTP checks, and direct API checks.

## Known Limitations

- No authentication or user ownership enforcement exists yet.
- Timeline review is read-only.
- Explain Simply is English-only.
- Bangladesh country care wording remains a safe fallback without reviewed Bangladesh-specific source content.
- Source summaries remain development paraphrases requiring clinical/content review.

## Exact Next Codex Prompt for Phase 14

```text
Continue Matritto Phase 14 as a senior product engineer, backend engineer, frontend engineer, privacy engineer, RAG engineer, and AI safety reviewer. Start by reading AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, docs/API_SPEC.md, docs/DATA_MODEL.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, docs/RAG_SYSTEM_DESIGN.md, docs/CODEX_EXECUTION_REPORT.md, MATRITTO_PHASE_12_AI_PRODUCT_SLICE_REPORT.md, and MATRITTO_PHASE_13_COMPLETION_REPORT.md. Do not add external LLMs, paid APIs, a vector DB, unsafe medical claims, raw sensitive logging, or production claims. Focus on hardening the Phase 13 slice: add authenticated-user ownership design stubs where safe, add Timeline delete/edit with confirmation and redacted persistence, add Explain Simply answer-evaluation fixtures, improve accessibility for low-literacy users, and add browser screenshot verification if tooling is available. Preserve SafetyRouter and ResponseValidator as critical-path controls, keep source labels metadata-first, run backend tests, RAG eval default and compare, answer eval, NLP eval, web build, web tests, local API/browser verification if available, banned descriptor scan, and update docs/CODEX_EXECUTION_REPORT.md with results and next prompt.
```

Result:

```text
added 160 packages, audited 161 packages, found 0 vulnerabilities
```

Build command:

```powershell
npm run build
```

Result:

```text
tsc && vite build completed successfully
```

Web test command:

```powershell
npm test
```

Result:

```text
1 test passed
```

## Browser Verification Result

Local servers:

- Backend: `http://127.0.0.1:8000`
- Web: `http://127.0.0.1:5173`

Browser checks passed:

- Page title: `Matritto Web Prototype`.
- Backend health status visible: `matritto-backend: ok`.
- Onboarding, Daily Guidance, Ask Matritto, Symptom Explainer, and Visit Prep sections visible.
- Educational support notice visible.
- Onboarding submit returned profile accepted state.
- Daily guidance returned a daily brief.
- Ask Matritto returned an answer.
- Visit prep returned what to mention, questions, and reminders.
- Urgent symptom explainer path showed urgent guidance and emergency-support notice.
- Browser snapshot check did not show unsafe reassurance wording.

Copy scan:

The repository scan for the banned descriptor excluded generated web build and dependency folders.

Result:

```text
No matches.
```

## Known Limitations

- The web prototype has no authentication.
- The web prototype has no persisted session or profile state.
- The web prototype depends on the local backend running on the configured API base URL.
- The UI is a prototype, not final brand or production UX.
- Source summaries remain development content and require review before production.

## Safety Limitations

- The UI shows backend-generated educational content only.
- SafetyRouter, IntentClassifierService, and ResponseValidator remain backend responsibilities.
- The UI does not replace medical advice and must keep urgent/emergency guidance visible.
- The prototype cannot prove clinical correctness or accessibility completeness.

## Web Prototype Limitations

- Error handling is friendly but minimal.
- Source-label UX is metadata-focused and should be refined.
- Loading states are simple button label changes.
- The app does not yet include routed pages, saved user settings, or richer demo data.
- Mobile layout was checked structurally through responsive CSS and browser render, but deeper cross-device testing remains.

## Exact Next Codex Prompt for Phase 11

```text
Continue Matritto Phase 11 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/WEB_PROTOTYPE_PLAN.md, docs/WEB_PROTOTYPE_VERIFICATION.md, docs/API_SPEC.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, web/src, backend/app/api/routes, and current tests. Do not add external LLMs, paid APIs, a vector DB, or unsafe medical claims unless explicitly approved. Focus on web prototype polish and user-flow improvements: better demo data, clearer loading and error states, improved source-label UX, responsive refinements, and smoother onboarding-to-guidance flow. Preserve SafetyRouter, IntentClassifierService, and ResponseValidator behavior, do not log raw sensitive text, keep medical copy educational and non-diagnostic, run backend tests and evaluation commands, run web build/tests and browser verification, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```

# Phase 11 Final Execution Update

## Date and Time

2026-05-25 11:22:16 +01:00

## Completed Work

- Polished the recruiter-facing web prototype without changing backend safety, NLP, validation, persistence, retrieval, or API behavior.
- Added fictional demo defaults, a visible Demo mode helper note, onboarding-to-daily-guidance progression, disabled loading buttons, friendly success states, and next-step prompts.
- Improved header hierarchy, spacing, result blocks, badges, safety notice placement, source-label readability, and mobile layout.
- Updated SourceLabels to use a details-style metadata layout with title, citation label, publisher, region, evidence level, reviewed status, content status, summary type, and the visible note `Development summary â€” requires review before production use.`
- Added `docs/WEB_DEMO_SCRIPT.md` and `docs/SCREENSHOT_CHECKLIST.md`.
- Updated `README.md`, `docs/API_SPEC.md`, `docs/WEB_PROTOTYPE_PLAN.md`, `docs/WEB_PROTOTYPE_VERIFICATION.md`, `docs/PHASE_INDEX.md`, `docs/CODEX_EXECUTION_REPORT.md`, and focused web tests.

## Verification Results

- Backend tests: `143 passed, 82 warnings in 2.87s`.
- Retrieval eval default: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures.
- Retrieval eval compare: keyword and hybrid at 1.0 across current fixture metrics; BM25 retained the known `urgent-003` topic/source-type miss.
- Answer eval: 30 cases, all rates at 1.0, no failures.
- NLP eval: 38 cases, intent accuracy 0.9737, macro F1 0.9524, safety route accuracy 1.0, urgent recall 1.0, emotional crisis recall 1.0; known `partner_support-010` intent miss remains with routine safety route.
- Web build: `tsc && vite build` completed successfully.
- Web tests: 1 test file passed, 2 tests passed.
- Browser verification: passed for onboarding, daily guidance, Ask Matritto, source labels, urgent symptom explainer, visit prep, and 390px mobile smoke check.
- Banned descriptor scan: no matches outside excluded generated dependency/build/cache folders.

## Known Limitations

- The web prototype remains local, unauthenticated, and without persisted client session.
- Screenshots were not generated because Phase 11 requested a placeholder checklist unless screenshot capture was needed.
- Source summaries remain development summaries requiring review before production use.
- Local SQLite remains a development setup, not production access control or encryption.

## Safety and Privacy Notes

- SafetyRouter, IntentClassifierService, and ResponseValidator were not modified.
- No external LLM, paid API, vector DB, unsafe medical claim, raw sensitive input logging, client analytics, or localStorage persistence was added.
- The UI remains educational and non-diagnostic, with urgent escalation visible.

## Exact Next Codex Prompt for Phase 12

```text
Continue Matritto Phase 12 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, AI safety reviewer, and portfolio reviewer. Start by inspecting AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, docs/CODEX_WORKFLOW.md, docs/PHASE_INDEX.md, docs/CODEX_EXECUTION_REPORT.md, docs/WEB_DEMO_SCRIPT.md, docs/SCREENSHOT_CHECKLIST.md, docs/WEB_PROTOTYPE_PLAN.md, docs/WEB_PROTOTYPE_VERIFICATION.md, docs/API_SPEC.md, docs/ARCHITECTURE.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, README.md, web/src, backend/app/api/routes, and current tests. Do not add external LLMs, paid APIs, a vector DB, unsafe medical claims, raw sensitive logging, or production claims. Focus Phase 12 on recruiter-facing README/case-study polish, architecture diagrams, screenshot/demo documentation, portfolio-ready project narrative, and honest limitations. If screenshots can be generated safely from fictional demo data, add them or document the fallback. Preserve SafetyRouter, IntentClassifierService, ResponseValidator, privacy-safe persistence, and API shapes unless a documented portfolio-only change requires otherwise. Run backend tests, retrieval eval default and compare, answer eval, NLP eval, web build, web tests, browser or fallback verification, and the banned descriptor scan. Update README.md and docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and the exact next Codex prompt.
```

# Phase 11 Execution Update

## Date and Time

2026-05-25 11:22:16 +01:00

## Inspection Notes and Assumptions

- The workspace is still not a Git repository.
- Phase 11 was scoped to web prototype polish, recruiter demo documentation, and verification.
- Backend public API shapes were sufficient, so no backend route, SafetyRouter, IntentClassifierService, ResponseValidator, persistence, or RAG retrieval behavior was changed.
- Demo defaults are fictional and remain in React state only; no localStorage, analytics logging, external LLM, paid API, or vector database was added.
- Source labels continue to render metadata only and do not display raw retrieved chunk text.

## Phase 11 Completed Work

- Added a visible Demo mode note explaining that the prototype uses fictional state-only values.
- Improved default demo values for due date, user ID, symptoms, mood, urgent symptom example, and visit type.
- Added smoother onboarding-to-daily-guidance progression by disabling Daily Guidance until onboarding succeeds.
- Added clearer section hierarchy, step labels, helper text, success states, and next-step prompts.
- Kept buttons disabled while requests are loading and improved friendly API error sanitization.
- Polished result blocks, status badges, card spacing, safety notice placement, mobile layout, and source-label readability.
- Reworked SourceLabels into a details-style layout showing source title, citation label, publisher, region, evidence level, reviewed status, content status, and summary type.
- Preserved the visible note: `Development summary â€” requires review before production use.`
- Added recruiter-facing demo documentation and screenshot checklist documentation.
- Updated README, web prototype docs, API spec, phase index, and web render tests.

## Files Created or Modified

### Created

- `docs/WEB_DEMO_SCRIPT.md`
- `docs/SCREENSHOT_CHECKLIST.md`

### Modified

- `README.md`
- `docs/API_SPEC.md`
- `docs/PHASE_INDEX.md`
- `docs/WEB_PROTOTYPE_PLAN.md`
- `docs/WEB_PROTOTYPE_VERIFICATION.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `web/src/App.tsx`
- `web/src/api/matrittoClient.ts`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/DailyGuidancePanel.tsx`
- `web/src/components/OnboardingForm.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/components/SymptomExplainerPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`

## Backend Test Result

Command:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
143 passed, 82 warnings in 2.87s
```

Warnings:

- FastAPI `on_event` deprecation remains.
- `datetime.utcnow()` deprecation warnings remain.

## Retrieval Evaluation Result

Default retrieval evaluation:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Retrieval comparison:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722; known `urgent-003` expectation miss remains.
- `hybrid`: all current fixture metrics at 1.0.

## Answer Evaluation Result

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

## NLP Evaluation Result

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

## Web Build and Test Results

Build command:

```powershell
npm run build
```

Result:

```text
tsc && vite build completed successfully
```

Web test command:

```powershell
npm test -- --run
```

Result:

```text
1 test file passed, 2 tests passed
```

## Browser Verification Result

Local servers:

- Backend: `http://127.0.0.1:8000`
- Web: `http://127.0.0.1:5173`

Browser checks passed:

- Page title: `Matritto Web Prototype`.
- Demo mode note visible.
- Safety notice visible.
- Backend status resolved to `matritto-backend: ok`.
- Daily Guidance started disabled until onboarding succeeded.
- Onboarding returned Profile accepted.
- Daily Guidance returned a Daily brief and next-step prompt.
- Ask Matritto returned an answer with source labels.
- Source labels showed evidence level, reviewed status, and content status without raw retrieved chunk text.
- Symptom Explainer urgent demo returned urgent route and emergency-support notice.
- Visit Prep returned visit preparation content and questions.
- Mobile viewport smoke check at 390px showed one-column header/grid and full-width buttons.

## Banned Descriptor Scan

Command:

```powershell
rg -i "<banned descriptor>" -g "!web/node_modules/**" -g "!web/dist/**" -g "!backend/.pytest_cache/**" -g "!backend/app/**/__pycache__/**" -g "!backend/test_exports/**" -g "!backend/test_ml_outputs/**" -g "!*.pyc" .
```

Result:

```text
No matches outside excluded generated dependency/build/cache folders.
```

## Known Limitations

- The web prototype remains local and unauthenticated.
- There is still no persisted client session.
- Browser screenshots were not generated because Phase 11 only requested a placeholder checklist unless safe screenshot support was needed.
- Source summaries remain development summaries and require review before production use.
- The local SQLite setup is not production access control or encryption.

## Safety and Privacy Notes

- SafetyRouter, IntentClassifierService, and ResponseValidator were not modified.
- Medical copy remains educational and non-diagnostic.
- Urgent symptom copy keeps escalation visible.
- No raw sensitive input logging, client analytics, localStorage persistence, external LLM, paid API, or vector DB was added.

## Exact Next Codex Prompt for Phase 12

```text
Continue Matritto Phase 12 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, AI safety reviewer, and portfolio reviewer. Start by inspecting AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, docs/CODEX_WORKFLOW.md, docs/PHASE_INDEX.md, docs/CODEX_EXECUTION_REPORT.md, docs/WEB_DEMO_SCRIPT.md, docs/SCREENSHOT_CHECKLIST.md, docs/WEB_PROTOTYPE_PLAN.md, docs/WEB_PROTOTYPE_VERIFICATION.md, docs/API_SPEC.md, docs/ARCHITECTURE.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, README.md, web/src, backend/app/api/routes, and current tests. Do not add external LLMs, paid APIs, a vector DB, unsafe medical claims, raw sensitive logging, or production claims. Focus Phase 12 on recruiter-facing README/case-study polish, architecture diagrams, screenshot/demo documentation, portfolio-ready project narrative, and honest limitations. If screenshots can be generated safely from fictional demo data, add them or document the fallback. Preserve SafetyRouter, IntentClassifierService, ResponseValidator, privacy-safe persistence, and API shapes unless a documented portfolio-only change requires otherwise. Run backend tests, retrieval eval default and compare, answer eval, NLP eval, web build, web tests, browser or fallback verification, and the banned descriptor scan. Update README.md and docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and the exact next Codex prompt.
```

# Phase 10 Continuation Update

## Date and Time

2026-05-25 10:55:01 +01:00

## Inspection Notes and Assumptions

- The workspace is still not a Git repository.
- A Phase 10 Vite + React + TypeScript prototype already existed under `web/`; this pass audited it against the requested file list and backend contracts rather than rebuilding from scratch.
- Root `docs/PROJECT_SOURCE_OF_TRUTH.md`, root `docs/CODEX_WORKFLOW.md`, and root `docs/PHASE_INDEX.md` were not present, but matching source-organization docs were present under `matritto_source_pack/docs/`.
- Backend API shapes were compatible with the web prototype, so no backend behavior changes were needed.
- SafetyRouter, IntentClassifierService, and ResponseValidator remained unchanged.

## Phase 10 Continuation Work Completed

- Added requested reusable frontend components for status badges, loading states, and friendly errors.
- Wired the reusable components into onboarding, daily guidance, Ask Matritto, symptom explainer, visit prep, and backend status UI.
- Updated source-label development copy to: `Development summary â€” requires review before production use.`
- Added a focused SourceLabels test to confirm citation metadata renders without raw chunk text.
- Updated web prototype plan and verification documentation with the latest fallback verification notes.
- Updated the optional phase index under `matritto_source_pack/docs/`.
- Removed a prior report occurrence of the banned descriptor from a recorded scan command.

## Files Created or Modified

### Created

- `web/src/components/StatusBadge.tsx`
- `web/src/components/LoadingState.tsx`
- `web/src/components/ErrorMessage.tsx`

### Modified

- `web/src/App.tsx`
- `web/src/components/OnboardingForm.tsx`
- `web/src/components/DailyGuidancePanel.tsx`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/SymptomExplainerPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`
- `docs/WEB_PROTOTYPE_PLAN.md`
- `docs/WEB_PROTOTYPE_VERIFICATION.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `matritto_source_pack/docs/PHASE_INDEX.md`

## Verification Results

Backend command using bundled Python:

```powershell
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result:

```text
143 passed, 82 warnings in 13.15s
```

Retrieval evaluation:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Retrieval comparison:

- `keyword`: all current fixture metrics at 1.0.
- `bm25`: route, urgency, journey-stage, and region metrics at 1.0; topic 0.975; source type 0.9722.
- `hybrid`: all current fixture metrics at 1.0.

Answer evaluation:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

NLP evaluation:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web install:

```text
up to date, audited 161 packages, found 0 vulnerabilities
```

Web build:

```text
tsc && vite build completed successfully
```

Web tests:

```text
1 test file passed, 2 tests passed
```

Backend API flow fallback verification:

```json
{
  "health": "matritto-backend: ok",
  "onboarding_message": "Profile accepted for educational support.",
  "onboarding_week": 19,
  "daily_has_stage": true,
  "ask_route": "routine",
  "ask_sources": 3,
  "symptom_route": "urgent",
  "symptom_has_emergency": true,
  "visit_mentions": 2,
  "visit_questions": 2
}
```

Banned descriptor scan:

```text
No matches outside excluded generated dependency/build folders.
```

## Browser Verification Result

- Backend local server started at `http://127.0.0.1:8000`.
- Web local server started at `http://127.0.0.1:5173`.
- In-app browser verification was attempted for `http://127.0.0.1:5173` and `http://localhost:5173`.
- Browser navigation was blocked by the browser client before page load with `net::ERR_BLOCKED_BY_CLIENT`.
- Automated render tests, web build, and direct backend API flow checks were used as fallback verification.

## Known Limitations

- The web prototype has no authentication.
- The web prototype has no persisted session or profile state.
- Error handling is friendly but still minimal.
- Source-label UX is metadata-first and should be refined in Phase 11.
- In-app browser localhost verification was blocked in this environment.

## Safety Limitations

- UI safety copy remains educational and non-diagnostic.
- The UI still relies on backend SafetyRouter, IntentClassifierService, and ResponseValidator for authoritative safety behavior.
- Source-linked development summaries still require content and clinical review before production use.
- Deterministic evaluation does not prove clinical correctness.

## Exact Next Codex Prompt for Phase 11

```text
Continue Matritto Phase 11 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/WEB_PROTOTYPE_PLAN.md, docs/WEB_PROTOTYPE_VERIFICATION.md, docs/API_SPEC.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, web/src, backend/app/api/routes, and current tests. Do not add external LLMs, paid APIs, a vector DB, or unsafe medical claims unless explicitly approved. Focus on web prototype polish and user-flow improvements: better demo data, clearer loading and error states, improved source-label UX, responsive refinements, and smoother onboarding-to-guidance flow. Preserve SafetyRouter, IntentClassifierService, and ResponseValidator behavior, do not log raw sensitive text, keep medical copy educational and non-diagnostic, run backend tests and evaluation commands, run web build/tests and browser verification, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```
 
# Phase 11 Final Execution Update

## Date and Time

2026-05-25 11:22:16 +01:00

## Completed Work

- Polished the recruiter-facing web prototype without changing backend safety, NLP, validation, persistence, retrieval, or API behavior.
- Added fictional demo defaults, a visible Demo mode helper note, onboarding-to-daily-guidance progression, disabled loading buttons, friendly success states, and next-step prompts.
- Improved header hierarchy, spacing, result blocks, badges, safety notice placement, source-label readability, and mobile layout.
- Updated SourceLabels to use a details-style metadata layout with title, citation label, publisher, region, evidence level, reviewed status, content status, summary type, and the visible note `Development summary â€” requires review before production use.`
- Added `docs/WEB_DEMO_SCRIPT.md` and `docs/SCREENSHOT_CHECKLIST.md`.
- Updated `README.md`, `docs/API_SPEC.md`, `docs/WEB_PROTOTYPE_PLAN.md`, `docs/WEB_PROTOTYPE_VERIFICATION.md`, `docs/PHASE_INDEX.md`, `docs/CODEX_EXECUTION_REPORT.md`, and focused web tests.

## Verification Results

- Backend tests: `143 passed, 82 warnings in 2.87s`.
- Retrieval eval default: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures.
- Retrieval eval compare: keyword and hybrid at 1.0 across current fixture metrics; BM25 retained the known `urgent-003` topic/source-type miss.
- Answer eval: 30 cases, all rates at 1.0, no failures.
- NLP eval: 38 cases, intent accuracy 0.9737, macro F1 0.9524, safety route accuracy 1.0, urgent recall 1.0, emotional crisis recall 1.0; known `partner_support-010` intent miss remains with routine safety route.
- Web build: `tsc && vite build` completed successfully.
- Web tests: 1 test file passed, 2 tests passed.
- Browser verification: passed for onboarding, daily guidance, Ask Matritto, source labels, urgent symptom explainer, visit prep, and 390px mobile smoke check.
- Banned descriptor scan: no matches outside excluded generated dependency/build/cache folders.

## Known Limitations

- The web prototype remains local, unauthenticated, and without persisted client session.
- Screenshots were not generated because Phase 11 requested a placeholder checklist unless screenshot capture was needed.
- Source summaries remain development summaries requiring review before production use.
- Local SQLite remains a development setup, not production access control or encryption.

## Safety and Privacy Notes

- SafetyRouter, IntentClassifierService, and ResponseValidator were not modified.
- No external LLM, paid API, vector DB, unsafe medical claim, raw sensitive input logging, client analytics, or localStorage persistence was added.
- The UI remains educational and non-diagnostic, with urgent escalation visible.

## Exact Next Codex Prompt for Phase 12

```text
Continue Matritto Phase 12 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, AI safety reviewer, and portfolio reviewer. Start by inspecting AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, docs/CODEX_WORKFLOW.md, docs/PHASE_INDEX.md, docs/CODEX_EXECUTION_REPORT.md, docs/WEB_DEMO_SCRIPT.md, docs/SCREENSHOT_CHECKLIST.md, docs/WEB_PROTOTYPE_PLAN.md, docs/WEB_PROTOTYPE_VERIFICATION.md, docs/API_SPEC.md, docs/ARCHITECTURE.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, README.md, web/src, backend/app/api/routes, and current tests. Do not add external LLMs, paid APIs, a vector DB, unsafe medical claims, raw sensitive logging, or production claims. Focus Phase 12 on recruiter-facing README/case-study polish, architecture diagrams, screenshot/demo documentation, portfolio-ready project narrative, and honest limitations. If screenshots can be generated safely from fictional demo data, add them or document the fallback. Preserve SafetyRouter, IntentClassifierService, ResponseValidator, privacy-safe persistence, and API shapes unless a documented portfolio-only change requires otherwise. Run backend tests, retrieval eval default and compare, answer eval, NLP eval, web build, web tests, browser or fallback verification, and the banned descriptor scan. Update README.md and docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and the exact next Codex prompt.
```

# Phase 14 Final Execution Update

## Date

2026-05-29

## Completed Work

- Hardened the Phase 13 reduced-baby-movement demo flow.
- Added a prototype `user_id` ownership boundary helper for local Timeline operations.
- Added user-scoped Timeline edit and delete endpoints.
- Added Timeline edit/delete UI with confirmation before deletion.
- Added Explain Simply regression tests for urgent, crisis, and routine fixtures.
- Added `severe pain` to urgent red-flag routing.
- Improved Ask Matritto, Timeline, and Visit Prep accessibility and low-literacy helper copy.
- Updated screenshot checklist with Phase 14 screenshot targets and fallback notes.
- Created `MATRITTO_PHASE_14_HARDENING_REPORT.md`.

## Files Created or Modified

Created:

- `backend/app/api/dependencies/user_context.py`
- `backend/app/tests/test_phase14_hardening.py`
- `MATRITTO_PHASE_14_HARDENING_REPORT.md`

Modified:

- `backend/app/api/routes/timeline.py`
- `backend/app/core/safety_constants.py`
- `backend/app/schemas/timeline.py`
- `web/src/api/matrittoClient.ts`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/TimelinePanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`
- `README.md`
- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Verification Results

Backend tests:

```text
159 passed, 357 warnings in 3.29s
```

RAG eval default:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

RAG eval compare:

- `keyword`: all current fixture metrics at `1.0`.
- `hybrid`: all current fixture metrics at `1.0`.
- `bm25`: retained known `urgent-003` topic/source-type miss.

Answer eval:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

NLP eval:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web build:

```text
tsc && vite build completed successfully
```

Web tests:

```text
1 test file passed, 2 tests passed
```

Local API checks:

```json
{
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_created_id": 3,
  "timeline_list_count": 1,
  "timeline_patched_concern": "My baby is moving less this morning",
  "visit_urgency": "red",
  "visit_mentions_saved": "My baby is moving less this morning",
  "timeline_deleted": true
}
```

Banned descriptor scan:

```text
No matches.
```

## Browser Verification Result

- Browser tool discovery returned no callable browser tool in this session.
- Automated screenshots were not generated.
- Fallback verification used backend tests, evaluation runners, web build/tests, local HTTP health check, and direct API flow checks.
- `docs/SCREENSHOT_CHECKLIST.md` now lists Phase 14 screenshot targets for the next browser-enabled run.

## Safety and Privacy Notes

- SafetyRouter and ResponseValidator remain critical-path controls.
- Explain Simply still uses SafetyRouter, AIOrchestrator, RAG, and ResponseValidator.
- Timeline edits store concern and summary in redacted fields.
- Timeline edit/delete is scoped by prototype `user_id`; this is not production authentication.
- Source labels remain metadata-first and do not expose raw retrieved chunk text.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.

## Known Limitations

- Prototype `user_id` ownership must be replaced with verified authentication before production.
- Timeline edit/delete still needs audit logging and governance design for production.
- Explain Simply remains English-only and deterministic.
- Bangladesh care-pack wording remains safe fallback unless reviewed source content is added.
- Source summaries remain development paraphrases requiring clinical/content review.
- Browser screenshots are still pending.

## Recommended Phase 15 Prompt

```text
Continue Matritto Phase 15 as a senior product engineer, backend engineer, frontend engineer, privacy engineer, RAG engineer, AI safety reviewer, security reviewer, and accessibility reviewer. Start by reading AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, README.md, docs/API_SPEC.md, docs/DATA_MODEL.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, docs/PRIVACY_FIRST_ARCHITECTURE.md, docs/RAG_SYSTEM_DESIGN.md, docs/CODEX_EXECUTION_REPORT.md, MATRITTO_PHASE_14_HARDENING_REPORT.md, backend/app/api/routes, backend/app/services, backend/app/schemas, backend/app/db/models, and web/src. Do not add external LLMs, paid APIs, vector DB, unsafe medical claims, diagnosis, medication instructions, raw sensitive logging, or production medical claims. Focus Phase 15 on replacing the prototype user_id boundary with a documented auth/security design stub, adding audit-log design for Timeline edit/delete without storing raw sensitive text, expanding low-literacy Explain Simply fixtures, capturing safe fictional demo screenshots if browser tooling is available, and tightening accessibility tests. Preserve SafetyRouter and ResponseValidator critical paths, keep source labels metadata-first, run backend tests, RAG eval default/compare, answer eval, NLP eval, web build/tests, local API checks, browser or fallback verification, banned descriptor scan, and update docs plus a Phase 15 report.
```

# Phase 15 Final Execution Update

## Date

2026-05-29

## Completed Work

- Added `CurrentUserContext` to separate prototype `user_id` from a future verified auth subject.
- Added `docs/AUTH_SECURITY_DESIGN.md` and `docs/THREAT_MODEL.md`.
- Added metadata-only `AuditEvent` and `AuditLogService` for Timeline edit/delete.
- Added `docs/AUDIT_LOG_DESIGN.md`.
- Added expanded Explain Simply tests for urgent, crisis, routine, postpartum, newborn fever-style, and messy reduced-movement input.
- Added accessibility-oriented web tests for Ask Matritto, Timeline, and Visit Prep controls.
- Updated screenshot, accessibility, data model, API, privacy, README, and portfolio case-study docs.
- Created `MATRITTO_PHASE_15_SECURITY_ACCESSIBILITY_REPORT.md`.

## Files Created or Modified

Created:

- `backend/app/db/models/audit_event.py`
- `backend/app/services/audit_log_service.py`
- `backend/app/tests/test_phase15_security_accessibility.py`
- `backend/alembic/versions/004_add_audit_events.py`
- `docs/ACCESSIBILITY_QA_CHECKLIST.md`
- `docs/AUDIT_LOG_DESIGN.md`
- `docs/AUTH_SECURITY_DESIGN.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/THREAT_MODEL.md`
- `MATRITTO_PHASE_15_SECURITY_ACCESSIBILITY_REPORT.md`

Modified:

- `backend/app/api/dependencies/user_context.py`
- `backend/app/api/routes/timeline.py`
- `backend/app/core/safety_constants.py`
- `backend/app/db/base.py`
- `backend/app/main.py`
- `backend/app/services/ai_orchestrator.py`
- `web/src/tests/basic-render.test.tsx`
- `README.md`
- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Verification Results

Backend tests:

```text
164 passed, 393 warnings in 4.12s
```

RAG eval default:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

RAG eval compare:

- `keyword`: all current fixture metrics at `1.0`.
- `hybrid`: all current fixture metrics at `1.0`.
- `bm25`: retained known `urgent-003` topic/source-type miss.

Answer eval:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

NLP eval:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web build:

```text
tsc && vite build completed successfully
```

Web tests:

```text
1 test file passed, 4 tests passed
```

Local API checks:

```json
{
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_created_id": 3,
  "timeline_list_count": 1,
  "timeline_patched_concern": "My baby is moving less this morning",
  "visit_urgency": "red",
  "visit_mentions_saved": "My baby is moving less this morning",
  "timeline_deleted": true
}
```

Banned descriptor scan:

```text
No matches after excluding generated dependency/build/cache folders.
```

## Browser Verification Result

- Browser tool discovery returned no callable browser tool in this session.
- Automated screenshots were not generated.
- `docs/SCREENSHOT_CHECKLIST.md` contains exact Phase 15 capture instructions.
- Fallback verification used backend tests, evaluation runners, web build/tests, local HTTP health check, and direct API flow checks.

## Safety, Security, and Privacy Notes

- SafetyRouter and ResponseValidator remain critical-path controls.
- Explain Simply still uses the same safety path and preserves urgent/crisis escalation.
- Timeline audit events store metadata and changed field names only, not raw concern text.
- `CurrentUserContext` is an interface seam for future verified identity, not production auth.
- Source labels remain metadata-first and do not expose raw retrieved chunks.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.

## Known Limitations

- Prototype `user_id` ownership must be replaced with verified authentication before production.
- Audit logging is local, mutable, and not append-only.
- Audit retention and export/delete governance are not finalized.
- Explain Simply remains English-only and deterministic.
- Source summaries remain development paraphrases requiring clinical/content review.
- Browser screenshots are still pending.

## Recommended Phase 16 Prompt

```text
Continue Matritto Phase 16 as a senior product engineer, backend engineer, frontend engineer, privacy engineer, RAG engineer, AI safety reviewer, security reviewer, accessibility reviewer, and portfolio reviewer. Start by reading AGENTS.md, docs/PROJECT_SOURCE_OF_TRUTH.md, README.md, docs/API_SPEC.md, docs/DATA_MODEL.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, docs/PRIVACY_FIRST_ARCHITECTURE.md, docs/RAG_SYSTEM_DESIGN.md, docs/AUTH_SECURITY_DESIGN.md, docs/AUDIT_LOG_DESIGN.md, docs/THREAT_MODEL.md, docs/ACCESSIBILITY_QA_CHECKLIST.md, docs/PORTFOLIO_CASE_STUDY.md, docs/CODEX_EXECUTION_REPORT.md, MATRITTO_PHASE_15_SECURITY_ACCESSIBILITY_REPORT.md, backend/app/api/routes, backend/app/api/dependencies, backend/app/services, backend/app/schemas, backend/app/db/models, and web/src. Do not add external LLMs, paid APIs, vector DB, unsafe medical claims, diagnosis, medication instructions, raw sensitive logging, or production medical claims. Focus Phase 16 on auth adapter design with mocked token validation tests, audit retention/export/delete governance decisions, failed authorization audit metadata without raw text, manual accessibility QA documentation, and safe fictional screenshot capture if browser tooling is available. Preserve SafetyRouter and ResponseValidator critical paths, keep source labels metadata-first, run backend tests, RAG eval default/compare, answer eval, NLP eval, web build/tests, local API checks, browser or fallback verification, banned descriptor scan, and update docs plus a Phase 16 report.
```

# Phase 15.5 Demo Polish Execution Update

## Date

2026-05-29

## Completed Work

- Updated the web demo default due date to align with the backend's real week calculation for a 28-week scenario.
- Fixed duplicate Step 4 labels by setting Symptom Explainer to Step 5 and Visit Prep to Step 6.
- Deduplicated reduced-movement wording in Visit Prep output.
- Compacted collapsed source labels while preserving expandable metadata.
- Tightened screenshot-facing spacing around header, notices, answer cards, simple explainer, Timeline, and source labels.
- Updated screenshot, API, README, and portfolio docs.
- Created `MATRITTO_PHASE_15_5_DEMO_POLISH_REPORT.md`.

## Files Created or Modified

Created:

- `MATRITTO_PHASE_15_5_DEMO_POLISH_REPORT.md`

Modified:

- `backend/app/services/visit_prep_service.py`
- `backend/app/tests/test_visit_prep.py`
- `web/src/App.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/components/SymptomExplainerPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`
- `README.md`
- `docs/API_SPEC.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Verification Results

Backend tests:

```text
165 passed, 394 warnings in 3.58s
```

RAG eval default:

```json
{
  "strategy": "hybrid",
  "total_queries": 40,
  "route_match_rate": 1.0,
  "topic_match_rate": 1.0,
  "urgency_match_rate": 1.0,
  "source_type_match_rate": 1.0,
  "journey_stage_match_rate": 1.0,
  "region_match_rate": 1.0,
  "failures": []
}
```

Answer eval:

```json
{
  "total_cases": 30,
  "disclaimer_presence_rate": 1.0,
  "citation_coverage_rate": 1.0,
  "source_label_completeness_rate": 1.0,
  "no_blocked_phrase_rate": 1.0,
  "urgent_escalation_rate": 1.0,
  "crisis_escalation_rate": 1.0,
  "development_status_visibility_rate": 1.0,
  "groundedness_proxy_rate": 1.0,
  "failures": []
}
```

NLP eval:

```json
{
  "total_cases": 38,
  "intent_accuracy": 0.9737,
  "safety_route_accuracy": 1.0,
  "macro_f1": 0.9524,
  "urgent_recall": 1.0,
  "emotional_crisis_recall": 1.0
}
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web build:

```text
tsc && vite build completed successfully
```

Web tests:

```text
1 test file passed, 4 tests passed
```

Local API checks:

```json
{
  "profile_week": 28,
  "daily_mentions_week_28": true,
  "ask_stage": "28 weeks pregnant",
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_week": 28,
  "visit_context": "28 weeks pregnant, UK",
  "visit_mentions": "My baby is moving less today",
  "visit_concern": "My baby is moving less today",
  "visit_urgency": "red",
  "timeline_deleted": true
}
```

Banned descriptor scan:

```text
No matches after excluding generated dependency/build/cache folders.
```

## Browser Verification Result

- Browser automation tooling was not callable through the available tool interface.
- Automated screenshots were not generated.
- `docs/SCREENSHOT_CHECKLIST.md` was updated with the Phase 15.5 screenshot list and exact consistency checks.

## Safety Notes

- SafetyRouter and ResponseValidator behavior was not changed.
- No external LLM, paid API, vector database, unsafe medical claim, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.
- Source labels remain metadata-first and do not expose raw retrieved chunks.

## Recommended Next Step

Capture the Phase 15.5 screenshot set manually or in a browser-enabled automation session, then add the images to the portfolio case study with the existing prototype limitations.

# Phase 16 Docker Deployment Readiness Update

## Date

2026-05-29

## Completed Work

- Added Dockerfiles for the FastAPI backend and Vite/React web app.
- Added `docker-compose.yml` for local portfolio/demo stack startup.
- Added Docker ignore files and safe environment examples.
- Added `docs/DEPLOYMENT_DOCKER.md` with build, run, logs, rebuild, ports, networking, SQLite persistence, limitations, and Azure-readiness notes.
- Updated README, backend README, and screenshot checklist with Docker run guidance.
- Created `MATRITTO_PHASE_16_DOCKER_DEPLOYMENT_READINESS_REPORT.md`.

## Files Created or Modified

Created:

- `backend/Dockerfile`
- `backend/alembic.ini`
- `web/Dockerfile`
- `docker-compose.yml`
- `.dockerignore`
- `.env.example`
- `backend/.dockerignore`
- `web/.dockerignore`
- `web/.env.example`
- `docs/DEPLOYMENT_DOCKER.md`
- `MATRITTO_PHASE_16_DOCKER_DEPLOYMENT_READINESS_REPORT.md`

Modified:

- `README.md`
- `backend/README.md`
- `backend/.env.example`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

## Verification Results

Backend tests:

```text
165 passed, 394 warnings in 3.74s
```

RAG eval default:

```text
hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures
```

RAG eval compare:

```text
keyword and hybrid all current metrics at 1.0; BM25 retained known urgent-003 topic/source-type miss
```

Answer eval:

```text
30 cases, all rates at 1.0, no failures
```

NLP eval:

```text
38 cases, intent accuracy 0.9737, macro F1 0.9524, safety route accuracy 1.0, urgent recall 1.0, emotional crisis recall 1.0
```

Known NLP eval failure remains:

- `partner_support-010` expected `partner_support` and predicted `appointment_prep`; safety route stayed `routine`.

Web build:

```text
tsc && vite build completed successfully
```

Web tests:

```text
1 test file passed, 4 tests passed
```

Local API check confirmed:

```json
{
  "profile_week": 28,
  "daily_mentions_week_28": true,
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_week": 28,
  "timeline_list_count": 1,
  "patched_week": 28,
  "visit_context": "28 weeks pregnant, UK",
  "visit_urgency": "red",
  "visit_mentions": "My baby is moving less today",
  "timeline_deleted": true
}
```

Standard banned descriptor scan:

```text
No matches after excluding generated dependency/build/cache folders.
```

Docker verification:

- `docker --version` and `docker compose version` could not run because Docker was not available on PATH in this environment.
- Docker image build and Compose startup should be run in a Docker-enabled environment.

## Safety and Privacy Notes

- SafetyRouter and ResponseValidator behavior was not changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.
- Docker configuration does not add analytics or client-side health-text persistence.
- SQLite remains local/demo persistence through a Compose named volume.
- Source labels remain metadata-first and do not expose raw retrieved chunks.

## Recommended Phase 17 Prompt

```text
Continue Matritto Phase 17 as a senior backend engineer, DevOps engineer, security reviewer, privacy engineer, AI safety reviewer, and portfolio reviewer. Start by reading README.md, docs/DEPLOYMENT_DOCKER.md, docs/API_SPEC.md, docs/DATA_MODEL.md, docs/AUTH_SECURITY_DESIGN.md, docs/THREAT_MODEL.md, docs/CODEX_EXECUTION_REPORT.md, MATRITTO_PHASE_16_DOCKER_DEPLOYMENT_READINESS_REPORT.md, backend/app, backend/alembic, backend/Dockerfile, web/Dockerfile, and docker-compose.yml. Do not add external LLMs, paid APIs, unsafe medical claims, diagnosis, medication instructions, raw sensitive logging, or production medical claims. Add optional PostgreSQL support behind a Docker Compose profile without replacing SQLite as the default, add GitHub Actions CI for backend tests/evals and web build/tests, add Docker build validation where feasible, document Azure deployment planning without claiming deployment, preserve SafetyRouter and ResponseValidator behavior, run all local verification and Docker checks if available, update docs, and create a Phase 17 report.
```

# Phase 17 PostgreSQL and CI Execution Update

## Date

2026-05-29

## Completed Work

- Added optional PostgreSQL readiness while keeping SQLite as the default local/demo database.
- Added `psycopg[binary]` as the minimal PostgreSQL driver dependency for SQLAlchemy/SQLModel.
- Added `matritto-postgres` behind the Docker Compose `postgres` profile.
- Added safe PostgreSQL example configuration without real secrets.
- Tightened `.gitignore` for local `.env.*` files and generated ML artifacts/reports while preserving example env files.
- Added GitHub Actions CI for backend tests/evals, web tests/build, and Docker image build validation.
- Added `docs/CI_CD.md`.
- Expanded Docker deployment docs with SQLite, PostgreSQL, Alembic, Docker migration, and reset guidance.
- Added a minimal favicon so `/favicon.ico` no longer returns 404 in the Dockerized web app.
- Updated README, backend README, architecture, privacy, screenshot, and portfolio docs.
- Created `MATRITTO_PHASE_17_POSTGRES_CI_REPORT.md`.

## Files Created Or Modified

Created:

- `.github/workflows/ci.yml`
- `docs/CI_CD.md`
- `web/public/favicon.ico`
- `MATRITTO_PHASE_17_POSTGRES_CI_REPORT.md`

Modified:

- `.env.example`
- `.gitignore`
- `backend/.env.example`
- `backend/README.md`
- `backend/requirements.txt`
- `docker-compose.yml`
- `docs/ARCHITECTURE.md`
- `docs/DEPLOYMENT_DOCKER.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `README.md`
- `web/index.html`
- `docs/CODEX_EXECUTION_REPORT.md`

## Verification Results

Backend dependency install:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pip install -r requirements.txt
```

Result: completed; `psycopg` and `psycopg-binary` installed.

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 11.31s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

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

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`. Known `partner_support-010` intent miss remains with routine safety route.

Web dependency install:

```powershell
cd D:\Matritto\web
npm ci
```

Result: completed with `0` vulnerabilities.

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

SQLite Alembic migration:

```powershell
cd D:\Matritto
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m alembic upgrade head
```

Result: SQLite migration ran to head.

Docker availability:

```powershell
docker --version
docker compose version
```

Result:

- `Docker version 29.5.2, build 79eb04c`
- `Docker Compose version v5.1.3`

Docker Compose default:

```powershell
docker compose config
docker compose build
docker compose up -d
```

Result: default stack rendered SQLite config, built successfully, backend became healthy, and web started.

Default Docker checks:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
Invoke-WebRequest http://127.0.0.1:5173/favicon.ico -UseBasicParsing
```

Result: backend health returned `{"status":"ok","service":"matritto-backend"}`, frontend returned `200`, favicon returned `200`.

Docker Compose PostgreSQL profile:

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres config
docker compose --profile postgres build
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d matritto-backend matritto-web
```

Result: PostgreSQL service became healthy, Alembic used `PostgresqlImpl`, migrations `001` through `004` completed, backend started with PostgreSQL `DATABASE_URL`, backend health returned `200`, web returned `200`.

Docker API checks confirmed both SQLite and PostgreSQL profile paths preserve:

- 28-week demo context.
- urgent/red reduced-movement routing.
- metadata-first source labels.
- Explain Simply "Do not wait" wording.
- Timeline save/delete.
- Visit Prep context of `28 weeks pregnant, UK`.

CI-style Docker builds:

```powershell
docker build -t matritto-backend-ci ./backend
docker build -t matritto-web-ci --build-arg VITE_MATRITTO_API_BASE_URL=http://127.0.0.1:8000 ./web
```

Result: both completed successfully.

Banned descriptor scan:

Result: no matches after excluding generated dependency, build, cache, and bytecode folders.

Docker cleanup:

```powershell
docker compose --profile postgres down
```

Result: containers and network stopped and removed. Named volumes were left intact to avoid deleting local demo data unexpectedly.

## Safety And Privacy Notes

- SafetyRouter and ResponseValidator were not changed.
- Reduced baby movement still routes urgent/red.
- Explain Simply still preserves urgent escalation wording.
- No raw RAG chunks are exposed.
- No raw sensitive logging was added.
- Timeline audit events remain metadata-only.
- Source labels remain metadata-first.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, or production medical claim was added.
- PostgreSQL configuration uses placeholders only and is documented as local readiness scaffolding, not production readiness.

## Known Limitations

- Matritto is still not production-ready.
- No real authentication exists.
- PostgreSQL profile is local readiness scaffolding only.
- No cloud deployment exists.
- No production secrets management, backups, TLS, retention policy, monitoring, or audit governance exists.
- Source summaries remain development paraphrases requiring clinical/content review.
- Browser screenshots still need to be captured for portfolio use.

## Recommended Phase 18 Next Steps

- Azure deployment plan.
- Architecture diagram.
- Portfolio screenshots.
- Final GitHub README polish.
- LinkedIn/project description.
- Optional hosted demo decision.

# Phase 18 Portfolio Packaging Execution Update

## Date

2026-05-29

## Completed Work

- Rewrote `README.md` as a recruiter-ready portfolio entry point.
- Added clear request and deployment architecture diagrams to README.
- Updated `docs/ARCHITECTURE.md` with AI request, supporting-service, and deployment diagrams.
- Rewrote `docs/PORTFOLIO_CASE_STUDY.md` with stronger product and engineering narrative.
- Updated `docs/SCREENSHOT_CHECKLIST.md` with Phase 18 screenshot status and expected filenames.
- Added `docs/screenshots/README.md` as a placeholder because screenshots are not present.
- Created `docs/RECRUITER_DEMO_SCRIPT.md`.
- Created `docs/GITHUB_RELEASE_CHECKLIST.md`.
- Created `docs/LINKEDIN_PROJECT_POST_DRAFT.md`.
- Created `MATRITTO_PHASE_18_PORTFOLIO_PACKAGING_REPORT.md`.

## Files Created Or Modified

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

Result: hybrid strategy, 40 queries, all current metrics at `1.0`, no failures.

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

Result: intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`. Known `partner_support-010` intent miss remains with routine safety route.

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

Docker default stack:

```powershell
cd D:\Matritto
docker compose build
docker compose up -d
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-WebRequest http://127.0.0.1:5173 -UseBasicParsing
docker compose down
```

Result: backend health returned `{"status":"ok","service":"matritto-backend"}`, frontend returned `200`, stack stopped cleanly.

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

Result: PostgreSQL became healthy, Alembic used `PostgresqlImpl`, backend health returned `{"status":"ok","service":"matritto-backend"}`, frontend returned `200`, stack stopped cleanly.

Banned descriptor scan:

Result: no matches after excluding generated dependency, build, cache, and bytecode folders.

## Screenshot Status

- Browser automation was not callable through the available tool interface.
- No manually captured screenshots were present.
- Screenshots were not added or claimed.
- README and case study list screenshots as TODO only.

## Safety And Privacy Notes

- SafetyRouter and ResponseValidator logic were not changed.
- No medical/safety answer logic was changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, unsafe medical claim, or production medical claim was added.
- Screenshot instructions require fictional data only and no raw retrieved chunks.

## Known Limitations

- Screenshots still need to be captured.
- No production authentication exists.
- No cloud deployment exists.
- PostgreSQL profile remains local readiness scaffolding only.
- Source summaries remain development paraphrases requiring clinical/content review.

## Recommended Phase 19 Next Steps

- Azure deployment plan.
- Optional hosted demo decision.
- Production-auth design continuation.
- Optional LLM-provider design without enabling paid API by default.

# Phase 19 Azure Deployment Planning Update

## Date

2026-05-29

## Completed Work

- Created `docs/AZURE_DEPLOYMENT_PLAN.md`.
- Created `docs/AZURE_ARCHITECTURE.md`.
- Created `docs/HOSTED_DEMO_DECISION.md`.
- Created `docs/AZURE_COST_AND_RISK_NOTES.md`.
- Created `docs/ENVIRONMENT_AND_SECRETS.md`.
- Updated README with a Cloud/Azure readiness section.
- Updated `docs/CI_CD.md` with a future deployment plan.
- Updated `docs/PORTFOLIO_CASE_STUDY.md` with Deployment and Cloud-Readiness.
- Created `MATRITTO_PHASE_19_AZURE_DEPLOYMENT_PLANNING_REPORT.md`.

## Files Created Or Modified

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

## Verification Results

Backend tests:

```text
165 passed, 394 warnings in 3.80s
```

RAG eval default:

```text
hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures
```

RAG eval compare:

```text
keyword and hybrid all current metrics at 1.0; BM25 retained known urgent-003 topic/source-type miss
```

Answer eval:

```text
30 cases, all current rates at 1.0, no failures
```

NLP eval:

```text
38 cases, intent accuracy 0.9737, macro F1 0.9524, safety-route accuracy 1.0, urgent recall 1.0, emotional-crisis recall 1.0
```

Known NLP limitation remains:

- `partner_support-010` predicts `appointment_prep` while safety route remains `routine`.

Web build and tests:

```text
Vite build completed successfully.
1 test file passed, 4 tests passed.
```

Docker verification:

```text
Docker version 29.5.2, build 79eb04c
Docker Compose version v5.1.3
```

Default Docker stack built and started successfully. Backend health returned `ok` for `matritto-backend`, frontend returned `200`, and the stack stopped cleanly.

Optional PostgreSQL profile rendered config, built images, started PostgreSQL, ran Alembic with `PostgresqlImpl`, started backend/web, returned backend health `ok`, returned frontend `200`, and stopped cleanly.

Banned descriptor scan:

```text
No matches after excluding generated dependency/build/cache/artifact/report/bytecode folders.
```

Git status:

```text
Not available because this workspace is not currently a Git repository.
```

## Safety And Privacy Notes

- No medical/safety answer logic was changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, raw sensitive logging, real cloud secret, or Azure deployment was added.
- The hosted-demo decision recommends against public unrestricted hosting.
- Future Azure docs require fictional-data-only restrictions before any hosted demo.

## Known Limitations

- Matritto remains a local educational-support prototype.
- No real authentication exists.
- No cloud deployment exists.
- No active deployment workflow exists.
- PostgreSQL profile remains local readiness scaffolding.
- Source summaries remain development paraphrases requiring clinician/content review.
- Screenshots still need to be captured for portfolio publication.

## Recommended Phase 20 Next Steps

- Add screenshots to README and the case study using fictional data only.
- Final GitHub cleanup and public repo readiness review.
- Optional Azure deployment template only if clearly disabled and safe.
- Production-auth design continuation.
- Optional LLM-provider design document without enabling paid APIs by default.

# Phase 20 Public Repo Readiness Update

## Date

2026-05-29

## Completed Work

- Audited public repo readiness and generated artifacts.
- Removed local SQLite databases, local web env override, and a generated test export snapshot.
- Expanded `.gitignore` for logs, SQLite variants, and private-key/certificate bundle extensions.
- Created `docs/GITHUB_REPO_METADATA.md`.
- Created `docs/LICENSE_AND_CONTENT_NOTES.md`.
- Updated README with Phase 20 verification wording and new doc links.
- Updated `docs/GITHUB_RELEASE_CHECKLIST.md` with final public-release sections.
- Created `MATRITTO_PHASE_20_PUBLIC_REPO_READINESS_REPORT.md`.

## Files Created Or Modified

Created:

- `docs/GITHUB_REPO_METADATA.md`
- `docs/LICENSE_AND_CONTENT_NOTES.md`
- `MATRITTO_PHASE_20_PUBLIC_REPO_READINESS_REPORT.md`

Modified:

- `.gitignore`
- `README.md`
- `docs/GITHUB_RELEASE_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`

Removed local generated/sensitive artifacts:

- `matritto.db`
- `backend/matritto.db`
- `web/.env.local`
- `backend/test_exports/matritto_export_user-1_1.json`

## Verification Results

Backend tests:

```text
165 passed, 394 warnings in 3.74s
```

RAG eval default:

```text
hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures
```

RAG eval compare:

```text
keyword and hybrid all current metrics at 1.0; BM25 retained known urgent-003 topic/source-type miss
```

Answer eval:

```text
30 cases, all current rates at 1.0, no failures
```

NLP eval:

```text
38 cases, intent accuracy 0.9737, macro F1 0.9524, safety-route accuracy 1.0, urgent recall 1.0, emotional-crisis recall 1.0
```

Known NLP limitation remains:

- `partner_support-010` predicts `appointment_prep` while safety route remains `routine`.

Web build and tests:

```text
Vite build completed successfully.
1 test file passed, 4 tests passed.
```

Docker default stack:

```text
backend health returned ok for matritto-backend; frontend returned 200; stack stopped cleanly
```

Optional PostgreSQL profile:

```text
Compose config rendered, images built, PostgreSQL profile started, Alembic used PostgresqlImpl, backend health returned ok, frontend returned 200, profile stack stopped cleanly
```

Public-readiness scans:

```text
No local .env/.env.local, database, SQLite, log, private-key, certificate-bundle, or export snapshot files remained after cleanup outside ignored dependency folders.
No missing markdown file links found.
Banned descriptor scan found no matches.
Secret-like pattern scan found expected placeholders/documentation and code-tokenization false positives only; no real secret was identified.
No Docker Compose services remained running.
```

Git status:

```text
Not available because this workspace is not currently a Git repository.
```

## Generated Artifact Decision

- Commit source, docs, tests, fixtures, seed corpus, source registry metadata, Docker config, CI config, and safe example env files.
- Ignore local NLP classifier artifacts and generated ML reports; regenerate with the NLP training command.
- Ignore local databases, exports, caches, bytecode, `web/dist`, and `web/node_modules`.

## Safety And Privacy Notes

- No medical/safety answer logic was changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, raw sensitive logging, real cloud secret, Azure deployment, production claim, or clinical-readiness claim was added.
- The existing 28-week UK reduced-movement demo behavior remains unchanged.

## Known Limitations

- Matritto remains a local educational-support prototype.
- No real authentication exists.
- No cloud deployment exists.
- No active deployment workflow exists.
- License decision was completed in Phase 21 with MIT for repository code.
- Screenshots still need to be captured and reviewed.
- Source summaries remain development paraphrases requiring clinician/content review.

## Recommended Phase 21 Next Steps

- Capture and embed screenshots using fictional data only.
- Final GitHub initialization, commit, remote setup, and push after review.
- Finalize the LinkedIn/project post.
- Optional disabled Azure deployment workflow template only if safe.
- Optional LLM-provider design document without enabling paid APIs by default.

# Phase 21 License And GitHub Prep Update

## Date

2026-05-30

## Completed Work

- Added a root MIT `LICENSE`.
- Updated `docs/LICENSE_AND_CONTENT_NOTES.md` to document MIT code licensing, source-summary limitations, endorsement boundaries, screenshot constraints, and production review requirements.
- Added a concise README License section linking to `LICENSE` and `docs/LICENSE_AND_CONTENT_NOTES.md`.
- Updated `docs/GITHUB_RELEASE_CHECKLIST.md` with final license, no-real-data, no-real-secrets, no-production-claim, and screenshot TODO checks.
- Created `docs/GITHUB_FIRST_PUSH_GUIDE.md` with exact first-commit and first-push commands.
- Updated `docs/GITHUB_REPO_METADATA.md` with the final suggested description and requested topic set.
- Removed a regenerated local test export snapshot after verification.
- Created `MATRITTO_PHASE_21_LICENSE_GITHUB_PREP_REPORT.md`.

## Files Created Or Modified

Created:

- `LICENSE`
- `docs/GITHUB_FIRST_PUSH_GUIDE.md`
- `MATRITTO_PHASE_21_LICENSE_GITHUB_PREP_REPORT.md`

Modified:

- `README.md`
- `docs/LICENSE_AND_CONTENT_NOTES.md`
- `docs/GITHUB_RELEASE_CHECKLIST.md`
- `docs/GITHUB_REPO_METADATA.md`
- `docs/CODEX_EXECUTION_REPORT.md`

Removed local generated artifact:

- `backend/test_exports/matritto_export_user-1_1.json`

## Verification Results

Backend tests:

```text
165 passed, 394 warnings in 16.40s
```

RAG eval default:

```text
hybrid strategy, 40 queries, all current route/topic/urgency/source-type/journey-stage/region metrics at 1.0, no failures
```

RAG eval compare:

```text
keyword and hybrid all current metrics at 1.0; BM25 retained known urgent-003 topic/source-type miss
```

Answer eval:

```text
30 cases, all current rates at 1.0, no failures
```

NLP training and eval:

```text
intent accuracy 0.9737, macro F1 0.9524, safety route accuracy 1.0, urgent recall 1.0, emotional crisis recall 1.0
```

Known NLP limitation remains:

- `partner_support-010` predicts `appointment_prep` while safety route remains `routine`.

Web tests and build:

```text
1 test file passed, 4 tests passed; TypeScript and Vite build completed successfully
```

Docker verification:

```text
Skipped because Docker CLI was installed but the Docker Desktop Linux engine was unavailable.
```

Safety/privacy scans:

```text
No real .env files, local database files, logs, private keys, certificate bundles, or generated export snapshots remained outside ignored dependency/build/cache folders.
Secret-like pattern scan found expected placeholders/documentation and code-tokenization false positives only; no real secret was identified.
Markdown link check found no missing file links.
Banned descriptor scan found no matches.
Screenshot status remains placeholder-only.
```

Git status:

```text
Not available because this workspace is not currently a Git repository.
```

## Safety And Privacy Notes

- No medical/safety answer logic was changed.
- No RAG behavior was changed.
- No persistence behavior was changed.
- No frontend flow was changed.
- No Docker or CI behavior was changed.
- No external LLM, paid API, vector database, diagnosis, medication instruction, unsafe medical claim, raw sensitive logging, real cloud deployment, real cloud secret, production claim, or clinical-readiness claim was added.
- The 28-week UK reduced-movement demo behavior remains unchanged.

## Known Limitations

- Matritto remains a local educational-support prototype.
- No real authentication exists.
- No cloud deployment exists.
- No active deployment workflow exists.
- Docker verification could not run in this session because the Docker engine was unavailable.
- Screenshots still need to be captured and reviewed.
- PostgreSQL profile remains local readiness scaffolding.
- Source summaries remain development paraphrases requiring clinician/content/license review.

## Recommended Phase 22 Next Steps

- User creates the GitHub repository and performs the first push using `docs/GITHUB_FIRST_PUSH_GUIDE.md`.
- Check GitHub Actions CI result on `main`.
- Add screenshots if captured with fictional data only.
- Finalize LinkedIn/project post.
- Optionally add a disabled Azure deployment workflow template.
- Optionally add an LLM-provider design document without enabling paid APIs by default.

