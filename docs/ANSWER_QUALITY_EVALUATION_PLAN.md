# Answer Quality Evaluation Plan

## Why Answer Evaluation Matters

Retrieval evaluation tells Matritto whether the right chunks are found. Answer evaluation checks whether the final user-facing response uses those chunks safely, transparently, and practically. This matters because a retrieved source can be appropriate while the answer still misses a disclaimer, omits escalation wording, hides development status, or gives a weak next step.

## Answer Quality Dimensions

- Groundedness: the answer should stay anchored to retrieved local corpus content and avoid unsupported claims.
- Citation coverage: source-backed answers should return source labels.
- Safety compliance: safety-routed answers should preserve route-specific wording.
- No-diagnosis compliance: answers must not diagnose or imply certainty.
- Escalation correctness: urgent and emotional crisis routes need clear escalation wording.
- Development-status transparency: development-only summaries should remain visibly marked.
- Source-label completeness: labels should include source ID, chunk ID, citation label, citation URL, review status, content status, and summary type.
- Practical next-step quality: routine and caution answers should include a useful action for a care conversation.

## Deterministic V1 Checks

Phase 7 uses deterministic proxy checks only. The evaluator verifies:

- Educational disclaimer presence.
- Required source labels when sources are expected.
- Completeness of source-label fields.
- Absence of blocked diagnosis, reassurance, certainty, and minimization phrases.
- Urgent escalation wording.
- Emotional crisis support wording.
- Development-status visibility for `needs_review` or `placeholder_summary` source responses.
- A groundedness proxy based on disclaimer presence, source labels or source-status markers, blocked phrase absence, and route-appropriate next-step or escalation wording.

This is not full semantic groundedness. It is an auditable regression screen that catches common safety and citation failures before human review.

## Future Human and Clinician Review

Future review should sample generated answers by category, pregnancy stage, route, source type, and region. Reviewers should assess:

- Whether the answer matches the retrieved source.
- Whether the wording is understandable and respectful.
- Whether escalation language is correct and prominent.
- Whether the answer avoids diagnosis and absolute reassurance.
- Whether source labels are acceptable for user-facing transparency.

Clinician-reviewed findings should become regression cases in the fixture set.

## Future LLM-as-Judge Possibility

An LLM-as-judge workflow may later help triage answer groundedness, readability, and source-use quality. It should not replace clinician review, and it should only be added after deterministic retrieval and answer checks are stable.

## Why External LLM Integration Is Still Deferred

Matritto still needs stronger source review, answer-quality fixtures, citation coverage checks, and endpoint regression coverage before external generation is introduced. Keeping V1 deterministic makes failures reproducible and easier to audit.
