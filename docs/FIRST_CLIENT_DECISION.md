# First Client Decision

## Option 1: Android App First

Pros:
- Strong fit for mobile daily check-ins, reminders, and appointment preparation.
- Useful if the first target users are primarily mobile-first.
- Can later support local-first sensitive storage patterns.

Cons:
- Slower iteration than a web prototype.
- Requires mobile UI, release, device testing, and notification decisions before product flow is validated.
- Adds platform complexity before the backend behavior is fully proven.

Engineering effort: High.

Portfolio value: High for mobile craft, but delayed if core flows still change.

User testing value: Strong once flows are stable; weaker for rapid early iteration.

Recommended path: Defer until onboarding, daily guidance, Ask Matritto, symptom explanation, and visit prep flows are validated.

## Option 2: Web App First

Pros:
- Fastest visible client for testing end-to-end product flows.
- Works well with the existing FastAPI backend and local deterministic behavior.
- Easier to demo in GitHub, interviews, and user research sessions.

Cons:
- Less native for daily mobile pregnancy use.
- Local notifications and offline-first patterns would need later platform work.
- Requires careful privacy copy and session handling before broader testing.

Engineering effort: Medium.

Portfolio value: High because it makes the backend experience visible quickly.

User testing value: High for validating flow, wording, information architecture, and safety boundaries.

Recommended path: Build next as the first visible prototype after Phase 8.

## Option 3: API-Only Demo First

Pros:
- Already available through FastAPI docs and deterministic tests.
- Best for proving backend correctness, privacy workflows, safety routing, and RAG evaluation.
- Lowest UI scope and lowest risk of premature product polish.

Cons:
- Hard for non-technical users to understand.
- Weak for testing onboarding, daily habit loops, trust, and emotional tone.
- Limited portfolio storytelling unless paired with clear docs and sample workflows.

Engineering effort: Low.

Portfolio value: Medium for backend depth; lower for product demonstration.

User testing value: Low outside technical reviewers.

Recommended path: Treat as the current demo baseline, not the next product milestone.

## Clear Recommendation

Keep the API-only demo and Swagger workflow as the current backend proof. The next best visible client is a lightweight web dashboard or prototype because it can validate onboarding, daily guidance, Ask Matritto, symptom education, and visit prep quickly without mobile release overhead. Android should follow after the product flow is validated, unless a mobile-first strategy becomes a hard requirement.
