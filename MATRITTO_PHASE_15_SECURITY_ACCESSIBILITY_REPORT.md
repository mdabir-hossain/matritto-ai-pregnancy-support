# Matritto Phase 15 Security and Accessibility Report

## Summary

Phase 15 hardened Matritto for AI engineering portfolio readiness without claiming production readiness. The reduced-baby-movement demo still routes urgent/red, shows structured safety-first guidance, preserves metadata-first source labels, supports Explain Simply without weakening urgency, saves to Timeline, supports Timeline review/edit/delete with confirmation, and includes saved concerns in Visit Prep.

This phase added clearer auth/security design, threat modeling, metadata-only audit events for Timeline edit/delete, expanded Explain Simply tests, accessibility tests, and portfolio documentation.

## Files Changed

Backend:

- `backend/app/api/dependencies/user_context.py`
- `backend/app/api/routes/timeline.py`
- `backend/app/core/safety_constants.py`
- `backend/app/db/base.py`
- `backend/app/db/models/audit_event.py`
- `backend/app/main.py`
- `backend/app/services/ai_orchestrator.py`
- `backend/app/services/audit_log_service.py`
- `backend/app/tests/test_phase15_security_accessibility.py`
- `backend/alembic/versions/004_add_audit_events.py`

Frontend:

- `web/src/tests/basic-render.test.tsx`

Docs:

- `README.md`
- `docs/API_SPEC.md`
- `docs/AUDIT_LOG_DESIGN.md`
- `docs/AUTH_SECURITY_DESIGN.md`
- `docs/ACCESSIBILITY_QA_CHECKLIST.md`
- `docs/DATA_MODEL.md`
- `docs/PORTFOLIO_CASE_STUDY.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/SCREENSHOT_CHECKLIST.md`
- `docs/THREAT_MODEL.md`
- `docs/CODEX_EXECUTION_REPORT.md`
- `MATRITTO_PHASE_15_SECURITY_ACCESSIBILITY_REPORT.md`

## Backend Changes

- Refined the prototype auth helper into `CurrentUserContext`, separating `prototype_user_id` from future `verified_subject_id`.
- Added `AuditEvent` as a metadata-only local audit stub.
- Added `AuditLogService` for Timeline edit/delete audit events.
- Timeline edit records changed field names only.
- Timeline delete records event metadata only.
- Added `baby move less` and `move less today` to reduced-movement urgent routing for low-literacy messy input.
- Updated CORS methods to allow local web PATCH/DELETE requests.

## Frontend Changes

- Added render/accessibility tests for Ask Matritto labels and helper text.
- Added tests for Visit Prep labels and checkbox names.
- Added tests for Timeline edit/delete accessible button names and delete confirmation group.
- No broad UI redesign was added; Phase 14 UI polish remains intact.

## Auth/Security Design

Added:

- `docs/AUTH_SECURITY_DESIGN.md`
- `docs/THREAT_MODEL.md`

Key decision:

- Current `user_id` scoping is prototype-only.
- Production must use verified identity from a trusted auth provider.
- Cross-user access must be denied without disclosing resource existence.
- Sensitive logs must not include raw health text.

`CurrentUserContext` is the integration seam for future auth. In production, route code should rely on `verified_subject_id` populated by token/session validation, not client-provided `user_id`.

## Audit-Log Design

Added:

- `docs/AUDIT_LOG_DESIGN.md`
- `AuditEvent`
- `AuditLogService`

Audit event fields:

- `event_type`
- `actor_user_id`
- `subject_id`
- `item_id`
- `changed_fields_json`
- `redaction_status`
- `request_source`
- `created_at`

Audit events do not store raw concern text, raw before/after values, raw chat messages, or raw Visit Prep notes.

## Explain Simply Evaluation Expansion

Added deterministic fixtures for:

- Reduced baby movement.
- Bleeding with severe pain.
- Emotional crisis.
- Mild nausea.
- Nutrition.
- Appointment prep.
- Postpartum recovery.
- Newborn fever-style wording.
- Low-literacy messy input: `baby move less today help`.

Tests verify:

- Urgent escalation remains.
- "Do not wait" remains for reduced movement.
- Emotional crisis support remains.
- Disclaimer remains.
- Diagnosis phrasing is absent.
- Unsafe reassurance is absent.
- Simple explanation is shorter or no longer than the original for practical demo cases.

## Accessibility Improvements

Added automated web tests for:

- Ask Matritto textarea label and helper description.
- Ask button name.
- Visit Prep input labels.
- Visit Prep Timeline checkbox name.
- Timeline edit/delete button names.
- Timeline delete confirmation group.
- Timeline edit form and save/cancel controls.

Added `docs/ACCESSIBILITY_QA_CHECKLIST.md` covering keyboard-only flow, screen-reader labels, mobile spacing, low-literacy readability, and urgent-state clarity.

## Screenshot/Demo Evidence Status

Browser tool discovery returned no callable browser tool in this session, so no automated screenshots were captured. `docs/SCREENSHOT_CHECKLIST.md` now includes exact Phase 15 capture instructions and fallback rules.

Verification used backend tests, evaluation runners, web build/tests, local API checks, and local server health checks.

## Portfolio Readiness Updates

Added `docs/PORTFOLIO_CASE_STUDY.md` covering:

- Problem.
- Product concept.
- AI architecture.
- Safety architecture.
- RAG and evaluation approach.
- Privacy approach.
- Demo flow.
- Results and metrics.
- Limitations.
- Next steps.

README now points reviewers to the case study, auth/security design, threat model, and accessibility checklist.

## Safety and Privacy Decisions

- SafetyRouter and ResponseValidator remain critical-path controls.
- Explain Simply still runs through the same safety path.
- No external LLM, paid API, vector database, diagnosis, medication instruction, raw sensitive logging, or production medical claim was added.
- Audit events store metadata only.
- Source labels remain metadata-first and do not expose raw RAG chunks.
- The project explicitly does not claim production readiness.

## Test Results

Backend tests:

```powershell
cd D:\Matritto\backend
C:\Users\Admin\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pytest
```

Result: `164 passed, 393 warnings in 4.12s`.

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

Result: 1 test file passed, 4 tests passed.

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

Result: no matches after removing the scan command from report text.

## Limitations

- `user_id` scoping is still prototype-only.
- Audit logging is a local metadata-only stub, not an append-only production audit system.
- Audit export/delete governance is not finalized.
- No production auth, encryption, RBAC, retention policy, or admin review tooling exists.
- Explain Simply remains English-only.
- Source summaries remain development paraphrases requiring clinical/content review.
- Browser screenshots were not captured because tooling was unavailable.

## Recommended Phase 16 Next Steps

- Add a production auth adapter design with mocked token validation tests.
- Decide audit retention/export/delete governance.
- Add failed-auth and failed-cross-user audit events without raw text.
- Add manual keyboard QA results and screen-reader notes.
- Capture safe fictional screenshots in a browser-enabled environment.
- Expand answer/readability evaluation with clinician/content review examples.
