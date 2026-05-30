---
name: matritto-rag
description: Use when changing Matritto source registry, RAG seed corpus, retrieval, citation labels, RAG evaluation, or answer grounding.
---

# Matritto RAG Skill

Before changing RAG behavior, read:

- `AGENTS.md`
- `docs/PROJECT_SOURCE_OF_TRUTH.md`
- `docs/RAG_SYSTEM_DESIGN.md`
- `docs/RAG_EVALUATION_PLAN.md`
- `docs/SOURCE_REGISTRY.md`
- `docs/SOURCE_REVIEW_WORKFLOW.md`
- `docs/RETRIEVAL_COMPARISON_REPORT.md`

Rules:

- Do not copy large copyrighted source text.
- Keep seed summaries short, paraphrased, and review-status visible.
- Preserve source IDs, chunk IDs, citation labels, citation URLs, evidence level, region, reviewed status, content status, and summary type.
- Keep SafetyRouter before retrieval.
- Keep ResponseValidator after answer generation.
- Run RAG eval after RAG changes.
