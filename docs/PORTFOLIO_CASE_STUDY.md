# Matritto Portfolio Case Study

## Opening Summary

Matritto is a recruiter-facing AI engineering portfolio project for educational pregnancy support. It demonstrates how to design a safety-aware, retrieval-grounded, privacy-conscious guidance system before reaching for an external LLM or a vector database.

The anchor demo is intentionally specific: a fictional 28-week pregnant mother in the UK asks, "My baby is moving less today. What should I do?" Matritto routes the concern urgent/red, gives structured safety-first guidance, shows source metadata, supports Explain Simply, saves the concern to Timeline, and turns it into Visit Prep notes.

This is not a production medical product.

## What I Built

- FastAPI backend with deterministic AI orchestration.
- React/Vite web prototype for onboarding, daily guidance, Ask Matritto, Timeline, symptom explainer, and Visit Prep.
- Rules-first SafetyRouter for urgent and emotional-crisis routing.
- Advisory NLP classifier for intent and safety-route prediction.
- Local RAG service with keyword, BM25, and hybrid retrieval strategies.
- Evidence ranking using source metadata, urgency, journey stage, region, and week relevance.
- Safe structured answer generation plus ResponseValidator.
- Privacy-safe SQLModel persistence with redacted free-text fields.
- Timeline review/edit/delete with prototype user scoping and metadata-only audit events.
- Docker Compose local stack with SQLite default and optional PostgreSQL profile.
- GitHub Actions CI for backend tests/evals, web tests/build, and Docker image validation.

## Why It Matters

Pregnancy guidance is a safety-sensitive domain. A generic chatbot answer can be risky if it minimizes red flags or hides uncertainty. Matritto is designed around the engineering question: how do you build useful AI-style guidance while keeping safety routing, source transparency, evaluation, and privacy boundaries visible?

The project shows product judgment as much as implementation: external LLMs, paid APIs, and vector databases are deferred until the deterministic safety and retrieval baseline is stronger.

## System Architecture

```text
User / React Web Prototype
|
FastAPI API
|
SafetyRouter
|
IntentClassifierService
|
RAGService + Hybrid Retrieval
|
EvidenceRanker
|
SafeStructuredAnswerGenerator
|
ResponseValidator
|
Structured Answer Card
|
Timeline + Visit Prep + Privacy-Safe Persistence
```

Deployment shape:

```text
Browser
|
Nginx static web container
|
FastAPI backend container
|
+-- SQLite default named volume
`-- Optional PostgreSQL Docker Compose profile
|
GitHub Actions CI
```

## AI Safety Architecture

SafetyRouter runs before retrieval or answer generation. It detects urgent pregnancy red flags and emotional-crisis language, including reduced baby movement.

ResponseValidator runs after answer generation. It blocks missing disclaimers, diagnosis language, absolute reassurance, unsafe minimization, and missing urgent/crisis escalation wording.

Explain Simply reuses the same safety path. In the reduced-movement flow it keeps urgent wording and "Do not wait" rather than making the answer softer.

## RAG Design

The source registry is metadata-first. It stores citation labels, URLs, publishers, regions, evidence levels, review status, content status, and usage notes.

Retrieval is local and deterministic:

- `keyword`: token-overlap baseline.
- `bm25`: lexical ranking baseline.
- `hybrid`: default strategy combining BM25, keyword overlap, topic, urgency, journey stage, region, week relevance, and review/content status.
- `vector_ready`: interface stub for later vector retrieval.

Raw retrieved chunks are not exposed to the frontend. The UI shows compact source labels and expandable metadata only.

## Evaluation Design

Matritto uses deterministic evaluation runners as regression gates:

- RAG eval checks route, topic, urgency, source type, journey stage, and region.
- RAG compare checks keyword, BM25, and hybrid behavior against the same fixture set.
- Answer eval checks disclaimers, source-label completeness, citation coverage, blocked phrase absence, escalation wording, development-status visibility, and a groundedness proxy.
- NLP eval checks intent accuracy, macro F1, safety-route accuracy, urgent recall, and emotional-crisis recall.
- Web tests check key render and accessibility-oriented affordances.

Latest results:

- Backend tests: `165 passed`.
- RAG hybrid eval: all current metrics at `1.0`.
- Answer eval: all current rates at `1.0`.
- NLP eval: safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`.
- Known limitation: `partner_support-010` is still an intent miss, while safety route remains routine.

## Docker, PostgreSQL, And CI

Docker Compose runs the backend and web prototype for repeatable local review. SQLite remains the default because it keeps the demo simple.

Phase 17 added optional PostgreSQL readiness behind a Compose profile. It validates the SQLModel/Alembic path against a networked database service, but it is still local readiness scaffolding, not production deployment.

GitHub Actions CI runs:

- backend dependency install
- backend tests
- RAG eval default and compare
- answer eval
- NLP training and eval
- web dependency install
- web tests and build
- Docker image build validation

CI is secrets-free and does not require paid services.

## Deployment And Cloud-Readiness

Matritto is not deployed to Azure yet. Phase 19 adds a deployment plan rather than a live cloud release.

The planned path maps the existing Docker Compose architecture to Azure Container Registry, Container Apps or App Service, Azure Database for PostgreSQL, Key Vault, Monitor, and GitHub Actions. The optional local PostgreSQL profile helps validate that the SQLModel/Alembic path can move beyond SQLite, but it is still readiness scaffolding.

The hosted demo decision intentionally defers public access. Because the product touches maternal-health scenarios, an unrestricted public demo could invite real pregnancy symptom entry before production authentication, privacy governance, clinician/content review, legal review, retention policy, and logging controls are ready.

For now, the recommended portfolio path is local Docker, screenshots with fictional data, the case study, and the recruiter demo script.

## Demo Walkthrough

1. Open the web prototype and confirm backend connected status.
2. Save the fictional onboarding profile.
3. Confirm the demo uses a 28-week UK pregnancy context.
4. Ask: "My baby is moving less today. What should I do?"
5. Show urgent/red risk and structured safety-first sections.
6. Expand source labels and point out metadata, review status, and content status.
7. Click Explain Simply and show that urgency is preserved.
8. Save the concern to Timeline.
9. Review, edit, and delete Timeline with confirmation.
10. Generate Visit Prep and show the saved concern included in a concise care-ready summary.

Screenshot TODO:

- `docs/screenshots/01_demo_top_backend_connected.png`
- `docs/screenshots/02_ask_red_answer_card.png`
- `docs/screenshots/03_explain_simply.png`
- `docs/screenshots/04_timeline_saved_concern.png`
- `docs/screenshots/05_visit_prep_summary.png`
- `docs/screenshots/06_mobile_layout.png`

Screenshots are not included yet. Capture only fictional data and never expose raw retrieved chunks.

## Limitations

- Not production-ready.
- No real authentication or verified identity provider.
- No external LLM.
- No vector database.
- No clinician-reviewed production content.
- No production cloud deployment.
- No production secret management, monitoring, backup, retention, or audit governance.
- PostgreSQL profile is local readiness scaffolding only.
- Evaluation is deterministic regression coverage, not proof of clinical correctness.

## Next Steps

- Azure deployment plan.
- Optional hosted demo decision using fictional data only.
- Production-auth design continuation.
- LLM-provider design document without enabling paid APIs by default.
- Reviewed-source workflow and clinician/content governance plan.
- Final screenshot capture and README image packaging.
