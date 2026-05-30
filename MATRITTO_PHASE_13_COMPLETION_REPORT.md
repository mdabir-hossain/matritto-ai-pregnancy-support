# Matritto Phase 13 Completion Report

## Summary

Phase 13 rounded out the Phase 12 AI product slice for the reduced baby movement demo flow. The user can now ask the urgent question, receive a structured red-risk answer, view sources, save the concern to Timeline, review saved Timeline items, request Explain Simply, and generate Visit Prep from saved Timeline concerns.

## Files Changed

Backend:

- `backend/app/api/routes/chat.py`
- `backend/app/api/routes/timeline.py`
- `backend/app/api/routes/visit_prep.py`
- `backend/app/schemas/chat.py`
- `backend/app/schemas/timeline.py`
- `backend/app/schemas/visit_prep.py`
- `backend/app/services/answer_generation.py`
- `backend/app/services/simple_explainer.py`
- `backend/app/services/safety_router.py`
- `backend/app/tests/test_phase13_ai_product_completion.py`

Frontend:

- `web/src/api/matrittoClient.ts`
- `web/src/App.tsx`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/TimelinePanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`

Docs:

- `README.md`
- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `MATRITTO_PHASE_13_COMPLETION_REPORT.md`

## Backend Changes

- Added `POST /chat/explain-simply`.
- Added `GET /timeline/items?user_id=...&stage=...`.
- Added `TimelineItemsResponse`.
- Added `SimpleExplainer`, which keeps urgent and crisis wording intact.
- Added timeline-aware Visit Prep generation through `include_timeline` and `timeline_stage`.
- Made action flags more context-aware: emotional crisis answers do not suggest Timeline or Visit Prep actions.
- Added a mild-nausea safety-router exception so mild nausea without worsening or severe terms can remain routine.
- Added Phase 13 structured-answer regression tests.

## Frontend Changes

- Added an Explain Simply button and simple explanation block to Ask Matritto.
- Added a Timeline panel that lists saved concerns from the backend.
- Updated Visit Prep with an "Include saved Timeline concerns" option.
- Updated Today links to include Timeline.
- Polished red-risk, timeline, and simple-explainer styling while keeping the UI calm and uncluttered.

## Explain-Simply Safety Decisions

- Explain Simply reuses the same answer path as `/chat/ask`: SafetyRouter, AIOrchestrator, RAG, and ResponseValidator remain in the flow.
- It lowers reading level but does not reduce urgency.
- For reduced baby movement it still says urgent checking is needed, tells the user to contact maternity unit, midwife, urgent care, or emergency services now, and says not to wait.
- Emotional crisis wording still points to emergency services or a trusted person who can stay with the user.

## Timeline Review Behavior

- Timeline list returns only user-confirmed saved Timeline items.
- Items can be filtered by `stage`.
- Returned fields include stage, pregnancy week or baby age, country, risk level, generated summary, created date, and source answer ID.
- Stored concern and generated summary fields remain redacted.

## Visit Prep Integration Behavior

- Visit Prep can consume saved Timeline concerns when `include_timeline` is true.
- Timeline items are added to `what_to_mention`.
- Red Timeline items lift Visit Prep urgency to red.
- Generated questions include assessment-focused wording for red saved concerns.
- Visit Prep summary includes user context, concern, urgency level, what the mother noticed, and what to tell the care team.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `154 passed, 334 warnings in 3.08s`.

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

Result: 38 cases, intent accuracy `0.9737`, macro F1 `0.9524`, safety route accuracy `1.0`, urgent recall `1.0`, emotional crisis recall `1.0`. Existing `partner_support-010` intent miss remains.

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

Manual local API checks:

- `/chat/ask` reduced movement returned `risk_level: red`, `safety_route: urgent`, and source `warning_movement_urgent_001`.
- `/chat/explain-simply` returned urgent simple wording.
- `/timeline/items` saved and listed the concern.
- `/visit-prep` with `include_timeline: true` generated a red Visit Prep summary from the saved concern.

Browser verification:

- Browser plugin discovery returned no callable browser tool in this session.
- Local backend responded at `http://127.0.0.1:8000`.
- Local Vite responded at `http://127.0.0.1:5173`.
- Fallback verification used backend tests, web tests, web build, local HTTP checks, and direct API checks.

## Limitations

- No authentication or user ownership enforcement exists yet.
- Timeline review is a prototype-level list, not a full editable memory system.
- Explain Simply is English-only.
- Bangladesh wording remains a safe fallback and does not claim reviewed Bangladesh-specific clinical guidance.
- Source summaries remain development paraphrases requiring clinical/content review before production.
- Browser automation was unavailable in this session.

## Recommended Phase 14 Next Steps

- Add authenticated user ownership boundaries for Timeline and Visit Prep.
- Add Timeline delete/edit flows with consent-aware confirmation.
- Add structured answer evaluation fixtures for Explain Simply.
- Add reviewed country care pack content for UK and Bangladesh.
- Add browser screenshot verification once Browser tooling is available.
- Start accessibility QA for low-literacy flows, including screen-reader labels and mobile spacing.
