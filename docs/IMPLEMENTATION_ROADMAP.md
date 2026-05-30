# Implementation Roadmap

## Phase 1: Backend MVP

- FastAPI scaffold.
- Schemas and route modules.
- Pregnancy stage service.
- Safety router.
- Seed corpus and mock RAG retrieval.
- Template AI orchestration.
- Rule-based recommendations.
- Tests for critical paths.

## Phase 2: Evidence Quality

- Replace placeholder corpus with reviewed trusted sources.
- Add citation URLs and review dates.
- Add metadata validation.
- Build retrieval evaluation set.

## Phase 3: Persistent Data

- Add database models and migrations.
- Add account and consent flows.
- Add export and delete workflows.
- Add redacted logging.

## Phase 4: Client Experience

- Build web or mobile client.
- Add onboarding, check-in, chat, daily brief, and visit prep screens.
- Add privacy UX and safety wording review.

## Phase 5: ML Upgrade

- Add feature store.
- Train content ranking and next-best-action models.
- Add offline and online evaluation.
- Preserve rules-first safety routing.
