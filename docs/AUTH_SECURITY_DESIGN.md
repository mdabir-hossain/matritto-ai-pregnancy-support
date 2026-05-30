# Auth and Security Design

## Current Prototype Boundary

Matritto currently uses a local prototype `user_id` boundary. This is not authentication and must not be described as production access control.

Current behavior:

- Timeline list/delete reads `user_id` from the query string.
- Timeline edit reads `user_id` from the request body.
- Backend route code checks that the requested Timeline item belongs to that `user_id`.
- Cross-user Timeline edit/delete returns `404`.
- Visit Prep only includes Timeline items matching the request `user_id`.

The `CurrentUserContext` interface in `backend/app/api/dependencies/user_context.py` separates the local prototype ID from a future verified auth subject:

- `prototype_user_id`: current local demo boundary.
- `verified_subject_id`: future identity-provider subject.
- `auth_mode`: currently `prototype_user_id`.
- `request_source`: currently `api`.

## Production Requirement

Production must use verified identity. A future auth provider should set `verified_subject_id` from a validated token or server-side session, not from a user-supplied request field.

Production requirements:

- Verify identity before reading or mutating user-owned records.
- Never trust client-provided `user_id` as the authority.
- Deny cross-user access consistently.
- Avoid confirming whether another user's resource exists.
- Apply authorization to consent, export, delete, Timeline, Visit Prep, chat history, symptom logs, and profile records.
- Keep security/audit logs free of raw health text.
- Add audit review and retention policy before production use.

## Future Integration Path

1. Add an auth provider adapter that validates tokens or sessions.
2. Populate `CurrentUserContext.verified_subject_id` from the verified subject.
3. Map verified subjects to Matritto user records server-side.
4. Remove route-level trust in request-body/query `user_id` for protected resources.
5. Add integration tests for missing token, invalid token, expired token, cross-user access, and authorized access.
6. Add audit-log retention and access-control policy.

## Logging Rules

Sensitive logs must not include:

- Raw symptom text.
- Raw Timeline concern text.
- Raw chat messages.
- Raw Visit Prep notes.
- Medication or condition details.
- Email addresses, phone numbers, or long identifiers.

Allowed audit metadata:

- Event type.
- Actor user ID or future verified subject ID.
- Resource ID.
- Changed field names.
- Redaction status.
- Timestamp.
- Safe request source.

## Current Limitations

- No production authentication exists.
- No token validation exists.
- No role-based access control exists.
- No production audit retention policy exists.
- SQLite local persistence is not a production security boundary.
