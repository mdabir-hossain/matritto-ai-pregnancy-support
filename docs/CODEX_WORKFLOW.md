# Codex Workflow

This document defines the standard workflow every Codex phase should follow in Matritto.

## Standard Phase Workflow

### 1. Inspect the repo

Before editing, inspect relevant files and folders.

Always read:

- `AGENTS.md`
- `docs/PROJECT_SOURCE_OF_TRUTH.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- phase-relevant design docs

### 2. Identify phase scope

Write down what the phase is supposed to change.

Avoid:

- unrelated refactors
- broad rewrites
- UI changes in backend-only phases
- external LLMs unless explicitly approved
- vector DB unless explicitly approved
- paid APIs unless explicitly approved
- live web fetching unless explicitly approved

### 3. Implement safely

Preserve:

- SafetyRouter behavior
- ResponseValidator behavior
- privacy-safe persistence
- redacted storage
- deterministic local behavior
- source-label transparency
- existing API shapes unless the phase requires a documented change

### 4. Add or update tests

Add focused tests for any changed behavior.

Examples:

- route tests for endpoint behavior
- unit tests for service behavior
- ingestion tests for corpus changes
- retrieval tests for RAG changes
- answer eval tests for response-generation changes
- NLP tests for classifier changes
- privacy tests for persistence/analytics changes

### 5. Run relevant commands

Run the commands relevant to the phase.

Backend tests:

```powershell
cd backend
pytest
```

RAG evaluation:

```powershell
cd backend
python -m app.evaluation.rag_eval_runner
python -m app.evaluation.rag_eval_runner --compare
```

Answer evaluation:

```powershell
cd backend
python -m app.evaluation.answer_eval_runner
```

NLP evaluation:

```powershell
cd backend
python -m app.evaluation.nlp_eval_runner
```

NLP training:

```powershell
cd backend
python -m app.ml.intent_classifier.train_intent_classifier
```

Alembic migration:

```powershell
cd D:\Matritto
python -m alembic upgrade head
```

### 6. Run banned descriptor scan

Run a case-insensitive repository scan for the banned product descriptor. Do not add it to product copy, docs, tests, comments, or UI.

### 7. Update docs

Update docs when behavior changes.

Common docs to update:

- `README.md`
- `backend/README.md`
- `docs/API_SPEC.md`
- `docs/ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/ML_PERSONALIZATION_PLAN.md`
- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`

### 8. Update execution report

Always update:

- `docs/CODEX_EXECUTION_REPORT.md`

Include:

- date/time
- files created/modified
- tests run
- evaluation commands run
- results
- warnings
- known limitations
- safety limitations
- privacy limitations where relevant
- exact next Codex prompt

## Future Phase Checklist Template

Copy this into future prompts:

```text
PHASE XA — Inspect repo
- Read AGENTS.md.
- Read docs/PROJECT_SOURCE_OF_TRUTH.md.
- Read docs/CODEX_EXECUTION_REPORT.md.
- Read phase-relevant docs.
- Document assumptions.

PHASE XB — Implement scoped changes
- Keep scope narrow.
- Preserve safety and privacy rules.
- Add focused tests.

PHASE XC — Run verification
- Run backend tests.
- Run RAG eval if retrieval/RAG changed.
- Run answer eval if answer generation changed.
- Run NLP eval if classifier changed.
- Run banned descriptor scan.

PHASE XD — Update docs and report
- Update affected docs.
- Update CODEX_EXECUTION_REPORT.md.
- Include exact next prompt.
```

## Safety Reminder

Matritto provides educational support only and does not replace medical advice. Any phase touching medical copy, symptom handling, answer generation, retrieval, or classifier routing must preserve this boundary.
