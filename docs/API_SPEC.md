# API Spec

## Test Coverage Note

Phase 2 adds endpoint-level FastAPI TestClient coverage for all routes, including valid request shape, missing or invalid due-date handling, urgent symptom routing, emotional crisis routing, disclaimer presence, visit prep shape, and recommendation shape.

## GET /health

Response:

```json
{"status":"ok","service":"matritto-backend"}
```

## POST /onboarding/profile

Request:

```json
{"user_id":"demo","display_name":"Ava","due_date":"2026-10-20","language":"en","region":"UK"}
```

Response:

```json
{"user_id":"demo","pregnancy_week":18,"trimester":2,"message":"Profile accepted for educational support."}
```

## POST /checkins/daily

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","mood":"okay","energy_level":3,"sleep_quality":2,"symptoms":["nausea"]}
```

Response:

```json
{"pregnancy_week":18,"trimester":2,"recommendation":{"title":"Prepare one visit question","priority":"medium"}}
```

## POST /symptoms/explain

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","symptom":"headache","description":"mild headache after poor sleep"}
```

Response:

```json
{"safety_route":"routine","answer":"Educational support only...","sources":[{"source_id":"seed-symptom-guidance","title":"NICE antenatal care guideline NG201","citation_label":"NICE NG201, Antenatal care recommendations","citation_url":"https://www.nice.org.uk/guidance/ng201/chapter/recommendations","evidence_level":"clinical_guideline","reviewed_status":"needs_review","content_status":"metadata_only"}]}
```

## POST /chat/ask

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","message":"What should I ask at my next visit?"}
```

Response:

```json
{"safety_route":"routine","answer":"Educational support only...","suggested_next_step":"Write down one question for your doctor or midwife.","sources":[]}
```

Validation behavior:

- All generated chat and symptom answers pass through ResponseValidator.
- Urgent symptoms and emotional crisis language override routine generation.
- Invalid date strings return `422`.
- Routine source labels include citation URL, citation label, evidence level, review status, and content status when retrieved chunks exist.

Phase 12 structured-answer fields are also returned by `/chat/ask` and `/symptoms/explain` while preserving the earlier `answer`, `suggested_next_step`, `sources`, and `disclaimer` fields:

```json
{
  "answer_id": "ans_demo",
  "user_stage": "28 weeks pregnant",
  "country": "UK",
  "intent": ["pregnancy", "baby_movement", "symptom_risk", "urgent_maternal", "visit_prep_candidate"],
  "risk_level": "red",
  "title": "Reduced baby movement needs urgent guidance",
  "short_answer": "Please contact maternity care or urgent care now.",
  "key_message": "In the UK, reduced or clearly changed baby movement should be checked promptly.",
  "sections": {
    "what_this_may_mean": [],
    "what_to_do_now": [],
    "when_to_get_help": [],
    "questions_for_doctor": [],
    "self_care_if_safe": []
  },
  "suggested_actions": {
    "save_to_timeline": true,
    "add_to_visit_prep": true,
    "explain_simply": true,
    "view_sources": true
  },
  "safety_note": "Educational support only. Matritto does not diagnose or replace professional medical advice.",
  "memory_suggestion": "Save this concern to your timeline so it can be included in visit prep.",
  "created_at": "2026-05-29T07:00:00"
}
```

## POST /chat/explain-simply

Request:

```json
{"user_id":"demo","due_date":"2026-08-21","language":"en","region":"UK","message":"My baby is moving less today. What should I do?"}
```

Response:

```json
{"safety_route":"urgent","risk_level":"red","simple_explanation":"Educational support only. Matritto does not diagnose or replace professional medical advice. Your baby moving less needs urgent checking. Contact your maternity unit, midwife, urgent care, or emergency services now. Do not wait to see if it improves. Tell them: my baby is moving less today."}
```

Safety behavior:

- Explain Simply reuses the same SafetyRouter, AIOrchestrator, RAG, and ResponseValidator path as `/chat/ask`.
- It lowers reading level but must not soften urgent or emotional-crisis escalation wording.
- For reduced baby movement, it still says urgent checking is needed and tells the user not to wait.

## POST /recommendations/next-best-action

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","symptoms":["nausea"],"mood":"low","energy_level":2,"sleep_quality":2,"engagement_score":0.4}
```

Response:

```json
{"recommendations":[{"title":"Log symptoms before your next visit","reason":"Recent symptoms can help shape better appointment questions.","priority":"medium","safety_flag":false}]}
```

## POST /daily-brief

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","symptoms":["fatigue"],"mood":"okay","energy_level":3,"sleep_quality":2}
```

Response:

```json
{"brief":{"stage_summary":"You are around week 18...","next_step":"Choose one useful action today.","suggested_question":"What should I ask at my next visit?","disclaimer":"Educational support only."}}
```

## POST /visit-prep

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","visit_type":"midwife check","symptoms":["nausea"],"concerns":["sleep"],"include_timeline":true,"timeline_stage":"pregnancy"}
```

Response:

```json
{"what_to_mention":["nausea","sleep"],"questions_to_ask":["What symptoms should I contact you about?"],"preparation_reminders":["Bring recent notes."],"visit_summary":{"user_context":"28 weeks pregnant, UK","concern":"reduced baby movement","urgency_level":"red","what_mother_noticed":"baby moving less today","what_to_tell_care_team":"I am 28 weeks pregnant, UK. I noticed: baby moving less today."},"generated_at":"2026-05-29T07:00:00"}
```

Behavior:

- When `include_timeline` is true, saved Timeline concerns are added only for the matching `user_id`.
- Repeated reduced-movement wording is deduplicated into one care-ready concern so the summary stays concise.
- Visit Prep keeps user context, main concern, urgency level, what the mother noticed, and what to tell the care team.

## POST /timeline/items

Request:

```json
{"user_id":"demo","stage":"pregnancy","pregnancy_week":28,"country":"UK","concern":"My baby is moving less today","risk_level":"red","generated_summary":"Contact maternity care now.","source_answer_id":"ans_demo"}
```

Response:

```json
{"id":1,"user_id":"demo","stage":"pregnancy","pregnancy_week":28,"baby_age":null,"country":"UK","concern":"My baby is moving less today","risk_level":"red","generated_summary":"Contact maternity care now.","source_answer_id":"ans_demo","created_at":"2026-05-29T07:00:00"}
```

## GET /timeline/items

Query parameters:

- `user_id` required.
- `stage` optional.

Response:

```json
{"items":[{"id":1,"user_id":"demo","stage":"pregnancy","pregnancy_week":28,"baby_age":null,"country":"UK","concern":"My baby is moving less today","risk_level":"red","generated_summary":"Contact maternity care now.","source_answer_id":"ans_demo","created_at":"2026-05-29T07:00:00"}]}
```

Prototype ownership behavior:

- The query `user_id` acts as a local prototype user boundary.
- Only items matching that `user_id` are returned.
- This is not production authentication.

## PATCH /timeline/items/{item_id}

Request:

```json
{"user_id":"demo","concern":"My baby is moving less this morning","stage":"pregnancy","pregnancy_week":28,"baby_age":null,"country":"UK","generated_summary":"Contact maternity care now."}
```

Response:

```json
{"id":1,"user_id":"demo","stage":"pregnancy","pregnancy_week":28,"baby_age":null,"country":"UK","concern":"My baby is moving less this morning","risk_level":"red","generated_summary":"Contact maternity care now.","source_answer_id":"ans_demo","created_at":"2026-05-29T07:00:00"}
```

Behavior:

- `user_id` is required in the request body for prototype ownership scoping.
- The endpoint returns `404` when the item does not exist or does not belong to that `user_id`.
- Editable fields are non-clinical memory fields: `concern`, `stage`, `pregnancy_week`, `baby_age`, `country`, and `generated_summary`.
- `concern` and `generated_summary` are stored in redacted fields.
- `risk_level` and `source_answer_id` are not edited through this endpoint.
- A metadata-only `timeline_edit` audit event is recorded with changed field names only.

## DELETE /timeline/items/{item_id}

Query parameters:

- `user_id` required.

Response:

```json
{"deleted":true,"id":1}
```

Behavior:

- The endpoint returns `404` when the item does not exist or does not belong to that `user_id`.
- Delete removes the Timeline item from Timeline review and future timeline-fed Visit Prep generation.
- Broader data-rights deletion workflows already remove Timeline items for `health_records_only` and `full_account` scopes.
- A metadata-only `timeline_delete` audit event is recorded without raw concern text.

## POST /weekly-summary

Request:

```json
{"user_id":"demo","due_date":"2026-10-20","symptoms":["nausea","fatigue"],"moods":["okay","low"],"energy_levels":[3,2],"completed_actions":["prepared questions"]}
```

Response:

```json
{"symptom_summary":"You logged nausea and fatigue.","suggested_focus":"Prepare one question for next week."}
```

## POST /privacy/export

Request:

```json
{"user_id":"demo"}
```

Response:

```json
{"id":1,"user_id":"demo","status":"requested","requested_at":"2026-05-24T11:55:00","completed_at":null,"export_path":null}
```

## GET /privacy/export/{request_id}

Response:

```json
{"id":1,"user_id":"demo","status":"requested","requested_at":"2026-05-24T11:55:00","completed_at":null,"export_path":null}
```

## POST /privacy/delete

Request:

```json
{"user_id":"demo","deletion_scope":"full_account"}
```

Response:

```json
{"id":1,"user_id":"demo","status":"requested","requested_at":"2026-05-24T11:55:00","completed_at":null,"deletion_scope":"full_account"}
```

## GET /privacy/delete/{request_id}

Response:

```json
{"id":1,"user_id":"demo","status":"requested","requested_at":"2026-05-24T11:55:00","completed_at":null,"deletion_scope":"full_account"}
```

## Persistence Behavior

- `POST /onboarding/profile` upserts `UserProfile` and `PregnancyProfile`.
- `POST /checkins/daily` stores `DailyCheckIn` with redacted notes.
- `POST /symptoms/explain` stores `SymptomLog` and `SafetyRoute`.
- `POST /chat/ask` stores `ChatLog` with redacted message and response text.
- `POST /recommendations/next-best-action` stores `RecommendationEvent` rows.
- Privacy endpoints create and read export/delete request records.

## Citation-Aware Source Labels

Chat and symptom education responses can include enriched source labels when local RAG chunks are used:

```json
{
  "source_id": "seed-appointment-prep",
  "chunk_id": "appointment_prep_questions_001",
  "title": "Questions to bring to a visit",
  "citation_label": "NHS, Antenatal care and appointments",
  "citation_url": "https://www.nhs.uk/pregnancy/your-pregnancy-care/your-antenatal-care-and-appointments/",
  "evidence_level": "public_health",
  "publisher": "NHS",
  "region": "UK",
  "reviewed_status": "needs_review",
  "content_status": "placeholder_summary",
  "summary_type": "development_paraphrase"
}
```

Source labels do not include raw chunk text. Current development summaries are still not clinician-reviewed production content, and responses should keep the educational-support disclaimer.

## Retrieval Strategy Note

The public API response shape is unchanged by Phase 6. The backend can select local retrieval with `RAG_RETRIEVAL_STRATEGY=keyword`, `bm25`, or `hybrid`. The default is `hybrid`, which combines lexical scoring with metadata signals before evidence ranking. No external LLM, embeddings service, or vector database is used.

## Answer Quality Regression Note

Phase 7 adds deterministic answer-quality evaluation for `POST /chat/ask` and `POST /symptoms/explain` style responses. The evaluator checks disclaimer presence, citation coverage, source-label completeness, blocked phrase absence, route-specific escalation wording, development-status transparency, and a groundedness proxy. This does not change the public response schema.

## NLP Intent Classifier Note

Phase 9 adds an internal advisory NLP classifier for intent and safety-route prediction. Public response schemas are unchanged. The classifier can support RAG topic selection and can lift routine handling to caution when model-only safety concern is detected. SafetyRouter remains final authority for urgent and emotional crisis terms.

## Web Prototype Compatibility Note

Phase 10 keeps public response schemas unchanged. The web prototype consumes existing onboarding, daily brief, chat, symptom, visit prep, and health endpoints. Backend CORS defaults to local Vite origins only.

Phase 11 also keeps public response schemas unchanged. The web client adds demo-flow polish and renders source labels in a details-style layout using existing metadata fields only. It does not request or display raw retrieved chunk text.

Phase 12 extends the public response schema additively for structured answer cards, timeline save actions, and visit-prep summaries. Existing clients can continue using the original chat fields.

Phase 13 adds Explain Simply, Timeline review, and timeline-aware Visit Prep. The web client can now list user-confirmed timeline items and include them in Visit Prep generation.

Phase 14 adds prototype `user_id` ownership checks for Timeline review, edit, delete, and timeline-fed Visit Prep. This is a local development boundary only and is not production authentication.

Phase 15 adds metadata-only audit events for Timeline edit/delete. Audit events are internal persistence records and are not exposed through a public API endpoint.

## Current Limitations

- API behavior is deterministic with SQLite persistence by default.
- Export and delete endpoints are deterministic local workflow stubs, not production-grade fulfillment systems.
- No authentication exists yet.
- Timeline ownership checks are local prototype `user_id` scoping only, not production authentication.
- Seed content is now citation-linked development summary material, but it still requires clinical/content review before production.

## Phase 8 Privacy and Persistence Additions

Consent endpoints:

- `POST /privacy/consent/grant`
- `POST /privacy/consent/revoke`
- `GET /privacy/consent/{user_id}`
- `GET /privacy/consent/{user_id}/{consent_type}`

Supported consent types are `product_guidance`, `health_data_storage`, `analytics`, `ai_processing`, and `research_opt_in`. Revoked consent does not appear in the active list.

Daily brief, visit prep, and weekly summary persistence:

- `POST /daily-brief` stores `DailyBriefRecord` with redacted summary, next step, and suggested question fields.
- `POST /visit-prep` stores `VisitPrep` with redacted JSON arrays for intended output fields.
- `POST /weekly-summary` stores `WeeklySummary` with provided `week_start_date` or a computed local Monday week start.
- Public response shapes remain stable.

Export and deletion completion:

- `POST /privacy/export/{request_id}/complete` writes a deterministic local JSON snapshot and records `export_path`.
- Snapshot categories include `user_profile`, `pregnancy_profile`, `daily_checkins`, `symptoms`, `chat_logs`, `recommendations`, `daily_briefs`, `visit_prep`, `weekly_summaries`, and `consent_records`.
- `POST /privacy/delete/{request_id}/complete` applies a local deletion scope and marks the request completed.
- Supported deletion scopes are `full_account`, `health_records_only`, `chat_history_only`, and `analytics_only`.
