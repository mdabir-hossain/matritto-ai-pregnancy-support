---
name: matritto-privacy
description: Use when changing Matritto persistence, consent, export/delete workflows, analytics, logging, redaction, or data models.
---

# Matritto Privacy Skill

Before changing privacy behavior, read:

- `AGENTS.md`
- `docs/PRIVACY_FIRST_ARCHITECTURE.md`
- `docs/DATA_MODEL.md`
- `docs/API_SPEC.md`

Rules:

- No raw health text in analytics.
- Use redacted fields for sensitive free text.
- Preserve consent/export/delete boundaries.
- Do not commit `.env`, `matritto.db`, raw exports, logs, or real user data.
- Add privacy tests for data workflow changes.
