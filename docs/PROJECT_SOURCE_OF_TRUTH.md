# Project Source of Truth

This file tells Codex, ChatGPT, and human contributors which documents should be treated as the source of truth for Matritto decisions.

## Product Direction

Use these files for product positioning, scope, and user-facing promise:

- `docs/PRODUCT_STRATEGY.md`
- `docs/USP_AND_POSITIONING.md`
- `docs/FIRST_CLIENT_DECISION.md`
- `README.md`

Current product position:

Matritto is an AI + ML + RAG + NLP pregnancy guidance system for educational support, practical next steps, and appointment preparation.

## Architecture

Use these files for system architecture and module boundaries:

- `docs/ARCHITECTURE.md`
- `README.md`
- `backend/README.md`
- `AGENTS.md`

Core architecture:

- FastAPI backend.
- SafetyRouter.
- AIOrchestrator.
- RAGService.
- Hybrid retrieval.
- NLP Intent Classifier.
- ResponseValidator.
- Evaluation runners.
- Privacy-safe persistence.

## API

Use this file for public endpoint behavior:

- `docs/API_SPEC.md`

Current endpoint families:

- Health.
- Onboarding.
- Daily check-ins.
- Symptom education.
- Chat / Ask Matritto.
- Recommendations.
- Daily brief.
- Visit prep.
- Weekly summary.
- Consent.
- Export/delete workflows.

## Data Model

Use this file for persistence decisions:

- `docs/DATA_MODEL.md`

Key persistence rules:

- Use redacted fields for sensitive free text.
- Keep health data separate from analytics.
- Treat export/delete workflows as deterministic local stubs until production governance exists.

## Medical Safety

Use this file before changing any answer generation, symptom route, chat route, safety route, or UI safety copy:

- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`

Non-negotiable rule:

Matritto provides educational support only and does not replace medical advice.

## Privacy

Use this file before changing persistence, analytics, consent, export, deletion, logging, or UI privacy copy:

- `docs/PRIVACY_FIRST_ARCHITECTURE.md`

Core privacy rule:

Do not store raw health text in analytics. Use redaction and explicit consent boundaries.

## RAG

Use these files before changing source registry, seed corpus, retrieval, source labels, chunk metadata, or evaluation fixtures:

- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `docs/RETRIEVAL_COMPARISON_REPORT.md`

Core RAG rule:

Source registry, citation metadata, urgency labels, and review status must remain visible and auditable.

## Answer Evaluation

Use this file before changing AIOrchestrator, ResponseValidator, answer templates, or source-label response behavior:

- `docs/ANSWER_QUALITY_EVALUATION_PLAN.md`

Core answer-evaluation rule:

Retrieval correctness does not prove answer correctness. Answer outputs must be checked for disclaimer, citation coverage, blocked phrases, route-specific escalation, and development-status transparency.

## ML

Use this file before changing recommendations, personalization, features, model roadmap, or future training flows:

- `docs/ML_PERSONALIZATION_PLAN.md`

Core ML rule:

V1 uses transparent rule-based recommendations. Trained models require consented, de-identified data and evaluation governance.

## NLP

Use these files before changing intent classification, NLP fixtures, safety-route model behavior, or NLP evaluation:

- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`
- `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`

Core NLP rule:

The classifier is advisory. SafetyRouter remains final authority for explicit urgent and emotional crisis terms.

## Current Status

Use this file for phase history, latest tests, latest eval results, known limitations, and next prompt:

- `docs/CODEX_EXECUTION_REPORT.md`

## Codex Workflow

Use this file for how Codex phases should be run:

- `docs/CODEX_WORKFLOW.md`

## Phase History

Use this file to quickly understand how the project evolved:

- `docs/PHASE_INDEX.md`

## ChatGPT Project Context

Use this file to decide what to upload to the ChatGPT project folder:

- `docs/CHATGPT_PROJECT_SOURCES.md`

## Files That Should NOT Be Treated as Project Source

Do not use these as long-term project context or source-of-truth:

- `.env`
- `.env.local`
- `matritto.db`
- SQLite database files
- export snapshots
- model artifacts such as `.joblib`
- raw logs
- raw user data
- real user check-ins
- real chat logs
- local cache folders
- `__pycache__`
- `.pytest_cache`
- build outputs
- virtual environments
- credentials or secrets

These files may exist locally for development, but they should not guide product, safety, medical, privacy, or architecture decisions.
