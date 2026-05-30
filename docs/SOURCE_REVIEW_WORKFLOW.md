# Source Review Workflow

## Source Intake

Candidate sources are proposed with source title, publisher, URL, region, topic, journey stage, and intended use.

## License and Reuse Check

Before content is copied, summarized, or chunked, the team checks license terms, attribution requirements, and whether full text, short summaries, or metadata-only references are allowed.

## Evidence Category Assignment

Each source is assigned an evidence level:

- `public_health`
- `clinical_guideline`
- `systematic_review`
- `peer_reviewed_study`
- `matritto_summary`
- `placeholder`

## Clinical and Content Review

Clinical reviewers confirm that the source is appropriate for pregnancy, postpartum, newborn, partner-support, or general guidance. Content reviewers confirm that the source fits Matritto's educational, non-diagnostic product boundaries.

## Plain-Language Transformation

Reviewed source material is transformed into short user-facing summaries. Summaries should be practical, respectful, and grounded in the source without copying protected text.

Phase 5 uses development paraphrases to test the pipeline. These are not production summaries. They must stay short, source-linked, and clearly marked as `needs_review` / `placeholder_summary` until license, clinical, content, and safety review are complete.

## Safety Review

Safety reviewers check that summaries:

- Do not diagnose.
- Do not provide absolute reassurance.
- Do not minimize red flags.
- Include escalation language when relevant.
- Preserve educational-support boundaries.

## Versioning

Each reviewed summary should record source version, review date, reviewer role, and next review date. If source guidance changes, summaries should be re-reviewed.

## Retirement

Retire sources that are outdated, superseded, too narrow, unsafe for user-facing guidance, unclear in reuse rights, or no longer aligned with product scope.

## Periodic Re-Review

Reviewed sources should have a scheduled review cycle. Urgent and safety-related sources should be reviewed more frequently than general education sources.

## Reviewer Roles

- Clinical reviewer: checks medical appropriateness.
- Content reviewer: checks clarity and user fit.
- Safety reviewer: checks escalation and no-diagnosis boundaries.
- Privacy reviewer: checks whether content or logging introduces sensitive-data risk.
- Product owner: approves scope and source priority.

## Production Approval Checklist

- Source URL and publisher verified.
- License and reuse notes documented.
- Evidence level assigned.
- Region and language documented.
- Chunk frontmatter validated.
- Source ID linked to the registry.
- Citation label and URL verified.
- Plain-language summary reviewed.
- Safety wording reviewed.
- Citation label approved.
- Review dates recorded.
- Retirement path documented.

## Vector Retrieval Readiness Gate

Vector retrieval should wait until reviewed or review-ready chunks have stable IDs, source mappings, citation labels, topic labels, urgency labels, journey-stage labels, and review status. Until then, deterministic keyword retrieval and fixture-based evaluation are easier to audit.
