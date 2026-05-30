# Data Model

## UserProfile

- `id`
- `user_id`
- `display_name`
- `language`
- `region`
- `created_at`
- `updated_at`

## PregnancyProfile

- `id`
- `user_id`
- `due_date`
- `pregnancy_week`
- `trimester`
- `care_context`
- `known_preferences_json`
- `created_at`
- `updated_at`

## DailyCheckIn

- `id`
- `user_id`
- `date`
- `mood`
- `energy_level`
- `sleep_quality`
- `symptoms_json`
- `notes_redacted`
- `created_at`

## SymptomLog

- `id`
- `user_id`
- `symptom`
- `severity`
- `duration`
- `free_text_redacted`
- `safety_route`
- `created_at`

## ChatLog

- `id`
- `user_id`
- `message_redacted`
- `response_redacted`
- `safety_route`
- `retrieved_source_ids_json`
- `created_at`

## TimelineItem

- `id`
- `user_id`
- `stage`
- `pregnancy_week`
- `baby_age`
- `country`
- `concern_redacted`
- `risk_level`
- `generated_summary_redacted`
- `source_answer_id`
- `created_at`

## RecommendationEvent

- `id`
- `user_id`
- `recommendation_id`
- `title`
- `reason`
- `priority`
- `shown_at`
- `action_taken`

## RAGSource

- `id`
- `source_id`
- `title`
- `source_type`
- `evidence_level`
- `journey_stage`
- `week_start`
- `week_end`
- `trimester`
- `topic`
- `urgency`
- `language`
- `region`
- `citation`
- `reviewed_status`
- `created_at`

## RetrievedChunk

- `id`
- `chunk_id`
- `source_id`
- `text_preview`
- `score`
- `metadata_json`
- `created_at`

## SafetyRoute

- `id`
- `user_id`
- `route`
- `matched_terms_json`
- `reason`
- `recommended_action`
- `created_at`

## VisitPrep

- `id`
- `user_id`
- `visit_type`
- `what_to_mention_json`
- `questions_to_ask_json`
- `preparation_reminders_json`
- `visit_summary_json`
- `generated_at`
- `created_at`

## WeeklySummary

- `id`
- `user_id`
- `week_start_date`
- `symptoms_json`
- `mood_energy_pattern`
- `completed_actions_json`
- `suggested_focus`
- `created_at`

## ConsentRecord

- `id`
- `user_id`
- `consent_type`
- `status`
- `version`
- `granted_at`
- `revoked_at`

## DataExportRequest

- `id`
- `user_id`
- `status`
- `requested_at`
- `completed_at`
- `export_path`

## DataDeletionRequest

- `id`
- `user_id`
- `status`
- `requested_at`
- `completed_at`
- `deletion_scope`

## AnalyticsEvent

- `id`
- `analytics_id`
- `event_name`
- `event_properties_json`
- `created_at`

## AuditEvent

- `id`
- `event_type`
- `actor_user_id`
- `subject_id`
- `item_id`
- `changed_fields_json`
- `redaction_status`
- `request_source`
- `created_at`

## Privacy Storage Notes

- Free-text fields that may contain sensitive details are stored in redacted form.
- Analytics events use a separate identifier and must not contain raw health content.
- Consent, export, and deletion records are modeled separately from health guidance records.
- `DailyBriefRecord` stores generated daily brief output with `stage_summary_redacted`, `next_step_redacted`, and `suggested_question_redacted`.
- `DataDeletionRequest.deletion_scope` is limited to `full_account`, `health_records_only`, `chat_history_only`, and `analytics_only`.
- Export snapshots are generated from redacted stored fields and include daily brief, visit prep, weekly summary, chat, health, recommendation, profile, and consent categories.
- Completed deletion preserves the deletion request record for lineage while deleting in-scope user-owned records.
- Phase 12 adds timeline item persistence for user-confirmed saved concerns. Concern text and generated summaries are stored in redacted fields and included in export/delete health-record workflows.
- Phase 13 adds timeline review via `GET /timeline/items` and timeline-aware Visit Prep generation. No new database fields are required; Visit Prep reads redacted timeline fields and persists redacted generated summaries.
- Phase 14 adds Timeline edit/delete API behavior without adding database fields. Edits update the existing redacted concern and summary fields; deletes remove the Timeline item from review and future timeline-fed Visit Prep. Route-level prototype ownership uses `user_id` only and must be replaced with verified authentication before production.
- Phase 15 adds `AuditEvent` as a local metadata-only audit stub for Timeline edit/delete. Audit rows store event type, actor, item ID, changed field names, redaction status, request source, and timestamp. They do not store raw before/after health text.
