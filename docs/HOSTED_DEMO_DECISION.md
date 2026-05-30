# Hosted Demo Decision

## Decision

Matritto should not be hosted publicly as an unrestricted app right now.

The current recommended path is:

- keep the Docker local demo as the primary review path
- use README, case study, demo script, and screenshots for recruiter review
- consider a restricted fictional-data-only hosted demo later

## Why Public Hosting Is Risky

Matritto handles maternal-health style scenarios. If a public demo accepts free-form pregnancy symptoms, users may enter real urgent concerns, personal details, contact information, or health histories.

That creates risks the prototype is not ready to carry:

- users may misunderstand the app as clinical guidance
- real urgent symptoms may be entered without production triage operations
- raw health text could reach cloud logs if logging is misconfigured
- local prototype `user_id` scoping is not real authentication
- content is not clinician-reviewed production material
- retention, deletion, export, and audit governance are still prototype-level

## Safe Demo Mode Requirements

A later hosted demo should require:

- fictional-data-only positioning
- visible educational-support disclaimer
- locked or strongly constrained demo prompts
- no real names, contact details, addresses, or identifiers
- no raw request/response health text in logs
- no raw RAG chunks in the frontend
- password protection, invite-only access, or a private route
- rate limiting and basic abuse controls
- automatic reset or disabled persistence
- clear "not for real symptoms" copy
- manual deployment approval

## Access Recommendation

A hosted demo should be protected rather than broadly public. A password, invite-only route, or private reviewer link lowers the chance that someone uses the prototype with real pregnancy concerns.

## Input Recommendation

For a portfolio demo, input should be locked to fictional examples or constrained to clearly marked demo scenarios. The anchor scenario remains:

```text
My baby is moving less today. What should I do?
```

The demo should preserve the fictional 28-week UK profile and should not encourage public users to enter real health data.

## Persistence Recommendation

Hosted demo persistence should be disabled, reset frequently, or limited to short-lived demo data.

Timeline and Visit Prep should either:

- use in-memory/session-scoped demo storage
- clear automatically on a schedule
- or reset on each deployment

Production-like persistence should wait for verified identity, access controls, retention policy, deletion governance, and audit review.

## Required Disclaimers

Hosted demo surfaces should state:

- Matritto provides educational support only and does not replace medical advice.
- Matritto is not a doctor, diagnosis tool, clinical triage system, or medical device.
- For urgent symptoms, users should contact their doctor, midwife, maternity unit, emergency services, or local urgent care pathway.
- The hosted demo uses fictional data and should not be used for real pregnancy concerns.

## Logging Rules

Logs must avoid:

- raw symptom text
- raw Timeline concerns
- raw chat messages
- raw Visit Prep notes
- medication names or condition details from user text
- contact details or identifiers
- raw RAG chunks

Allowed logs should be operational and metadata-only, such as route name, status code, request ID, redaction status, and safe event type.

## Data Never To Collect In A Hosted Demo

- real names
- contact details
- addresses or precise location
- real pregnancy records
- real symptom diaries
- medical history
- medication details
- uploads, exports, or raw logs
- identifiers beyond short-lived demo session IDs

## Final Recommendation

Public unrestricted hosting is not recommended yet.

A restricted fictional-data-only demo can be considered later if access, logging, persistence, and safety copy are tightened. For now, Docker local demo plus screenshots, case study, and demo script is the safer portfolio path.
