# Matritto — Safety-Aware AI + RAG Pregnancy Companion
[![CI](https://github.com/mdabir-hossain/matritto-ai-pregnancy-support/actions/workflows/ci.yml/badge.svg)](https://github.com/mdabir-hossain/matritto-ai-pregnancy-support/actions/workflows/ci.yml) ![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

Matritto is a local **AI + RAG + NLP pregnancy companion prototype** built to demonstrate how safety-aware AI systems can support educational maternal-health guidance, journey-aware support, and appointment preparation.

The project focuses on responsible AI engineering in a safety-sensitive domain: safety routing, retrieval grounding, source transparency, response validation, privacy-aware persistence, deterministic evaluation, and local LLM experimentation.

> **Matritto provides educational support only. It does not diagnose, provide clinical triage, replace a doctor or midwife, or make production medical claims.**

---

## Overview

Pregnancy guidance tools can easily become generic, vague, or unsafe when users ask sensitive questions. Matritto explores how to build a more responsible AI-style support system by separating safety decisions, retrieval, answer generation, validation, and persistence into clear engineering layers.

The prototype demonstrates:

* Safety-aware pregnancy and postpartum educational guidance.
* Source-linked RAG with metadata-first citation labels.
* Advisory NLP classification for intent and safety-route support.
* Structured answer cards with practical next steps.
* Explain Simply mode that preserves safety escalation.
* Timeline notes and Visit Prep summaries for care conversations.
* Privacy-conscious persistence with redacted free-text fields.
* Optional local LLM integration using Ollama with deterministic fallback.
* Dockerized local review and CI-backed evaluation.

This is a **portfolio engineering project**, not a production medical product.

---

## Key Features

### AI Guidance Flow

Matritto uses a structured backend pipeline to avoid treating an LLM as the source of truth.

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
Structured Answer Generator
|
LLM Provider Boundary
|
ResponseValidator
|
Structured Answer Card
|
Timeline + Visit Prep + Privacy-Safe Persistence
```

### Product Features

* **Onboarding**: creates a fictional pregnancy profile for local demo use.
* **Journey Profile**: keeps fictional stage, week, baby age, region, and answer preferences visible across the product flow.
* **Daily Guidance**: shows journey-aware educational guidance.
* **Ask Matritto**: answers pregnancy, postpartum, newborn, emotional wellbeing, family-support, and visit-prep style questions.
* **Symptom Library**: detects common concern categories such as dizziness, urinary discomfort, fluid leak, leg cramps, heartburn, itching, and baby movement changes for safer preparation notes.
* **Guided Answer Card**: presents simple answers, action steps, when to get help, tracking notes, care-team questions, follow-up prompts, symptom preparation notes, source labels, safety limits, and technical proof metadata.
* **Guided follow-up loop**: asks short clarification questions when context is missing and submits added context back through the backend safety pipeline.
* **Explain Simply**: rewrites guidance in simpler language without weakening urgent safety wording.
* **Source Labels**: displays metadata-first source information instead of exposing raw retrieved chunks.
* **Timeline**: lets the user save, review, edit, and delete user-confirmed journey notes.
* **Visit Prep**: converts concerns, answer metadata, follow-up context, and timeline notes into concise care-team preparation summaries.
* **Technical Proof Panel**: shows safe metadata such as provider, model when local, fallback status, validator status, source count, permission level, follow-up mode, symptom category count, and risk level.

---

## AI Engineering

### Safety Router

Matritto uses a rules-first `SafetyRouter` before retrieval or answer generation. It detects urgent pregnancy red flags and emotional-crisis language so that sensitive prompts are not handled like routine questions.

The safety router remains the final authority for explicit urgent or crisis wording. The NLP classifier can support routing, but it cannot downgrade safety decisions.

### NLP Classifier

The project includes an advisory NLP classifier using:

* **TF-IDF**
* **Logistic Regression**
* intent labels
* safety-route labels
* deterministic fallback behavior

The classifier helps support topic and route prediction, but it does not replace explicit safety rules.

### RAG Retrieval

Matritto uses local source-linked development summaries and a metadata-first source registry.

Supported retrieval strategies:

* `keyword`: deterministic token-overlap baseline.
* `bm25`: local lexical ranking baseline.
* `hybrid`: default strategy combining BM25, keyword overlap, and metadata signals.
* `local_vector`: optional local TF-IDF cosine similarity experiment blended with the audited local baseline for comparison.
* `vector_ready`: interface stub for future vector retrieval.

Hybrid retrieval uses metadata signals such as:

* topic
* urgency
* journey stage
* region
* pregnancy week
* source type
* evidence level
* review status
* content status

External vector retrieval is intentionally deferred. The optional `local_vector` strategy does not use embeddings or a vector database; it is a deterministic TF-IDF comparison path that still flows through RAGService filters and EvidenceRanker.

### Evidence Ranking

The `EvidenceRanker` prioritizes retrieved material using source metadata, urgency, region, journey stage, week relevance, and review/content status.

Source labels include fields such as:

* source ID
* chunk ID
* citation label
* citation URL
* publisher
* region
* evidence level
* review status
* content status
* governance status
* summary type

Raw retrieved chunks are not returned to the frontend.

---

## Local LLM Integration

Matritto has a provider-agnostic LLM boundary, but deterministic generation remains the default.

Supported provider modes include:

```text
LLM_PROVIDER=deterministic
LLM_PROVIDER=mock
LLM_PROVIDER=ollama
```

The optional local Ollama provider:

* runs through the backend only
* uses local Ollama `/api/chat`
* requests structured JSON fields
* validates schema completeness
* applies Matritto safety checks
* passes output through `ResponseValidator`
* exposes safe metadata only
* falls back deterministically when needed

Fallback is used when:

* Ollama is unavailable
* the configured model is missing
* the request times out
* JSON parsing fails
* required fields are missing
* provider output weakens safety language
* provider output fails validation

The local LLM path does not expose raw prompts, raw model responses, raw health text, or raw retrieved chunks.

---

## Safety and Guardrails

Matritto must not:

* diagnose a condition
* say symptoms are harmless
* say everything is normal
* replace clinician advice
* recommend medication changes
* minimize urgent symptoms
* make clinical-readiness claims

Current safety controls:

* SafetyRouter runs before retrieval and answer generation.
* ResponseValidator runs after answer generation.
* Explain Simply reuses the same safety route.
* Urgent and crisis-style responses keep escalation wording.
* Source labels are metadata-first.
* Timeline audit events are metadata-only.
* Free-text persistence uses redacted fields.
* Optional LLM output cannot override safety route or risk level.

---

## Privacy-Conscious Architecture

Matritto is designed around minimal and careful data handling.

Implemented privacy-related features:

* SQLModel persistence layer.
* SQLite default local database.
* Optional PostgreSQL readiness through Docker Compose.
* Redacted free-text fields.
* Prototype user scoping for Timeline actions.
* Consent workflow stubs.
* Export/delete workflow stubs.
* Metadata-only audit events.
* No raw health-text analytics.
* No raw prompt or local LLM response logging.
* No production secrets or real `.env` files required.

This is still a prototype and does not include production authentication, encryption policy, role-based access control, retention governance, or production audit review.

---

## Web Prototype

The frontend is built with:

* React
* Vite
* TypeScript
* component-based UI
* local API client
* structured answer rendering
* source label display
* Timeline and Visit Prep panels
* Technical Proof panel

The web app is a local prototype intended for portfolio review and fictional demo data only.

---

## Deployment Shape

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
|-- backend tests
|-- RAG evaluation
|-- answer evaluation
|-- NLP evaluation
|-- web tests/build
`-- Docker image build validation
```

SQLite is the default local/demo database. PostgreSQL is available as local readiness scaffolding, not production deployment.

---

## Evaluation Results

Latest local verification includes:

| Area                           |                 Result |
| ------------------------------ | ---------------------: |
| Backend tests                  |             209 passed |
| RAG evaluation                 |               94 cases |
| Answer-quality evaluation      |               88 cases |
| Safety-route accuracy          |                    1.0 |
| Urgent recall                  |                    1.0 |
| Emotional-crisis recall        |                    1.0 |
| NLP intent accuracy            |                    1.0 |
| NLP macro F1                   |                    1.0 |
| Deterministic local comparison |        12 cases passed |
| Web tests                      |              10 passed |
| Web build                      | Completed successfully |

The evaluation suite checks deterministic regression behavior, not clinical correctness. The project still requires clinician/content review before any production use.

---

## Tech Stack

### Backend

* Python
* FastAPI
* SQLModel
* SQLite
* PostgreSQL readiness
* Alembic
* Pytest

### AI / ML / NLP

* RAG
* BM25
* Hybrid retrieval
* TF-IDF
* Logistic Regression
* Intent classification
* Safety-route classification
* Structured answer generation
* Response validation
* Local LLM integration
* Ollama

### Frontend

* React
* Vite
* TypeScript
* Vitest

### DevOps

* Docker
* Docker Compose
* GitHub Actions
* Nginx static web container
* CI evaluation runners

---

## Run Locally

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend health check:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

### Web

```powershell
cd web
npm install
npm run dev
```

Open:

```text
http://127.0.0.1:5173
```

The web client uses `VITE_MATRITTO_API_BASE_URL`, defaulting to:

```text
http://localhost:8000
```

---

## Run With Docker

From the repository root:

```powershell
docker compose build
docker compose up -d
```

Open:

```text
http://127.0.0.1:5173
```

Backend health:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

Stop containers:

```powershell
docker compose down
```

---

## Optional PostgreSQL Profile

SQLite is recommended for quick local review. PostgreSQL is available as an optional local profile.

```powershell
$env:DATABASE_URL="postgresql+psycopg://matritto:matritto_dev_password@matritto-postgres:5432/matritto"
docker compose --profile postgres up -d matritto-postgres
docker compose --profile postgres run --rm matritto-backend python -m alembic upgrade head
docker compose --profile postgres up -d --build matritto-backend matritto-web
```

Return to SQLite-only mode:

```powershell
Remove-Item Env:\DATABASE_URL -ErrorAction SilentlyContinue
docker compose down
docker compose up -d --build
```

Do not use the placeholder PostgreSQL password in production.

---

## Run Evaluations

From the backend directory:

```powershell
cd backend
python -m pytest
python -m app.evaluation.rag_eval_runner
python -m app.evaluation.rag_eval_runner --strategy local_vector
python -m app.evaluation.rag_eval_runner --compare
python -m app.evaluation.answer_eval_runner
python -m app.ml.intent_classifier.train_intent_classifier
python -m app.evaluation.nlp_eval_runner
python -m app.evaluation.local_llm_answer_comparison_runner --provider deterministic
```

Optional local Ollama comparison:

```powershell
ollama list
$env:LLM_PROVIDER="ollama"
$env:OLLAMA_MODEL="qwen2.5-coder:7b"
python -m app.evaluation.local_llm_answer_comparison_runner --provider ollama
$env:LLM_PROVIDER="deterministic"
```

Run frontend tests and build:

```powershell
cd web
npm test
npm run build
```

---

## Environment Variables

Common backend variables:

```env
DATABASE_URL=sqlite:///./matritto.db
RAG_RETRIEVAL_STRATEGY=hybrid
LLM_PROVIDER=deterministic
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen2.5-coder:7b
OLLAMA_TIMEOUT_SECONDS=90
OLLAMA_MAX_OUTPUT_TOKENS=900
OLLAMA_TEMPERATURE=0.2
```

Common web variable:

```env
VITE_MATRITTO_API_BASE_URL=http://localhost:8000
```

Do not commit real `.env` files, local databases, exports, logs, keys, or credentials.

---

## Current Phase Status

Phase 25A expands the source-governed development corpus and hardens answer quality. It adds 34 short `needs_review` / `placeholder_summary` chunks for common symptoms, medication-boundary questions, urgent red flags, postpartum, newborn, Visit Prep, UK pathway wording, and Bangladesh fallback context. It also improves routing for reduced movement variants, compound red flags, postpartum heavy bleeding, newborn fever, and antacid/dose requests.

Phase 25B adds context-aware follow-up and answer-permission metadata. The backend now returns `needs_follow_up`, `follow_up_mode`, `missing_context`, `clarification_questions`, `answer_permission_level`, and a safe `context_summary`. Urgent routes still escalate first; follow-up questions are care-prep only. Generic quantity questions such as water intake or newborn sleep no longer trigger medication-boundary behavior unless medicine, antacid, dose, tablet, or supplement-use context is present.

Phase 25D adds a premium guided answer-card UI using existing backend fields. It does not change medical logic, add external services, or make production claims.

Phase 26 adds an optional local retrieval comparison strategy, `local_vector`, using deterministic TF-IDF cosine similarity blended with the existing audited local baseline. Hybrid remains the default. Unknown retrieval strategy values fall back to hybrid internally. No vector database, embeddings service, external API, production medical claim, or clinical-readiness claim is added.

Phase 27 adds the product MVP foundation: Journey Profile, guided follow-up loop, and answer-to-Visit-Prep handoff. Onboarding now stores prototype stage, baby age, and answer preferences; Ask Matritto can submit follow-up context back through `/chat/ask`; Timeline and Visit Prep use the same profile/answer metadata; and new review docs define content-review and private-alpha boundaries.

The default behavior remains deterministic. No vector database, paid/cloud LLM, public hosted demo, production medical claim, or clinical-readiness claim is added.

---

## Repository Notes

The public repository intentionally keeps the project focused on implementation, tests, and reproducible local review.

Internal planning reports, draft prompts, private audit notes, and generated screenshots are not required for the public repository. The README and source code are the primary public-facing portfolio materials.

---

## Limitations

Matritto is not production-ready.

Current limitations:

* No real authentication or verified identity provider.
* No clinician-reviewed production content.
* No production cloud deployment.
* No production monitoring, backup, retention, or audit governance.
* No production secret management.
* No vector database. The optional `local_vector` strategy is a local TF-IDF experiment only.
* Optional local Ollama integration is off by default.
* Source summaries are development paraphrases and require content, license, safety, and clinical review before production use.
* The NLP classifier and validator are English-first and prototype-level.
* Evaluation results are deterministic regression checks, not clinical validation.
* The web demo uses fictional data and must not be used with real health information.

---

## License

Repository code is licensed under the MIT License.

Matritto is educational support only and is not production medical software or a medical device.
