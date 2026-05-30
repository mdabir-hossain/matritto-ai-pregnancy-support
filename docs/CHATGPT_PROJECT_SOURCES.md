# ChatGPT Project Sources Guide

This guide explains which Matritto files should be uploaded to the ChatGPT project folder and which files should not be used as project sources.

## Recommended Files to Upload

Upload these files as ChatGPT project sources because they explain product direction, architecture, safety, privacy, RAG, ML, NLP, and current phase status.

### Core product and overview

- `README.md`
- `docs/USP_AND_POSITIONING.md`
- `docs/FIRST_CLIENT_DECISION.md`
- `docs/PROJECT_SOURCE_OF_TRUTH.md`
- `docs/PHASE_INDEX.md`

### Engineering sources

- `docs/ARCHITECTURE.md`
- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/CODEX_EXECUTION_REPORT.md`

### Safety and privacy sources

- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`

### RAG sources

- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/ANSWER_QUALITY_EVALUATION_PLAN.md`
- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `docs/RETRIEVAL_COMPARISON_REPORT.md`

### ML and NLP sources

- `docs/ML_PERSONALIZATION_PLAN.md`
- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`
- `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`

### Agent workflow sources

- `AGENTS.md`
- `docs/CODEX_WORKFLOW.md`

## Files NOT to Upload as ChatGPT Project Sources

Do not upload these as project sources:

- `matritto.db`
- `.env`
- `.env.local`
- model artifacts such as `.joblib`
- export snapshots
- raw user logs
- real user data
- real user check-ins
- raw chat logs
- private credentials
- local cache folders
- build folders
- virtual environments
- `__pycache__`
- `.pytest_cache`
- `node_modules`

## Why Docs Are Useful

Docs are useful because they contain:

- decisions
- boundaries
- architecture
- API behavior
- current limitations
- phase history
- evaluation results
- next steps

This helps ChatGPT reason about Matritto without needing raw runtime data.

## Why Runtime Artifacts Are Not Useful

Runtime artifacts can be stale, sensitive, noisy, or unsafe to treat as project memory.

Examples:

- `matritto.db` can contain user-like records.
- model artifacts are binary and not useful for planning.
- export snapshots may contain sensitive or redacted user records.
- cache folders do not explain product decisions.
- `.env` files may contain secrets.

## Recommended Update Routine

After each major phase, upload or replace:

- `README.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- any changed plan/evaluation docs
- new source-of-truth docs
- new decision docs

Do not upload the full repo unless there is a specific code review task.
