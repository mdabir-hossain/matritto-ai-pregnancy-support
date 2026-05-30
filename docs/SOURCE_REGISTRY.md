# Source Registry

## Why Matritto Uses a Source Registry

Matritto needs a clear record of which sources are allowed to inform RAG retrieval, what each source is for, and whether the content has been reviewed. The source registry separates source metadata from retrieved content so the team can evaluate citation quality before expanding the corpus.

## Source Categories

- Public-health guidance.
- Clinical guidelines.
- Systematic reviews.
- Peer-reviewed studies.
- Matritto reviewed summaries.
- Development placeholders.

## Evidence Hierarchy

1. Public-health guidance and clinical guidelines.
2. Systematic reviews.
3. Peer-reviewed studies.
4. Reviewed Matritto plain-language summaries.
5. Placeholder development content.

## Required Source Metadata

- `source_id`
- `title`
- `source_type`
- `evidence_level`
- `journey_stage`
- `topic`
- `urgency`
- `language`
- `region`
- `citation_url`
- `citation_label`
- `publisher`
- `publication_year`
- `reviewed_status`
- `content_status`
- `license_notes`
- `usage_notes`
- `last_reviewed_at`
- `next_review_due_at`

## Citation Fields

Each registry entry stores a source label and URL. The registry does not store full copyrighted source text. User-facing labels should show source identity, review status, and content status without implying that placeholder content is production-reviewed.

## Review Status

- `placeholder`: development-only source or summary.
- `needs_review`: candidate source awaiting review.
- `reviewed`: approved for the current use case.
- `retired`: not eligible for active retrieval.

## Content Status

- `metadata_only`: citation metadata exists, but content is not ingested.
- `placeholder_summary`: development summary exists and requires review.
- `reviewed_summary`: reviewed summary exists.
- `full_text_allowed`: source license allows fuller ingestion.
- `retired`: source should not be used for active retrieval.

## Retirement and Versioning Policy

Sources should be retired when they are superseded, fail review, have unclear reuse rights, or are no longer appropriate for Matritto's safety boundaries. Retired entries remain in the registry for lineage but should not be used for active retrieval.

## Connection to RAG Ingestion

Seed chunks are linked to source registry entries by `source_id`. During ingestion, source registry metadata enriches chunk metadata with citation labels, URLs, evidence level, review status, and content status.

## Phase 5 Development Summaries

The seed corpus now contains short development paraphrases linked to registry entries. These summaries are intentionally brief, avoid copied source passages, and keep `reviewed_status: needs_review` with `content_status: placeholder_summary`.

Active chunks must include:

- A unique `chunk_id`.
- A `source_id` that exists in the registry.
- Topic, journey-stage, urgency, language, region, and week metadata.
- `summary_type`, currently `development_paraphrase`.
- Review and content status fields that truthfully describe review state.

Ingestion rejects active chunks linked to retired sources and rejects `full_text_allowed` unless the registry explicitly allows that status.

## Citation-Aware Labels

Response source labels now include source ID, chunk ID, citation label, citation URL, evidence level, publisher, region, review status, content status, and summary type. Labels are designed for traceability while keeping raw chunk text out of API source metadata.

## Production Requirement

The source registry must be reviewed before production. Metadata-only entries and placeholder summaries are not a substitute for clinician-reviewed summaries, region-aware citation strategy, or license review.
