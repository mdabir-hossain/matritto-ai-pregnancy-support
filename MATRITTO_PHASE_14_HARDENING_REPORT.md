# Matritto Phase 14 Hardening Report

## Summary

Phase 14 hardened the Phase 13 reduced-baby-movement demo slice. The flow still routes "My baby is moving less today. What should I do?" to urgent/red guidance, preserves source labels, supports Explain Simply without weakening urgency, saves to Timeline, reviews Timeline, and includes saved concerns in Visit Prep.

This phase added prototype `user_id` ownership boundaries, Timeline edit/delete flows with confirmation, stronger Explain Simply regression coverage, and accessibility/low-literacy improvements for the relevant demo screens.

## Files Changed

Backend:

- `backend/app/api/dependencies/user_context.py`
- `backend/app/api/routes/timeline.py`
- `backend/app/core/safety_constants.py`
- `backend/app/schemas/timeline.py`
- `backend/app/tests/test_phase14_hardening.py`

Frontend:

- `web/src/api/matrittoClient.ts`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/TimelinePanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`

Docs:

- `README.md`
- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `MATRITTO_PHASE_14_HARDENING_REPORT.md`

## Backend Changes

- Added a local `PrototypeUserContext` dependency stub for query-based `user_id` scoping.
- Added `PATCH /timeline/items/{item_id}` for simple Timeline edits.
- Added `DELETE /timeline/items/{item_id}?user_id=...` for user-scoped Timeline deletion.
- Timeline edit/delete returns `404` when the item does not exist or does not belong to the provided prototype `user_id`.
- Timeline edit keeps stored concern and generated summary redacted.
- Timeline-fed Visit Prep remains scoped by `payload.user_id`.
- Added `severe pain` to the urgent red-flag term list so bleeding/severe pain fixtures route urgent/red.

## Frontend Changes

- Added Timeline edit controls for concern text, stage, pregnancy week, baby age, and country.
- Added Timeline delete controls with an explicit confirmation step.
- Added accessible labels, `aria-label`s, `aria-live` status copy, and stronger focus states.
- Made Explain Simply more visible in the answer action row.
- Added low-literacy helper copy for symptom description and Visit Prep notes.
- Added a copy-friendly Visit Prep summary textarea.
- Improved mobile behavior for Timeline controls and confirmation actions.

## Auth/User-Ownership Boundary Design

Phase 14 does not implement production authentication. It adds a local prototype boundary:

- GET and DELETE Timeline routes use `user_id` as a required query parameter.
- PATCH Timeline uses `user_id` in the request body.
- The backend checks the Timeline item owner before edit/delete.
- Cross-user edit/delete attempts return `404` to avoid confirming whether another user's item exists.
- `backend/app/api/dependencies/user_context.py` contains a clear TODO for replacing this with a verified auth provider subject.

## Timeline Edit/Delete Behavior

- Editing updates existing Timeline rows; it does not create new health records.
- Editable fields are intentionally non-clinical memory fields: concern, stage, pregnancy week, baby age, country, and generated summary.
- `risk_level` and `source_answer_id` are not edited through the endpoint.
- Deleting removes the item from Timeline review and future timeline-fed Visit Prep.
- Existing data-rights deletion scopes already include Timeline items in `health_records_only` and `full_account`.

## Explain Simply Evaluation Behavior

New deterministic tests cover:

- Reduced baby movement urgent/red.
- Bleeding with severe pain urgent/red.
- Emotional crisis.
- Mild nausea routine.
- Nutrition routine.
- Appointment-prep routine.

Checks verify disclaimer presence, no diagnosis phrasing, urgent/crisis escalation wording, preserved "Do not wait" for reduced movement, and shorter reduced-movement simple explanation compared with the original answer text.

## Accessibility Improvements

- Added explicit labels and helper text for Ask Matritto and Visit Prep forms.
- Added focus-visible outlines for buttons, links, inputs, textareas, and source-summary controls.
- Added live status copy for Timeline and answer actions.
- Kept urgent visual treatment clear but calm with red-accent cards instead of alarm-heavy styling.
- Added mobile-friendly stacked Timeline action controls.

## Safety and Privacy Decisions

- SafetyRouter and ResponseValidator remain on the critical path.
- Explain Simply still reuses the same SafetyRouter, AIOrchestrator, RAG, and ResponseValidator path.
- No external LLM, paid API, vector database, medication guidance, diagnosis, raw sensitive logging, or production clinical claim was added.
- Source labels remain metadata-first and do not expose raw RAG chunks.
- Timeline edits store redacted concern and summary fields.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `159 passed, 357 warnings in 3.29s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

RAG eval compare:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result: keyword and hybrid all current metrics at `1.0`; BM25 retained the known `urgent-003` topic/source-type miss.

Answer eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.answer_eval_runner
```

Result: 30 cases, all rates at `1.0`, no failures.

NLP eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.nlp_eval_runner
```

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`. Known `partner_support-010` intent miss remains.

Web build:

```powershell
cd D:\Matritto\web
npm run build
```

Result: `tsc && vite build` completed successfully.

Web tests:

```powershell
cd D:\Matritto\web
npm test -- --run
```

Result: 1 test file passed, 2 tests passed.

Local API checks:

```powershell
cd D:\Matritto
# FastAPI running at http://127.0.0.1:8000
```

Result:

```json
{
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_created_id": 3,
  "timeline_list_count": 1,
  "timeline_patched_concern": "My baby is moving less this morning",
  "visit_urgency": "red",
  "visit_mentions_saved": "My baby is moving less this morning",
  "timeline_deleted": true
}
```

Banned descriptor scan:

```powershell
cd D:\Matritto
Run the standard case-insensitive banned descriptor scan with generated dependency and build folders excluded.
```

Result: no matches.

## Browser and Screenshot Verification

Browser tool discovery returned no callable browser tool in this session. No automated screenshots were generated. `docs/SCREENSHOT_CHECKLIST.md` was updated with Phase 14 screenshot targets and a fallback note. Verification used backend tests, evaluation runners, web build/tests, and direct local API checks.

## Limitations

- The `user_id` boundary is not production authentication.
- Timeline edit/delete is a prototype memory-management flow, not a full medical-record governance workflow.
- Explain Simply is English-only.
- Bangladesh wording remains a safe fallback unless reviewed Bangladesh-specific source content is added later.
- Source summaries remain development paraphrases requiring clinical/content review before production.
- SQLite remains local development persistence.
- Browser screenshots still need to be captured in a browser-enabled environment before portfolio publication.

## Recommended Phase 15 Next Steps

- Replace prototype `user_id` scoping with a real auth design and threat model.
- Add explicit audit-log design for Timeline edit/delete once production auth exists.
- Expand Explain Simply evaluation with readability metrics and human review examples.
- Add reviewed UK and Bangladesh care-pack source content.
- Add browser screenshot automation or manual screenshot artifacts for portfolio publishing.
- Start accessibility QA with keyboard-only and screen-reader passes.
