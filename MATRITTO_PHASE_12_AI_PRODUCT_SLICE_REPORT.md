# Matritto Phase 12 AI Product Slice Report

## Summary

Phase 12 implemented a safe end-to-end product slice for the demo question: "My baby is moving less today. What should I do?"

The flow now classifies reduced baby movement as pregnancy plus baby movement plus symptom risk, assigns red risk, returns a structured answer card, shows source labels, supports Save to Timeline, supports Add to Visit Prep, and generates a care-ready visit summary.

## Files Changed

Backend:

- `backend/app/core/safety_constants.py`
- `backend/app/schemas/chat.py`
- `backend/app/schemas/visit_prep.py`
- `backend/app/schemas/timeline.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/answer_generation.py`
- `backend/app/services/country_care_pack.py`
- `backend/app/services/visit_prep_service.py`
- `backend/app/services/data_rights_service.py`
- `backend/app/api/routes/chat.py`
- `backend/app/api/routes/timeline.py`
- `backend/app/api/routes/visit_prep.py`
- `backend/app/db/base.py`
- `backend/app/db/models/timeline_item.py`
- `backend/app/db/models/visit_prep.py`
- `backend/alembic/versions/003_add_timeline_items.py`
- `backend/app/tests/test_phase12_ai_product_slice.py`
- `backend/app/tests/test_ai_orchestrator.py`
- `backend/app/tests/test_citation_labels.py`
- `backend/app/tests/test_db_models.py`

Frontend:

- `web/src/api/matrittoClient.ts`
- `web/src/App.tsx`
- `web/src/components/AskMatrittoPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`

Docs:

- `docs/API_SPEC.md`
- `docs/DATA_MODEL.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `MATRITTO_PHASE_12_AI_PRODUCT_SLICE_REPORT.md`

## Backend Architecture Changes

- Extended `/chat/ask` and `/symptoms/explain` with additive structured answer fields while preserving existing fields.
- Added `SafeStructuredAnswerGenerator` behind an `AnswerGenerator` protocol.
- Added `FutureOpenAIAnswerGenerator` as a placeholder only. It does not require or call any external LLM.
- Added `CountryCarePackService` for UK, Bangladesh, and global fallback wording.
- Added `/timeline/items` for user-confirmed saved concerns.
- Extended Visit Prep to return and persist a care-ready summary.
- Included timeline items in privacy export and health-record deletion workflows.

## Frontend Architecture Changes

- Updated the Ask Matritto panel to render structured answer sections instead of a single paragraph.
- Added red-risk styling that is clear without becoming visually alarming.
- Added real Save to Timeline and Add to Visit Prep actions.
- Added a small Today strip linking to Ask Matritto, Visit Prep, and Timeline actions.
- Kept source labels expandable and metadata-first without raw chunk text.

## Structured Answer Contract

The structured contract includes:

- `answer_id`
- `user_stage`
- `country`
- `intent`
- `risk_level`
- `title`
- `short_answer`
- `key_message`
- `sections.what_this_may_mean`
- `sections.what_to_do_now`
- `sections.when_to_get_help`
- `sections.questions_for_doctor`
- `sections.self_care_if_safe`
- `suggested_actions`
- `sources`
- `safety_note`
- `memory_suggestion`
- `created_at`

Existing `answer`, `suggested_next_step`, `sources`, and `disclaimer` fields remain available.

## Safety Decisions

- Reduced baby movement phrases now include "baby moving less", "moving less today", "less movement", and similar wording in the urgent red-flag rule set.
- For the demo scenario, Matritto returns `risk_level: red` and `safety_route: urgent`.
- The answer avoids "wait and see" style advice.
- The response tells the user to contact maternity care, a midwife, urgent care, or emergency services depending on country context.
- SafetyRouter remains on the critical path before answer generation.
- ResponseValidator remains on the critical path after answer generation.

## Country Care Pack Decisions

- UK wording points to the maternity unit or midwife and emergency services if urgent help cannot be reached.
- Bangladesh has a safe fallback because Bangladesh-specific source wording is not reviewed yet.
- Global fallback points to doctor, midwife, maternity unit, emergency services, or local urgent care.
- Country care packs are deterministic local code, not external services.

## Demo Flow Walkthrough

1. User asks: "My baby is moving less today. What should I do?"
2. SafetyRouter detects urgent reduced-movement wording.
3. AIOrchestrator builds intent labels: pregnancy, baby_movement, symptom_risk, urgent_maternal, visit_prep_candidate.
4. RAG retrieves the reduced fetal movement warning-sign source label.
5. SafeStructuredAnswerGenerator returns a red structured answer card.
6. Frontend renders key message, what to do now, when to get help, questions to ask, and source labels.
7. Save to Timeline posts a red concern record to `/timeline/items`.
8. Add to Visit Prep posts the concern, questions, urgency, and what the mother noticed to `/visit-prep`.
9. Visit Prep returns a doctor/midwife-ready summary with context, urgency, concern, noticed change, and what to tell care.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `149 passed, 319 warnings in 3.25s`.

RAG eval:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

RAG compare:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner --compare
```

Result: keyword and hybrid all current fixture metrics at `1.0`; BM25 retained the known `urgent-003` topic/source-type miss.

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

- `GET /health` returned `{"status":"ok","service":"matritto-backend"}`.
- `POST /chat/ask` for reduced baby movement returned red structured guidance.
- `POST /timeline/items` saved the concern.
- `POST /visit-prep` returned a red visit summary.

Browser note: the Browser plugin was not available through tool discovery in this session, so verification used build, Vitest render tests, local HTTP checks, and direct API checks.

## Limitations

- Source summaries remain development paraphrases and require review before production.
- Bangladesh-specific reduced-movement source wording is not reviewed yet; Bangladesh uses safe fallback wording.
- No authentication exists.
- SQLite remains local development persistence.
- Timeline save is user-confirmed but still prototype-level.
- `explain_simply` is exposed as an action flag but is not a separate endpoint yet.
- Browser plugin verification was unavailable in this session.

## Recommended Phase 13 Next Steps

- Add an `explain simply` endpoint or mode that preserves safety wording while lowering reading level.
- Add reviewed Bangladesh and UK country care pack source content.
- Add a timeline list endpoint and UI panel.
- Add authentication and user ownership checks before production persistence.
- Expand structured answer evaluation fixtures beyond the reduced-movement demo.
- Add browser screenshot verification once the Browser plugin is available.
