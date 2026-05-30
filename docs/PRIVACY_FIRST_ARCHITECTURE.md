# Privacy-First Architecture

## No Ad SDK Assumption

The MVP assumes no ad SDKs, affiliate tracking, or third-party marketing pixels.

## Minimal Data Collection

Collect only what is needed to provide guidance:

- Pregnancy profile.
- Daily check-ins.
- Symptoms.
- Visit-prep inputs.
- Recommendation interactions.

## Local-First Possibility

Core stage calculation, safety routing, and basic recommendations can run locally in future clients. Sensitive journaling or symptom history could be stored on-device if product requirements support it.

## Data Export and Delete

Users should be able to export and delete pregnancy profile data, symptom logs, check-ins, and chat history. Deletion should be plain-language and confirmed.

Phase 3 adds deterministic export and deletion request records:

- `DataExportRequest`
- `DataDeletionRequest`

These are lifecycle stubs. They record a request and status but do not yet package files or perform deletion.

## Separation of Health Data and Analytics

Health data should not be mixed with analytics identifiers. Product analytics should use minimized event names and avoid raw symptom text.

Phase 3 adds `AnalyticsEvent` with blocked health-like property keys. Event properties containing raw symptom, note, message, medication, condition, or diagnosis-like keys are rejected before storage.

## Plain-Language Privacy UX

Privacy screens should explain what data is collected, why it is used, how long it is retained, and how the user can remove it.

## Sensitive Data Handling

- Encrypt data in transit and at rest.
- Apply least-privilege access.
- Avoid logging raw free-text health details.
- Redact sensitive fields from application logs.
- Establish retention limits.

## Redacted Storage

Free-text route storage now uses deterministic redaction for email addresses, phone-like values, long numeric identifiers, and very long text. Stored fields use names such as `notes_redacted`, `message_redacted`, `response_redacted`, and `free_text_redacted`.

## Consent Records

Consent records support:

- `product_guidance`
- `health_data_storage`
- `analytics`
- `ai_processing`
- `research_opt_in`

The current service supports grant, revoke, active-check, and list operations.

## Audit Logging Plan

Audit access to sensitive records, admin actions, safety-route events, and data export or deletion requests. Keep audit logs separate from user-facing analytics.

Phase 15 adds a local metadata-only audit stub for Timeline edit/delete. It records event type, actor ID, item ID, changed field names, redaction status, request source, and timestamp. It does not store raw Timeline concern text or before/after values.

## Current Limitations

- SQLite is the local default and is not a production deployment choice by itself.
- The optional PostgreSQL Docker profile is closer to production-style persistence, but still needs production hosting, secrets, backups, encryption, retention, access control, and audit governance before real use.
- Export and deletion workflows are deterministic local stubs and still need identity checks, access controls, audit review, and production fulfillment design.
- Consent is exposed as public routes but still needs authentication and authorization.
- Encryption, access control, retention policy, and audit review workflows still need production design.

## Phase 8 Privacy Workflow Updates

- Consent routes support grant, revoke, active list, and active-check behavior.
- Export completion creates a local JSON snapshot using redacted stored fields only.
- Deletion completion supports `full_account`, `health_records_only`, `chat_history_only`, and `analytics_only`.
- Analytics rejects nested blocked health-like keys and unsupported event names.
- Generated daily brief, visit prep, and weekly summary records are persisted with redaction for fields that may carry user-entered text.
