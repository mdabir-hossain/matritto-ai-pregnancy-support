# Phase 4 — Source Registry

Status: reconstructed from execution report.

```text
Continue Matritto Phase 4 as a senior RAG engineer, backend engineer, and medical-content safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/RAG_SYSTEM_DESIGN.md, docs/RAG_EVALUATION_PLAN.md, docs/SAFETY_AND_MEDICAL_BOUNDARIES.md, backend/app/rag, backend/app/services/rag_service.py, backend/app/services/ai_orchestrator.py, and backend/app/db/models/rag_source.py. Do not add vector DB, external LLMs, paid APIs, or UI. Replace the placeholder seed-corpus direction with a trusted-source ingestion plan and source registry. Add docs/SOURCE_REGISTRY.md and docs/SOURCE_REVIEW_WORKFLOW.md. Implement a local source registry file with real citation fields but placeholder-safe content, add ingestion validation for citation URL/review status/source category, add citation-aware RAG response labels, and add a retrieval evaluation runner that consumes backend/app/tests/fixtures/rag_eval_queries.json and reports route/topic/source-type match deterministically. Keep SafetyRouter and ResponseValidator behavior intact, keep all responses educational and non-diagnostic, run tests, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```
