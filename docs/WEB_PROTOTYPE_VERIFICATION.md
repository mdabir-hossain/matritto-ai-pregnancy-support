# Web Prototype Verification

## Automated Checks

- Backend full test suite passes.
- Retrieval evaluation runner passes.
- Retrieval comparison runner completes.
- Answer-quality evaluation runner passes.
- NLP evaluation runner completes.
- Web build succeeds.
- Web render and source-label tests pass.
- Banned descriptor scan returns no matches.
- `npm install` completes with zero reported vulnerabilities.
- Phase 11 source-label test confirms citation label, publisher, region, evidence level, reviewed status, content status, and summary type render without raw chunk text.

## Manual Checklist

- Start backend on `http://localhost:8000`.
- Start web prototype on `http://127.0.0.1:5173`.
- Confirm backend health status appears in the top strip.
- Confirm the Demo mode note is visible and says the values are fictional and state-only.
- Submit onboarding and confirm pregnancy week, trimester, and accepted message appear.
- Confirm Daily Guidance is disabled until onboarding succeeds.
- Generate daily guidance and confirm stage summary, next step, suggested question, and disclaimer appear.
- Ask a routine appointment question and confirm safety route, answer, next step, disclaimer, and source labels when available.
- Expand source labels and confirm title, citation label, publisher, region, evidence level, reviewed status, content status, summary type, and development summary review note are readable.
- Ask an urgent symptom question such as heavy bleeding and confirm urgent professional support guidance appears.
- Use the symptom explainer and confirm source labels render without raw chunk text.
- Generate visit prep and confirm what to mention, questions to ask, and preparation reminders appear.
- Resize to mobile width and confirm forms, buttons, notices, and source metadata remain readable.
- Confirm visible copy stays educational and does not make diagnosis, reassurance, or symptom-minimization claims.

## Latest Verification Notes

Last checked: 2026-05-25 10:55:01 +01:00.

- Backend API flow checks passed for health, onboarding, daily brief, routine Ask Matritto, urgent symptom explainer, and visit prep.
- Web build passed with `npm run build`.
- Web tests passed with 2 Vitest tests.
- In-app browser verification was attempted for both `http://127.0.0.1:5173` and `http://localhost:5173`, but browser navigation was blocked by the browser client before page load. Automated render tests and direct API checks were used as fallback verification in this environment.

## Phase 11 Verification Focus

Phase 11 should verify:

- Demo mode helper note renders.
- Onboarding success unlocks the daily guidance step.
- All submit buttons disable while requests are loading.
- API errors use friendly messages and do not expose stack traces.
- Source labels use a details-style layout and do not show raw retrieved chunk text.
- Mobile layout keeps notices, forms, buttons, result blocks, and source labels readable.
