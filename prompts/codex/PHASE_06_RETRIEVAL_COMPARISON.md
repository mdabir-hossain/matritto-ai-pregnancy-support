# Phase 6 — Retrieval Comparison

Status: reconstructed from execution report.

```text
Continue Matritto Phase 6 as a senior RAG engineer, backend engineer, and AI safety reviewer. Start by inspecting docs/CODEX_EXECUTION_REPORT.md, docs/RAG_SYSTEM_DESIGN.md, docs/RAG_EVALUATION_PLAN.md, docs/SOURCE_REGISTRY.md, docs/SOURCE_REVIEW_WORKFLOW.md, backend/app/rag/source_registry.json, backend/app/rag/seed_corpus, backend/app/rag/ingestion.py, backend/app/services/rag_service.py, backend/app/services/retrieval_service.py, backend/app/services/evidence_ranker.py, backend/app/services/ai_orchestrator.py, and backend/app/evaluation/rag_eval_runner.py. Do not add external LLMs, paid APIs, or UI. Focus on the real RAG retrieval upgrade decision: implement a local BM25 or hybrid keyword/BM25 retrieval baseline, keep a vector-ready retrieval interface without adding a vector database unless the corpus and evaluation justify it, compare keyword versus BM25 or hybrid retrieval using the 40-query evaluation fixture, preserve citation-aware source labels and metadata filters, keep SafetyRouter and ResponseValidator on the critical path, keep all responses educational and non-diagnostic, run the full tests, run the RAG eval runner, scan for the banned product descriptor, and update docs/CODEX_EXECUTION_REPORT.md with files changed, results, limitations, and the exact next prompt.
```
