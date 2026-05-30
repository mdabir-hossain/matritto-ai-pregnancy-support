# Matritto Phase 15.5 Demo Polish Report

## Summary

Phase 15.5 polished the local web demo for consistent, credible portfolio screenshots. The fictional reduced-baby-movement flow now stays aligned around a 28-week UK pregnancy across onboarding, daily guidance, Ask Matritto, Timeline, and Visit Prep.

The core AI/safety architecture was not changed. SafetyRouter and ResponseValidator remain critical-path controls.

## Files Changed

Backend:

- `backend/app/services/visit_prep_service.py`
- `backend/app/tests/test_visit_prep.py`

Frontend:

- `web/src/App.tsx`
- `web/src/components/SourceLabels.tsx`
- `web/src/components/SymptomExplainerPanel.tsx`
- `web/src/components/VisitPrepPanel.tsx`
- `web/src/styles/global.css`
- `web/src/tests/basic-render.test.tsx`

Docs:

- `README.md`
- `docs/API_SPEC.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `MATRITTO_PHASE_15_5_DEMO_POLISH_REPORT.md`

## Demo Consistency Fixes

- Updated the default web demo due date to 90 days from today so the backend's real due-date calculation returns week 28.
- Did not add a production or API pregnancy-week override.
- Kept Timeline save behavior using the structured answer's parsed week.
- Local API verification confirmed:
  - profile week: `28`
  - daily brief mentions week 28
  - Ask stage: `28 weeks pregnant`
  - Timeline week: `28`
  - Visit Prep context: `28 weeks pregnant, UK`

## UI Polish Changes

- Fixed section labels:
  - Step 1: Onboarding
  - Step 2: Daily Guidance
  - Step 3: Ask Matritto
  - Step 4: Timeline
  - Step 5: Symptom Explainer
  - Step 6: Visit Prep
- Tightened header, notice, answer card, simple explainer, Timeline card, and panel spacing.
- Updated demo note copy to explicitly frame the 28-week UK reduced-movement screenshot scenario.

## Visit Prep Deduplication Behavior

Visit Prep now deduplicates repeated reduced-movement wording across symptoms, explicit concerns, and saved Timeline concerns.

Example inputs:

- `reduced baby movement`
- `baby moving less today`
- `My baby is moving less today`

Care-ready output:

- `My baby is moving less today`

The summary still includes user context, concern, urgency level, what mother noticed, what to tell the care team, questions to ask, and preparation reminders.

## Source-Label Changes

- Source labels remain metadata-first and expandable.
- Collapsed source labels now show compact screenshot-friendly metadata:
  - title
  - publisher
  - region
  - review status
  - content status
- Expanded details still show citation label, evidence level, summary type, and other metadata.
- Raw retrieved chunk text is not exposed.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `165 passed, 394 warnings in 3.58s`.

RAG eval default:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m app.evaluation.rag_eval_runner
```

Result: hybrid strategy, 40 queries, all route/topic/urgency/source-type/journey-stage/region metrics at `1.0`, no failures.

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

Result: 1 test file passed, 4 tests passed.

Local API checks:

```json
{
  "profile_week": 28,
  "daily_mentions_week_28": true,
  "ask_stage": "28 weeks pregnant",
  "ask_route": "urgent",
  "ask_risk": "red",
  "ask_sources": 2,
  "explain_has_do_not_wait": true,
  "timeline_week": 28,
  "visit_context": "28 weeks pregnant, UK",
  "visit_mentions": "My baby is moving less today",
  "visit_concern": "My baby is moving less today",
  "visit_urgency": "red",
  "timeline_deleted": true
}
```

Banned descriptor scan:

Result: no matches after excluding generated dependency/build/cache folders.

## Screenshot Status

Browser automation tooling was not callable through the available tool interface in this session. Screenshots were not captured. `docs/SCREENSHOT_CHECKLIST.md` was updated with the Phase 15.5 screenshot list and exact consistency checks.

## Limitations

- The web demo remains local, unauthenticated, and prototype-only.
- Screenshots still need to be captured manually or in a browser-enabled environment.
- Source summaries remain development paraphrases requiring clinical/content review.
- The UI is screenshot-polished, not final product branding.

## Recommended Next Step

Capture the six Phase 15.5 screenshots from `docs/SCREENSHOT_CHECKLIST.md` using only fictional demo data, then add them to the portfolio case study or README with the same prototype limitations.
