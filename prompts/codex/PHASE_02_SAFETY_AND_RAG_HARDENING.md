# Phase 2 — Safety and RAG Hardening

Status: reconstructed from execution report.

```text
Continue Matritto Phase 2. Start by inspecting the current repo. Add endpoint-level tests for every FastAPI route, then implement a standalone ResponseValidator service that rejects diagnosis, absolute reassurance, missing disclaimer text, and unsupported medical certainty. Wire the validator into AIOrchestrator. Add metadata validation for RAG seed ingestion and create docs/RAG_EVALUATION_PLAN.md with test-query sets, expected source categories, safety-route expectations, and groundedness checks. Keep deterministic local behavior, do not add paid external APIs, avoid the banned product descriptor, run tests, and update docs/CODEX_EXECUTION_REPORT.md with all changes and the next prompt.
```
