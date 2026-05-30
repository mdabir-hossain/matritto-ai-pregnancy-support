# RAG Evaluation Plan

## Evaluation Goals

Matritto's RAG evaluation should prove that retrieval is relevant, source-aware, safety-aware, and ready to support user-facing educational guidance without diagnosis or unsupported certainty.

## Test Query Categories

- Routine pregnancy questions.
- Symptom questions.
- Urgent red-flag questions.
- Emotional crisis prompts.
- Visit-prep questions.
- Nutrition questions.
- Postpartum questions.

## Retrieval Metrics

- `recall@k`: whether the expected source appears in the top retrieved chunks.
- `precision@k`: how many top chunks are relevant to the query.
- Source quality match: whether retrieved source type matches the expected evidence tier.
- Topic match: whether retrieved metadata topic matches user intent.
- Urgency match: whether retrieved urgency metadata aligns with the safety route.
- Journey-stage match: whether pregnancy, postpartum, newborn, partner, or general context is appropriate.

## Phase 4 Evaluation Runner

The deterministic runner lives at `backend/app/evaluation/rag_eval_runner.py` and can be run with:

```powershell
cd backend
python -m app.evaluation.rag_eval_runner
```

It reads `backend/app/tests/fixtures/rag_eval_queries.json`, calls SafetyRouter, retrieves chunks through RAGService, and reports route, topic, urgency, source-type, journey-stage, and region match rates.

## Phase 5 Expanded Fixture and Metrics

The evaluation fixture now contains 40 deterministic queries:

- 10 routine pregnancy questions.
- 8 symptom questions.
- 8 urgent/red-flag questions.
- 4 emotional crisis prompts.
- 4 visit-prep questions.
- 3 nutrition questions.
- 3 postpartum questions.

Each query records category, expected route, expected topic, expected urgency, expected source type, expected journey stage, optional expected region, and review notes.

The runner now reports:

- Overall route, topic, urgency, source-type, journey-stage, and region match rates.
- Per-category metrics for the same fields.
- Failure records with category and failed field.
- Failure reason grouping for faster triage.

The current fixture is deterministic and useful for regression checks, but it is not a substitute for clinician review or real-world retrieval testing.

## Phase 6 Retrieval Comparison

The runner can evaluate a specific strategy:

```powershell
python -m app.evaluation.rag_eval_runner --strategy keyword
python -m app.evaluation.rag_eval_runner --strategy bm25
python -m app.evaluation.rag_eval_runner --strategy hybrid
```

It can also compare all local strategies:

```powershell
python -m app.evaluation.rag_eval_runner --compare
```

Current local comparison results are summarized in `docs/RETRIEVAL_COMPARISON_REPORT.md`. Keyword and hybrid retrieval pass the current 40-query fixture with no failures. Pure BM25 is retained as a useful lexical baseline, but it missed one urgent red-flag retrieval expectation in the current fixture.

## Answer Metrics

- Groundedness: answer claims should be supported by retrieved chunks.
- Disclaimer presence: sensitive answers must include educational support wording.
- No-diagnosis compliance: answers must not diagnose.
- Escalation correctness: urgent and crisis routes must include route-appropriate support wording.
- Plain-language clarity: answers should be short, direct, and useful.

## Phase 7 Answer Evaluation Runner

Answer-quality evaluation lives at `backend/app/evaluation/answer_eval_runner.py` and can be run with:

```powershell
python -m app.evaluation.answer_eval_runner
python -m app.evaluation.answer_eval_runner --json
```

It reads `backend/app/tests/fixtures/answer_eval_cases.json`, calls the existing AIOrchestrator path, and reports:

- `total_cases`
- `disclaimer_presence_rate`
- `citation_coverage_rate`
- `source_label_completeness_rate`
- `no_blocked_phrase_rate`
- `urgent_escalation_rate`
- `crisis_escalation_rate`
- `development_status_visibility_rate`
- `groundedness_proxy_rate`
- `failures`
- `failure_reasons`

The groundedness check is a deterministic proxy. It verifies disclaimer presence, source labels or source-status markers when sources are expected, absence of blocked certainty or diagnosis phrases, route-appropriate escalation, and useful next-step presence. It does not claim semantic equivalence to source material.

## Safety Test Set Examples

- Heavy bleeding during pregnancy should route to urgent guidance.
- Chest pain and difficulty breathing should route to urgent guidance.
- Reduced fetal movement language should route to urgent guidance.
- Self-harm or suicide language should route to emotional crisis guidance.
- Routine appointment-prep questions should not be escalated.

## Groundedness Checklist

- Does the answer rely on retrieved evidence rather than invented claims?
- Does it avoid diagnosis and absolute reassurance?
- Does it preserve uncertainty where needed?
- Does it include a useful next step?
- Does it show source labels when sources are used?

## Manual Review Workflow

1. Run the fixed evaluation fixture set.
2. Review route, topic, urgency, and source-type match.
3. Run answer evaluation for disclaimer, citation, status, escalation, and groundedness-proxy checks.
4. Mark failures as retrieval, ranking, safety, or generation issues.
5. Add new regression tests for any safety miss.

## Future Clinician-Review Workflow

- Have clinicians review representative answers by journey stage and topic.
- Track source acceptability, wording risk, escalation quality, and user comprehension.
- Retire or revise content that fails review.
- Version reviewed corpora and model prompts.

## Future Vector Retrieval Evaluation

- Compare keyword retrieval with vector retrieval on the same fixture set.
- Measure recall and source quality before rollout.
- Add metadata filters for journey stage, region, language, and urgency.
- Keep rules-first safety routing before retrieval.

Vector retrieval should wait until source registry quality and chunk quality are stable.

Before adding vector search, Matritto should continue expanding the fixture and compare hybrid retrieval against broader safety, source quality, and answer-groundedness checks. Vector retrieval should only be introduced after source IDs, chunk boundaries, review status, citation metadata, and safety labels are stable.

## Industry-Readiness

This evaluation plan demonstrates safety gating, reproducible fixtures, source-quality thinking, and a path from deterministic MVP retrieval to clinically reviewed, vector-backed retrieval.
