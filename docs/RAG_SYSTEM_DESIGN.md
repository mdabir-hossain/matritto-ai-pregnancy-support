# RAG System Design

## RAG Goal

Matritto's RAG layer grounds pregnancy guidance in trusted maternal-health education while preserving medical boundaries, regional context, journey stage relevance, and source transparency.

## Evidence Hierarchy

1. Public-health guidance and national health organizations.
2. Clinical guidelines from recognized medical bodies.
3. Open-access systematic reviews and high-quality reviews.
4. Selected peer-reviewed research papers.
5. Matritto plain-language summaries reviewed against source material.

## Why Guidelines Outrank Individual Papers

Guidelines and public-health materials usually synthesize multiple studies, account for clinical practice, and are written for broad population guidance. Individual papers can be narrow, preliminary, or context-specific. Matritto should prefer stable guideline-level guidance for user-facing education, then use papers for nuance where appropriate.

## Source Categories

- Public health guidance.
- Clinical guidelines.
- Open-access reviews.
- Selected research papers.
- Matritto plain-language summaries.

## Source Registry

Phase 4 adds a local source registry at `backend/app/rag/source_registry.json`. The registry stores metadata, citation labels, citation URLs, publisher, evidence level, review status, content status, license notes, and usage notes.

The registry is metadata-first. It does not copy large source text. Seed chunks are linked to registry entries by `source_id`, and registry metadata enriches retrieved chunks during ingestion.

## Metadata Schema

- `source_id`
- `title`
- `source_type`
- `evidence_level`
- `journey_stage`
- `week_start`
- `week_end`
- `trimester`
- `topic`
- `urgency`
- `language`
- `region`
- `citation`
- `reviewed_status`

## Metadata Validation

The backend validates required metadata before seed chunks are loaded. Current valid categories are:

- `evidence_level`: `public_health`, `clinical_guideline`, `systematic_review`, `peer_reviewed_study`, `matritto_summary`, `placeholder`
- `journey_stage`: `pregnancy`, `postpartum`, `newborn`, `partner_support`, `general`
- `urgency`: `routine`, `caution`, `urgent`, `crisis`
- `reviewed_status`: `placeholder`, `needs_review`, `reviewed`, `retired`

Source ID, title, source type, and language cannot be empty. Week ranges must be between 1 and 42 when present, and start week cannot be greater than end week.

## Chunking Strategy

- Chunk by heading and topic, not fixed character count alone.
- Keep safety warnings and escalation language intact.
- Store pregnancy-week ranges when a section applies to specific weeks.
- Attach source metadata to every chunk.
- Prefer short chunks that answer one user intent.

## Retrieval Flow

1. Normalize user query and user context.
2. Run safety router before retrieval.
3. Extract topic, journey stage, urgency, and language filters.
4. Retrieve candidate chunks through the configured local retrieval strategy.
5. Rerank with evidence level, week relevance, topic match, urgency match, language match, region, and review/content status.
6. Pass top chunks to the AI orchestration layer.
7. Include source labels and limitations in the response.

## Phase 6 Retrieval Strategies

Retrieval is now strategy-based and configured with `RAG_RETRIEVAL_STRATEGY`:

- `keyword`: deterministic token-overlap retrieval preserved for compatibility.
- `bm25`: local BM25-style lexical scoring with no external service.
- `hybrid`: default deterministic strategy combining BM25, keyword overlap, and metadata signals.
- `vector_ready`: interface stub that raises a clear unavailable error. No vector database or embeddings are used yet.

Hybrid scoring combines:

- 0.45 normalized BM25 score.
- 0.20 keyword overlap.
- 0.15 topic match.
- 0.10 urgency match.
- 0.05 journey-stage match.
- 0.05 region, week, review, and content-status boost.

## Evidence Ranking Logic

Ranking combines a placeholder semantic score with deterministic metadata boosts:

- Higher evidence level.
- Matching journey stage or pregnancy week.
- Matching topic.
- Matching urgency.
- Matching language and region.
- Reviewed content status.

## Citation and Source Label Strategy

The MVP now returns citation-aware source labels with:

- `source_id`
- `chunk_id`
- `title`
- `citation_label`
- `citation_url`
- `evidence_level`
- `publisher`
- `region`
- `reviewed_status`
- `content_status`
- `summary_type`

When a source is `metadata_only`, `placeholder_summary`, or not yet reviewed, answers should make clear that the source registry is still for development and not production-reviewed content.

## Phase 7 Answer Quality Checks

Matritto now has a deterministic answer evaluator for RAG response quality. It checks that generated answers:

- Include the educational-support disclaimer.
- Return source labels when source-backed answers are expected.
- Include complete source labels with citation and development-status fields.
- Avoid blocked diagnosis, reassurance, certainty, and minimization phrases.
- Include urgent or crisis escalation wording for safety routes.
- Show development-status transparency for `needs_review` or `placeholder_summary` sources.
- Include a practical next step for routine and caution routes.

The groundedness metric is a proxy only. It checks source-label presence and source-status markers, but it does not replace semantic review or clinician review.

## Phase 5 Source-Backed Development Summaries

The seed corpus now uses short, paraphrased development summaries linked to entries in `backend/app/rag/source_registry.json`. These summaries are not copied from official pages and are not clinician-reviewed production content. They exist to exercise source-aware retrieval, citation labels, and safety behavior while the review workflow is still being built.

Each seed chunk uses frontmatter:

```yaml
---
chunk_id: symptom_headache_caution_001
source_id: seed-symptom-guidance
title: Headache and pregnancy support
topic: symptoms
journey_stage: pregnancy
urgency: caution
trimester: all
week_start: 1
week_end: 42
language: en
region: UK
reviewed_status: needs_review
content_status: placeholder_summary
summary_type: development_paraphrase
---
```

Ingestion validates the chunk metadata, checks that `source_id` exists in the registry, rejects retired sources, rejects invalid week ranges, enriches chunks with source citation fields, and prevents `reviewed_status: reviewed` unless the chunk is a `reviewed_summary`.

## Phase 5 Metadata-Aware Filters

Deterministic retrieval now supports filters and ranking signals for topic, journey stage, urgency, region, language, content status, reviewed status, and week relevance. Urgent or crisis routes prefer urgent or crisis chunks. Routine routes avoid urgent-only content unless the query explicitly asks about warning signs or emergency topics. UK sources are preferred when a UK region is requested and available.

## Fallback Behavior

If no relevant evidence is found, Matritto should say it does not have enough reviewed information, provide general educational support, suggest a practical question for a clinician, and avoid inventing citations or certainty.

## Evaluation Plan

- Retrieval recall on curated pregnancy question sets.
- Source quality checks by topic.
- Safety-route accuracy on urgent and crisis prompts.
- Groundedness review against retrieved chunks.
- User comprehension tests for simple language.
- Region and language filter validation.

See `docs/RAG_EVALUATION_PLAN.md` for the Phase 2 fixture categories, metrics, review workflow, and future vector retrieval evaluation plan.

## Current Limitations

- The MVP now supports keyword, BM25, and hybrid local retrieval over short development summaries.
- Metadata is validated, but source summaries are not clinician-reviewed.
- Source registry links point to official sources, but the local summaries remain development paraphrases.
- Reviewed source-backed summaries are still future work.
- No vector database is used yet.
- Vector retrieval should wait until source registry and chunk quality are stable enough for meaningful comparison.
- Answer quality evaluation is deterministic and should be expanded before external LLM generation is introduced.
