# Phase 5 — Source-Linked Corpus

Status: reconstructed from execution report.

```text
Continue Matritto Phase 5 as a senior RAG engineer, backend engineer, and medical-content safety reviewer. Start by inspecting the repo and reading docs/CODEX_EXECUTION_REPORT.md, docs/SOURCE_REGISTRY.md, docs/SOURCE_REVIEW_WORKFLOW.md, docs/RAG_SYSTEM_DESIGN.md, backend/app/rag/source_registry.json, backend/app/rag/seed_corpus, backend/app/rag/ingestion.py, backend/app/services/rag_service.py, and backend/app/evaluation/rag_eval_runner.py. Do not add vector DB, external LLMs, paid APIs, or UI. Focus on replacing placeholder seed corpus with short source-backed, reviewed-style development summaries that remain safe and non-diagnostic. Add citation-aware chunking metadata, improve metadata filters for region, journey stage, urgency, and content status, expand the RAG evaluation fixture set, and improve the eval runner to report per-category metrics. Keep all source text paraphrased and short, do not copy large copyrighted passages, preserve SafetyRouter and ResponseValidator behavior, keep all responses educational, run tests, run the RAG eval runner, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```
