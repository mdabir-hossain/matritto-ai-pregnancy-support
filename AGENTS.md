# AGENTS.md

## Project Identity

Matritto is an AI + ML + RAG + NLP pregnancy guidance system.

Matritto provides educational pregnancy support only. It is not a doctor, diagnosis tool, clinical triage system, or medical device. It must not replace advice from a doctor, midwife, maternity unit, emergency service, crisis line, or other qualified professional.

## Core Product Direction

Matritto helps users understand what matters today, prepare better questions, and receive practical pregnancy guidance between appointments.

Primary product pillars:

- Trusted educational guidance.
- Journey-aware personalization.
- Appointment preparation.
- Symptom-aware education.
- Privacy-first handling of reproductive-health data.
- Safety-aware AI/RAG/NLP behavior.

## Current Architecture

Matritto is currently a backend-first system.

Main layers:

- FastAPI backend.
- SafetyRouter.
- AIOrchestrator.
- RAGService.
- Keyword, BM25, and hybrid retrieval.
- Vector-ready retrieval stub.
- Source registry.
- EvidenceRanker.
- NLP Intent Classifier.
- RecommendationService.
- ResponseValidator.
- RAG evaluation runner.
- Answer evaluation runner.
- NLP evaluation runner.
- SQLModel persistence.
- SQLite local database by default.
- Consent service.
- Data rights service.
- Analytics service with health-data restrictions.

## Non-Negotiable Medical Safety Rules

Never:

- Diagnose a condition.
- Say symptoms are harmless.
- Say everything is normal.
- Replace clinician advice.
- Recommend medication changes without a clinician.
- Minimize urgent symptoms.
- Remove SafetyRouter from the critical path.
- Remove ResponseValidator from the critical path.
- Downgrade explicit urgent or emotional crisis routing.

Always:

- Use educational-support framing.
- Preserve urgent escalation wording.
- Preserve emotional crisis support wording.
- Keep urgent and crisis paths safety-first.
- Treat SafetyRouter as final authority for explicit red-flag and emotional crisis terms.
- Treat the NLP classifier as advisory only.
- Keep Matritto’s limitations visible in docs and user-facing safety copy.

Required disclaimer for sensitive responses:

> Matritto provides educational support only and does not replace medical advice.

## Privacy Rules

Never commit or use as source-of-truth:

- `.env` files.
- API keys.
- `matritto.db`.
- Raw export snapshots.
- Raw user logs.
- Real user check-ins.
- Real chat logs.
- Real pregnancy records.
- Private credentials.
- Local cache/build folders.

Always:

- Store sensitive free text only in redacted fields when persistence is needed.
- Keep analytics separate from health data.
- Reject analytics properties that include health-like keys.
- Preserve consent, export, and deletion boundaries.
- Keep data-rights workflows documented as local deterministic stubs until production governance exists.

## Development Rules for Codex

Before editing:

1. Inspect the repo.
2. Read `docs/PROJECT_SOURCE_OF_TRUTH.md`.
3. Read the phase-relevant docs.
4. Read `docs/CODEX_EXECUTION_REPORT.md`.
5. Identify scope and avoid unrelated changes.

During implementation:

- Preserve deterministic behavior.
- Add focused tests for new behavior.
- Avoid broad rewrites unless requested.
- Do not add external services unless explicitly approved.
- Do not fetch webpages live unless explicitly approved.
- Do not add an external LLM unless explicitly approved.
- Do not add vector DB unless explicitly approved.
- Do not build UI in backend-only phases.
- Keep public API response shapes stable unless the phase requires changes.
- Update docs when behavior changes.
- Update `docs/CODEX_EXECUTION_REPORT.md` after every phase.

## Standard Commands

Run from the repo root unless noted.

### Backend setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Backend tests

```powershell
cd backend
pytest
```

### Alembic migrations

```powershell
cd D:\Matritto
python -m alembic upgrade head
```

### RAG evaluation

```powershell
cd backend
python -m app.evaluation.rag_eval_runner
python -m app.evaluation.rag_eval_runner --compare
```

### Answer evaluation

```powershell
cd backend
python -m app.evaluation.answer_eval_runner
```

### NLP training and evaluation

```powershell
cd backend
python -m app.ml.intent_classifier.train_intent_classifier
python -m app.evaluation.nlp_eval_runner
```

### Banned descriptor scan

Use a case-insensitive repo scan for the banned product descriptor before finishing a phase. Do not add that descriptor to product copy, docs, comments, tests, or UI.

## Source-of-Truth Docs

Read `docs/PROJECT_SOURCE_OF_TRUTH.md` first. It maps project decisions to the correct files.

## Current Phase Direction

The next planned implementation phase is Phase 10: lightweight web prototype.

Phase 10 should build a visible web prototype for:

- Onboarding.
- Daily guidance.
- Ask Matritto.
- Symptom explainer.
- Visit prep.
- Source labels.
- Safety notice.

No external LLM, paid API, vector DB, or unsafe medical claims should be added.
