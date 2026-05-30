# LinkedIn Project Post Draft

I have been building Matritto as an AI engineering portfolio project: a local pregnancy-guidance prototype focused on educational support, retrieval transparency, safety routing, and privacy-conscious persistence.

The core demo is intentionally specific. A fictional 28-week pregnant mother in the UK asks:

> My baby is moving less today. What should I do?

Matritto routes that as urgent/red, returns a structured safety-first answer, shows metadata-first source labels, preserves urgency in a simpler explanation, saves the concern to a Timeline, and includes it in Visit Prep.

What I wanted to demonstrate:

- SafetyRouter before retrieval or answer generation.
- ResponseValidator after answer generation.
- Local RAG with keyword, BM25, and hybrid retrieval.
- Source labels with citation metadata, review status, and content status.
- Advisory NLP intent classification using TF-IDF and Logistic Regression.
- Deterministic RAG, answer, and NLP evaluation runners.
- Privacy-safe persistence with redacted free-text fields.
- Docker Compose for local review, SQLite by default, and optional PostgreSQL readiness.
- GitHub Actions CI for tests, evaluations, web build/tests, and Docker image build checks.

I deliberately did not add an external LLM, paid API, or vector database yet. In this project, the engineering priority was to make safety behavior, retrieval behavior, and evaluation reproducible before adding more powerful generation or retrieval infrastructure.

Current limitations are important: Matritto is not production-ready, has no real authentication, has no clinician-reviewed production content, and should not be used for medical advice. It is a portfolio prototype for showing AI product architecture and engineering judgment in a safety-sensitive domain.

Next steps: Azure deployment planning, architecture diagram packaging, screenshot capture with fictional data, production-auth design, and an LLM-provider design that stays off by default.
