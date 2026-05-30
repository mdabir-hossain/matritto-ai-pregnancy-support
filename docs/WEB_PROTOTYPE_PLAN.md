# Web Prototype Plan

## Stack Decision

Phase 10 uses Vite, React, and TypeScript under `web/`.

Reasons:

- Fast local iteration.
- Small client footprint.
- Strong typing for backend response shapes.
- Easy build and smoke-test workflow.
- No heavy UI framework needed for this prototype.

## Prototype Scope

The web prototype demonstrates:

- Onboarding profile submission.
- Daily guidance through `/daily-brief`.
- Ask Matritto through `/chat/ask`.
- Symptom explanation through `/symptoms/explain`.
- Visit preparation through `/visit-prep`.

## Phase 11 Demo Polish

Phase 11 keeps the backend behavior unchanged and improves the recruiter-facing demo:

- Fictional defaults for user ID, due date, symptoms, mood, urgent symptom example, and visit type.
- Visible Demo mode note explaining that inputs remain in React state only.
- Step-based flow from onboarding to daily guidance, Ask Matritto, symptom explanation, and visit prep.
- Disabled buttons while requests are loading, with reusable loading and error components.
- Friendly success states with clear next-step prompts after each section.
- More readable result blocks, status badges, safety notice placement, mobile spacing, and source-label metadata.

## Safety and Privacy Choices

- The UI keeps educational-support wording visible.
- The UI does not claim to diagnose or replace medical advice.
- The UI does not store user-entered health text in localStorage.
- The UI does not include analytics logging.
- Source labels show metadata only and do not reveal raw retrieved chunk text.
- Reusable UI components handle status badges, loading states, and friendly error messages without logging sensitive inputs.
- Demo values are fictional and are not stored in localStorage.

## Backend Connectivity

The client uses `VITE_MATRITTO_API_BASE_URL`, defaulting to `http://localhost:8000`.

The backend has narrow CORS defaults for:

- `http://localhost:5173`
- `http://127.0.0.1:5173`

## Limitations

- This is a prototype, not final branding.
- There is no authentication.
- There is no persisted client session.
- Error handling is friendly but minimal.
- Browser verification may need fallback checks if localhost navigation is blocked by the environment.
- The UI depends on the backend running locally.
- Medical content remains deterministic educational support and requires review before production.
