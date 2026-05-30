# Recruiter Demo Script

Matritto is a local educational-support prototype. It does not diagnose, replace medical advice, or provide clinical triage.

## 2-Minute Demo Script

1. Open `http://127.0.0.1:5173`.
2. Point to backend status and Demo mode.
3. Save the fictional 28-week UK profile.
4. Ask: "My baby is moving less today. What should I do?"
5. Show urgent/red classification and the structured answer card.
6. Open source labels and explain they are metadata-first: citation, publisher, region, evidence level, review status, and content status.
7. Click Explain Simply and point out that "Do not wait" is preserved.
8. Save to Timeline.
9. Show Timeline review/edit/delete with confirmation.
10. Generate Visit Prep and show the care-ready summary includes the saved reduced-movement concern.

Closing line:

> This project shows how I approach AI product engineering in a safety-sensitive area: deterministic guardrails first, transparent retrieval, privacy-safe persistence, evaluation, Docker readiness, and honest limitations.

## 5-Minute Technical Walkthrough

1. Product framing: Matritto is educational support for pregnancy guidance and appointment preparation, not a medical device.
2. Backend: FastAPI exposes onboarding, daily brief, chat, Explain Simply, symptoms, Timeline, Visit Prep, consent, export, and delete endpoints.
3. Safety: SafetyRouter runs before retrieval/generation; ResponseValidator runs after answer generation.
4. NLP: TF-IDF plus Logistic Regression predicts advisory intent and safety route; SafetyRouter remains final authority.
5. RAG: local source-linked summaries are retrieved through keyword, BM25, or hybrid retrieval.
6. Source labels: frontend shows metadata only and never raw retrieved chunks.
7. Persistence: SQLModel stores redacted free-text fields; Timeline audit events are metadata-only.
8. Evaluation: backend tests, RAG eval, answer eval, and NLP eval run locally and in CI.
9. DevOps: Docker Compose supports SQLite by default and optional PostgreSQL profile; GitHub Actions builds and tests backend/web images.
10. Limitations: no real auth, no external LLM, no vector DB, no clinician-reviewed production content, no cloud deployment.

## AI Engineering Interview Talking Points

- I avoided an external LLM at this stage because deterministic behavior makes urgent routing, source labels, and answer validation reproducible while the safety fixtures are still maturing.
- I deferred vector search because the source registry, chunk quality, and evaluation suite matter more than adding embeddings early.
- I made the NLP classifier advisory because learned models should not override explicit red-flag routing.
- I kept source labels metadata-first to avoid exposing raw retrieved chunks or overstating development summaries.
- I added answer evaluation because retrieval quality alone does not prove the final answer is safe.
- I used Docker and CI to make the project reviewable and repeatable without paid services or secrets.

## How To Explain Safety

SafetyRouter catches explicit urgent and crisis language before normal answer flow. ResponseValidator checks the final answer for disclaimers, escalation wording, unsafe reassurance, and diagnosis-like phrasing.

For reduced baby movement, the system routes urgent/red and keeps "Do not wait" in Explain Simply.

## How To Explain RAG

The RAG system uses source-linked development summaries and a source registry. The registry carries citation metadata, evidence level, region, review status, and content status. Hybrid retrieval combines lexical scoring with metadata boosts.

This is not production-reviewed medical content. It is a scaffold for source transparency and evaluation.

## How To Explain Evaluation

Matritto has deterministic evaluation runners:

- RAG eval checks whether retrieval matches expected route, topic, urgency, source type, journey stage, and region.
- Answer eval checks source labels, disclaimers, escalation wording, blocked phrases, and development-status visibility.
- NLP eval checks intent accuracy, macro F1, safety-route accuracy, urgent recall, and emotional-crisis recall.

Known limitation: `partner_support-010` is an intent miss, but the safety route remains routine.

## How To Explain Docker, PostgreSQL, And CI

Docker Compose runs the backend and web app for local review. SQLite is the default simple demo path. PostgreSQL is available behind a Compose profile to validate a more production-shaped database path, but it is not production hosting.

GitHub Actions CI runs tests, evaluation runners, web build/tests, and Docker build validation without secrets or paid services.

## Honest Limitations To Mention

- Not production-ready.
- No real authentication.
- No clinician-reviewed production content.
- No external LLM.
- No vector database.
- No cloud deployment.
- No production secret management, monitoring, backup, retention, or audit governance.
- Deterministic evaluations help catch regressions but do not prove clinical correctness.
