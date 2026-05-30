---
name: matritto-web-prototype
description: Use when building or modifying the Matritto lightweight web prototype, user-facing flows, source label UI, safety notices, or frontend API client.
---

# Matritto Web Prototype Skill

Before changing the web prototype, read:

- `AGENTS.md`
- `docs/FIRST_CLIENT_DECISION.md`
- `docs/API_SPEC.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`
- `docs/WEB_PROTOTYPE_PLAN.md` if it exists.

Rules:

- Do not add external LLMs.
- Do not make medical claims.
- Show educational-support disclaimer.
- Show urgent/emergency support language where appropriate.
- Do not store sensitive text in localStorage.
- Display source labels without raw chunk text.
- Keep UI mature, accessible, and uncluttered.
