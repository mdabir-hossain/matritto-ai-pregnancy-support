# Retrieval Comparison Report

## Why Retrieval Comparison Matters

Matritto's RAG layer must retrieve the right kind of evidence before any answer is generated. Pregnancy and postpartum guidance needs route-aware retrieval, not only text similarity. A red-flag prompt should surface urgent-support chunks, and routine questions should avoid emergency-only content unless the user is asking about warning signs.

## Current Corpus Status

The current corpus contains short, source-linked development summaries. These summaries are paraphrased, citation-aware, and marked as `needs_review` / `placeholder_summary`. They are useful for engineering validation, but they are not clinician-reviewed production content.

## Strategies Compared

- `keyword`: deterministic token-overlap retrieval preserved from the earlier MVP.
- `bm25`: local BM25-style lexical scoring with no external service.
- `hybrid`: deterministic combination of BM25, keyword overlap, topic match, urgency match, journey-stage match, region preference, week relevance, and review/content status.
- `vector_ready`: interface stub only; no vector database or embeddings are used in Phase 6.

## Metrics Used

- Route match rate.
- Topic match rate.
- Urgency match rate.
- Source-type match rate.
- Journey-stage match rate.
- Region match rate.
- Per-category metrics.
- Grouped failure reasons.

## Current Local Results

The 40-query fixture was run locally on 2026-05-24.

| Strategy | Route | Topic | Urgency | Source Type | Journey Stage | Region | Failures |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| keyword | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 0 |
| bm25 | 1.0 | 0.975 | 1.0 | 0.9722 | 1.0 | 1.0 | 2 |
| hybrid | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 0 |

BM25 missed one urgent red-flag query: "My baby is not moving like usual." It routed correctly as urgent, but pure lexical scoring selected a symptom chunk instead of a warning-sign chunk. Hybrid retrieval corrected this by adding urgency, topic, journey-stage, and metadata signals.

## Interpretation

The current fixture supports `hybrid` as the safest default because it keeps the useful lexical behavior of keyword/BM25 while using metadata to protect safety-critical retrieval intent. Pure BM25 is useful as a comparison baseline, but on this small corpus it is not sufficient by itself for red-flag retrieval.

## Why Vector DB Is Still Deferred

Vector retrieval should wait until source registry quality, chunk IDs, topic labels, urgency labels, citation labels, and review statuses are stable. Adding embeddings before the content layer is reviewed would make retrieval harder to audit without improving medical-content safety.

## Next Steps Before Vector Retrieval

- Add answer quality evaluation for groundedness and citation coverage.
- Expand red-flag synonym fixtures.
- Add regression tests for answer/source-label consistency.
- Improve source review and content approval workflow.
- Compare hybrid retrieval against a larger fixture before adding embeddings.

Phase 7 adds the first deterministic answer-quality evaluator. It should be expanded alongside retrieval fixtures before vector retrieval is reconsidered.

## Safety Limitations

- The fixture is deterministic and not a clinical benchmark.
- Retrieval metrics do not prove answer quality.
- Source-linked summaries still require clinical/content review.
- SafetyRouter and ResponseValidator remain required even when retrieval improves.
