# Audit Log Design

## Purpose

Matritto needs auditability for sensitive actions such as Timeline edit/delete without storing raw health text in audit records.

Phase 15 adds a lightweight local audit stub for Timeline edit/delete. It is not a production audit system.

## Current Audit Event Metadata

`AuditEvent` stores:

- `event_type`: currently `timeline_edit` or `timeline_delete`.
- `actor_user_id`: current prototype user ID or future resolved subject.
- `subject_id`: reserved for future verified auth subject.
- `item_id`: Timeline item ID.
- `changed_fields_json`: changed field names only.
- `redaction_status`: currently `metadata_only_no_raw_health_text`.
- `request_source`: currently `api`.
- `created_at`: event timestamp.

## What Audit Logs Must Not Store

Audit logs must not store:

- Raw Timeline concern text.
- Raw before/after values.
- Raw chat messages.
- Raw symptom descriptions.
- Raw Visit Prep notes.
- Email addresses, phone numbers, long IDs, medication names, or condition details from user free text.

## Current Implementation

Timeline edit records:

- `event_type: timeline_edit`
- field names supplied in the edit payload
- no raw before/after values

Timeline delete records:

- `event_type: timeline_delete`
- resource ID and actor metadata only
- no raw deleted concern text

## Production Requirements

Before production, audit logging needs:

- Verified identity integration.
- Retention policy.
- Access controls for audit readers.
- Tamper-resistance or append-only storage design.
- Export/delete governance decision for audit records.
- Monitoring for failed authorization attempts.
- Security review of every log sink.

## Current Limitations

- The audit log is stored in local SQLite.
- It is mutable by the same database access path as app data.
- It does not capture network/IP metadata.
- It does not capture failed authorization attempts.
- It should be treated as an engineering design stub only.
