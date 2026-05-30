# Phase 10 — Lightweight Web Prototype

Status: next recommended prompt.

```text
Continue Matritto Phase 10 as a senior product engineer, frontend engineer, backend engineer, privacy engineer, and AI safety reviewer.

Project: Matritto

Current state:
Matritto now has:
- FastAPI backend
- safety routing
- ResponseValidator
- source-governed RAG
- keyword/BM25/hybrid retrieval
- retrieval evaluation runner
- answer-quality evaluation runner
- privacy-safe persistence
- consent routes
- export/delete workflows
- persisted daily brief, visit prep, and weekly summary outputs
- NLP Intent & Safety Classifier using TF-IDF + Logistic Regression
- NLP evaluation runner
- backend tests

Core Phase 10 goal:
Build the first visible lightweight web prototype that consumes the deterministic backend and demonstrates Matritto’s core product flows:
1. onboarding
2. daily guidance
3. Ask Matritto
4. symptom explainer
5. visit prep

Important:
- Do NOT add external LLMs.
- Do NOT add paid APIs.
- Do NOT add vector DB.
- Do NOT add unsafe medical claims.
- Do NOT weaken SafetyRouter, IntentClassifierService, or ResponseValidator.
- Do NOT log raw sensitive text in analytics.
- Keep all medical content educational and non-diagnostic.
- Do not use the banned product descriptor anywhere.

Medical safety:
Matritto provides educational support only and does not replace medical advice. The UI must not say it diagnoses, confirms safety, replaces a doctor/midwife, or tells users symptoms are harmless.

PHASE 10A — Inspect repo

Start by inspecting:
- AGENTS.md
- docs/PROJECT_SOURCE_OF_TRUTH.md
- docs/CODEX_EXECUTION_REPORT.md
- docs/FIRST_CLIENT_DECISION.md
- docs/API_SPEC.md
- docs/SAFETY_AND_MEDICAL_BOUNDARIES.md
- docs/NLP_CLASSIFIER_EVALUATION_REPORT.md
- docs/ARCHITECTURE.md
- README.md
- backend/app/api/routes
- backend/app/schemas
- backend/app/services
- current tests

Document assumptions in the updated execution report.

PHASE 10B — Choose web prototype stack

Create a lightweight web client.

Preferred stack:
- Vite + React + TypeScript
- simple CSS modules or plain CSS
- no heavy UI framework unless already present
- keep design mature, clean, and accessible

Create:

/web
  package.json
  index.html
  vite.config.ts
  tsconfig.json
  src/
    main.tsx
    App.tsx
    api/
      matrittoClient.ts
    components/
      Layout.tsx
      OnboardingForm.tsx
      DailyGuidancePanel.tsx
      AskMatrittoPanel.tsx
      SymptomExplainerPanel.tsx
      VisitPrepPanel.tsx
      SourceLabels.tsx
      SafetyNotice.tsx
    styles/
      global.css
    tests/
      basic-render.test.tsx

PHASE 10C — Add API client

Create:
web/src/api/matrittoClient.ts

Support:
- health check
- onboarding profile
- daily brief
- chat ask
- symptom explain
- visit prep

Use:
- VITE_MATRITTO_API_BASE_URL
- default: http://localhost:8000

Handle errors safely:
- friendly error messages
- no stack traces
- no sensitive localStorage
- no analytics logging

PHASE 10D — Build user-facing flows

Create a single-page prototype with:

1. Product header
2. Onboarding
3. Daily Guidance
4. Ask Matritto
5. Symptom Explainer
6. Visit Prep

Show source labels where available and visible educational disclaimer.

PHASE 10E — Safety-first UI copy

Use:
- “Educational support only. Matritto does not replace medical advice.”
- “If you mention urgent symptoms, Matritto may guide you to seek urgent professional support.”
- “For emergencies, contact local emergency services.”

Avoid:
- diagnosis
- “you are fine”
- “everything is normal”
- “no need to worry”
- safe/unsafe claims

PHASE 10F — Source label UI

Show:
- title
- citation label
- publisher
- evidence level
- region
- reviewed status
- content status
- summary type

Do not show raw chunk text.

PHASE 10G — Styling

Design direction:
- mature
- clean
- trustworthy
- accessible contrast
- mobile-responsive
- no clutter
- no ad-like cards
- no noisy gradients

PHASE 10H — Tests / verification

Add lightweight client tests if practical.

If tests are too heavy, create:
docs/WEB_PROTOTYPE_VERIFICATION.md

PHASE 10I — Backend compatibility

Only add safe CORS config if needed:
- allow localhost web dev origins by default
- use env var for allowed origins
- do not loosen safety behavior

PHASE 10J — Documentation updates

Create:
- docs/WEB_PROTOTYPE_PLAN.md
- docs/WEB_PROTOTYPE_VERIFICATION.md

Update:
- README.md
- backend/README.md
- docs/API_SPEC.md if needed
- docs/ARCHITECTURE.md
- docs/CODEX_EXECUTION_REPORT.md

PHASE 10K — Run commands

Run:
- backend full tests
- retrieval eval runner default
- retrieval eval runner --compare
- answer eval runner
- NLP eval runner
- web build if web client created
- web tests if configured
- banned descriptor scan

PHASE 10L — Update execution report

Update docs/CODEX_EXECUTION_REPORT.md with files changed, verification results, limitations, and next prompt.

Quality rules:
- Preserve deterministic behavior.
- Preserve backend tests.
- No external LLMs.
- No paid APIs.
- No vector DB.
- No unsafe medical claims.
- No raw sensitive text logging.
```
