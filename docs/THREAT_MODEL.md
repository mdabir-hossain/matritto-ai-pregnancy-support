# Threat Model

## Scope

This threat model covers the current local prototype and the future production direction for Matritto's pregnancy guidance, Timeline, Visit Prep, RAG source labels, and privacy-safe persistence.

## Protected Assets

- Pregnancy profile and stage.
- Symptom and concern text.
- Chat history.
- Timeline items.
- Visit Prep summaries.
- Consent records.
- Export and deletion requests.
- Source-label integrity.
- Safety routing and escalation behavior.

## Main Risks

### Cross-User Data Access

Risk: one user reads, edits, deletes, or includes another user's Timeline item.

Current control: prototype `user_id` scoping and ownership checks for Timeline edit/delete and timeline-fed Visit Prep.

Production requirement: verified identity and authorization checks on every protected route.

### Raw Sensitive Logging

Risk: logs or audit records expose raw reproductive-health text.

Current control: free text is stored redacted in persistence; Timeline edit/delete audit events store changed field names only.

Production requirement: structured logging filters, audit retention policy, and review for all log sinks.

### Unsafe Medical Output

Risk: generated guidance diagnoses, minimizes red flags, or removes urgent escalation.

Current control: SafetyRouter before retrieval/generation and ResponseValidator after answer generation.

Production requirement: clinician/content review, broader safety fixtures, and monitored regressions.

### Source Misrepresentation

Risk: development summaries are presented as reviewed clinical content.

Current control: source labels include review status and content status; docs state summaries are development paraphrases.

Production requirement: source review workflow, license review, and reviewed summaries before production use.

### Prompt or Input Abuse

Risk: user asks the system to ignore safety rules or expose internals.

Current control: deterministic local answer generation and rule-based safety routing.

Production requirement: prompt-injection tests, policy checks, and raw-source access controls before external LLM use.

## Out of Scope for Current Prototype

- Production identity provider integration.
- Role-based access control.
- Encryption configuration.
- Production audit retention.
- Admin access tooling.
- External LLM prompt-injection handling.

## Phase 15 Residual Risk

The prototype is suitable for demonstrating engineering architecture and safety thinking, not for real user deployment. Production use requires security, privacy, clinical, legal, accessibility, and content review.
