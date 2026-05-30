# Phase Index

This file summarizes Matritto’s phase history so contributors can quickly understand what exists, what changed, and what remains limited.

## Phase 1 — Planning and Backend Foundation

Goal: Create the initial product plan, backend scaffold, API routes, seed corpus, and tests.

Key outputs:

- Product strategy docs.
- FastAPI backend.
- Initial service layer.
- Initial seed corpus.
- Initial tests.

Result:

- 11 tests passed.

Limitations:

- No persistent database.
- No standalone ResponseValidator.
- Keyword/mock retrieval only.
- Placeholder corpus only.

## Phase 2 — Safety and RAG Hardening

Goal: Add endpoint tests, ResponseValidator, metadata validation, and RAG evaluation plan.

Key outputs:

- `backend/app/services/response_validator.py`
- endpoint-level FastAPI tests
- metadata validation
- initial RAG eval fixture
- `docs/RAG_EVALUATION_PLAN.md`

Result:

- 39 tests passed.

Limitations:

- Retrieval still keyword/mock.
- ResponseValidator phrase-based and English-only.
- No database yet.

## Phase 3 — Privacy-Safe Persistence

Goal: Add database foundation, redaction, consent service, export/delete records, and analytics separation.

Key outputs:

- SQLModel models.
- SQLite local persistence.
- Alembic migration.
- redaction utilities.
- consent service.
- data-rights service.
- analytics service.

Result:

- 61 tests passed.

Limitations:

- Export/delete were lifecycle stubs.
- No public consent routes yet.
- No authentication.
- No encryption-at-rest setup.

## Phase 4 — Source Registry

Goal: Add trusted-source registry, source-review workflow, citation-aware RAG labels, and RAG eval runner.

Key outputs:

- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `backend/app/rag/source_registry.json`
- citation-aware source labels
- `backend/app/evaluation/rag_eval_runner.py`

Result:

- 76 tests passed.
- 20-query RAG eval passed.

Limitations:

- Source registry metadata only.
- Seed content still placeholder.
- No clinician-reviewed summaries.

## Phase 5 — Source-Linked Corpus

Goal: Replace placeholder seed direction with short source-linked development summaries and improved metadata filters.

Key outputs:

- source-linked seed corpus with frontmatter.
- emotional wellbeing and partner-support corpus files.
- expanded 40-query RAG fixture.
- per-category eval metrics.
- richer citation labels.

Result:

- 92 tests passed.
- 40-query RAG eval passed.

Limitations:

- Development summaries still require review.
- Not a clinical benchmark.
- No vector retrieval.

## Phase 6 — Retrieval Comparison

Goal: Add swappable retrieval strategies and compare keyword, BM25, and hybrid retrieval.

Key outputs:

- keyword retriever.
- BM25 retriever.
- hybrid retriever.
- vector-ready stub.
- retrieval comparison report.
- strategy config.

Result:

- 110 tests passed.
- Hybrid passed all current 40-query fixture checks.
- BM25 had one known retrieval expectation miss.

Limitations:

- BM25 is simple local lexical scoring.
- Hybrid weights are deterministic, not learned.
- Vector retrieval deferred.

## Phase 7 — Answer Evaluation

Goal: Add deterministic answer-quality evaluation, source-label regression checks, and answer template improvements.

Key outputs:

- `docs/ANSWER_QUALITY_EVALUATION_PLAN.md`
- `backend/app/evaluation/answer_eval_runner.py`
- 30 answer-eval cases
- endpoint source-label regressions
- answer-quality metrics

Result:

- 124 tests passed.
- Answer eval passed current fixture.

Limitations:

- Groundedness proxy is not semantic proof.
- Not clinical correctness validation.
- Source summaries still require review.

## Phase 8 — Backend Product Polish

Goal: Add public consent routes, persist generated outputs, and improve export/delete deterministic workflows.

Key outputs:

- consent routes.
- daily brief persistence.
- visit prep persistence.
- weekly summary persistence.
- export snapshot completion.
- scoped deletion completion.
- stronger analytics key checks.
- first-client decision doc.

Result:

- 132 tests passed.

Limitations:

- No authentication.
- Export/delete still local deterministic workflows.
- No production access controls.
- No visible client yet.

## Phase 9 — NLP Intent and Safety Classifier

Goal: Add an advisory NLP/ML classifier for user intent and safety-route prediction.

Key outputs:

- TF-IDF + Logistic Regression intent classifier.
- TF-IDF + Logistic Regression safety-route classifier.
- 190 synthetic labelled examples.
- saved model artifact.
- NLP evaluation runner.
- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`
- `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`

Result:

- 143 tests passed.
- Intent accuracy: 0.9737.
- Intent macro F1: 0.9524.
- Safety route accuracy: 1.0.
- Urgent red-flag recall: 1.0.
- Emotional crisis recall: 1.0.

Limitations:

- Synthetic dataset.
- English-only.
- One partner-support example confused with appointment prep.
- Classifier is advisory only.

## Phase 9.5 — Source Organization and Codex Workflow System

Goal: Add repo-level agent instructions, source-of-truth mapping, workflow docs, phase index, ChatGPT source guide, and prompt archive.

Key outputs:

- `AGENTS.md`
- `docs/PROJECT_SOURCE_OF_TRUTH.md`
- `docs/CODEX_WORKFLOW.md`
- `docs/PHASE_INDEX.md`
- `docs/CHATGPT_PROJECT_SOURCES.md`
- `prompts/codex/`

Limitations:

- Documentation-only phase.
- Backend behavior should not change.

## Phase 10 — Planned Lightweight Web Prototype

Goal: Build the first visible web client prototype.

Planned flows:

- onboarding
- daily guidance
- Ask Matritto
- symptom explainer
- visit prep
- source labels
- safety notice

Constraints:

- No external LLM.
- No paid API.
- No vector DB.
- No unsafe medical claims.
- Preserve backend safety and privacy behavior.

## Phase 10 Completion Update

Goal: Build the first visible web client prototype against the deterministic backend.

Key outputs:

- Vite + React + TypeScript client under `web/`.
- Onboarding, daily guidance, Ask Matritto, symptom explainer, and visit prep flows.
- Source-label metadata UI.
- Safety notice UI.
- Status, loading, and friendly error components.
- Web prototype verification docs.

Result:

- 143 backend tests passed.
- Retrieval, answer-quality, and NLP evaluation runners completed.
- Web build passed.
- 2 web tests passed.
- Backend API flow checks passed for the prototype flows.

Limitations:

- No authentication.
- No persisted client session.
- UI remains prototype-level.
- In-app browser localhost navigation was blocked during latest verification; automated render tests and direct API checks were used as fallback.

## Phase 11 - Recruiter-Facing Web Demo Polish

Goal: Polish the existing web prototype into a clearer recruiter-facing demo while preserving backend safety and privacy behavior.

Key outputs:

- Better fictional default demo values for onboarding, daily guidance, Ask Matritto, symptom explanation, and visit prep.
- Visible Demo mode note and state-only privacy framing.
- Smoother onboarding-to-daily-guidance progression.
- Friendlier loading, error, success, and next-step states.
- Improved visual hierarchy, card spacing, status badges, result blocks, safety notice placement, mobile layout, and source-label readability.
- Details-style source labels showing title, citation label, publisher, region, evidence level, reviewed status, content status, and summary type.
- `docs/WEB_DEMO_SCRIPT.md`
- `docs/SCREENSHOT_CHECKLIST.md`

Constraints:

- No external LLM.
- No paid API.
- No vector DB.
- No unsafe medical claims.
- No raw sensitive text logging.
- SafetyRouter, IntentClassifierService, and ResponseValidator remain unchanged.

Limitations:

- Still a local prototype with no authentication.
- Source summaries still require review before production use.
- Browser verification may need fallback checks if localhost navigation is blocked by the environment.
