# Phase 3 — Privacy-Safe Persistence

Status: reconstructed from execution report.

```text
Continue Matritto Phase 3 as a senior backend engineer, privacy engineer, and AI safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/PRIVACY_FIRST_ARCHITECTURE.md, docs/DATA_MODEL.md, docs/API_SPEC.md, backend/app/main.py, and backend/app/schemas. Implement persistent privacy-safe data foundations without adding paid external APIs or external LLMs. Add SQLModel or SQLAlchemy setup, Alembic migrations, database config, models for UserProfile, PregnancyProfile, DailyCheckIn, SymptomLog, ChatLog, RecommendationEvent, RAGSource, RetrievedChunk, SafetyRoute, VisitPrep, WeeklySummary, ConsentRecord, DataExportRequest, DataDeletionRequest, and AnalyticsEvent. Add consent-aware create/read flows where appropriate, export/delete service stubs, redacted logging utilities, and tests for models, consent, export/delete stubs, and redaction. Keep deterministic behavior, avoid diagnosis claims, preserve safety routing and ResponseValidator behavior, run the full test suite, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, tests, limitations, and the exact next prompt.
```
