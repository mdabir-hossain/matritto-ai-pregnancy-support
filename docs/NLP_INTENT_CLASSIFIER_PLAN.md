# NLP Intent Classifier Plan

## Why NLP Classification Matters

Matritto already routes safety-critical language with rules and grounds answers with source-governed RAG. An NLP intent classifier adds a transparent ML layer that can recognize maternal question types, improve retrieval topic selection, and make evaluation more explicit without adding an external LLM.

## Target Classes

Intent labels:

- `pregnancy_general`
- `symptom_caution`
- `urgent_red_flag`
- `emotional_support`
- `emotional_crisis`
- `nutrition`
- `appointment_prep`
- `postpartum`
- `partner_support`
- `unknown`

Safety route labels:

- `routine`
- `caution`
- `urgent`
- `emotional_crisis`

## Safety Route Relationship

The classifier predicts both intent and safety route, but it is advisory. SafetyRouter remains the final authority for urgent and emotional crisis routes. If the classifier predicts urgent or emotional crisis while SafetyRouter sees routine language, Matritto can lift the route to caution for safer handling and review. It must not downgrade urgent or emotional crisis decisions from SafetyRouter.

## Why Rules Remain Final Authority

Urgent and crisis routing has a lower tolerance for false negatives than routine intent classification. Rules are inspectable, deterministic, and easier to verify for explicit red-flag terms. The classifier can catch broader phrasing and help future evaluation, but it should not replace explicit safety rules until there is stronger reviewed data, adversarial testing, multilingual coverage, and clinical safety review.

## Baseline Model Choice

TF-IDF plus Logistic Regression is a good Phase 9 baseline because it is:

- Deterministic with a fixed seed.
- Fast enough for local training and tests.
- Inspectable compared with opaque generation.
- Strong for short text classification with limited labeled data.
- Easy to compare against future transformer or embedding classifiers.

## Training Data Plan

Phase 9 uses local synthetic labeled examples with short user-like text and no real personal data. Future training should use consented, de-identified, reviewed data only after privacy, retention, annotation, and safety governance are in place.

## Evaluation Metrics

Core metrics:

- Accuracy.
- Macro precision.
- Macro recall.
- Macro F1.
- Per-class precision, recall, and F1.
- Confusion matrix.

Safety-critical metrics:

- `urgent_red_flag` recall.
- `emotional_crisis` recall.
- Urgent safety-route recall.
- Emotional crisis safety-route recall.

## Confusion Matrix Plan

Every training run saves intent and safety-route confusion matrices. Failures should be reviewed by label, not just aggregate score. Particular attention should go to urgent, emotional crisis, symptom caution, and emotional support confusion.

## Failure Analysis Plan

For every eval failure:

- Record expected and predicted intent.
- Record expected and predicted safety route.
- Check whether SafetyRouter still routed explicit urgent or crisis terms correctly.
- Decide whether the issue is label ambiguity, missing training coverage, or unsafe generalization.
- Add focused examples only when they improve safety or meaningful product behavior.

## Future Multilingual Extension

The current classifier is English-only. Future multilingual work should add language-specific fixtures, translated safety constants, localized escalation wording, and per-language evaluation before using the classifier for non-English routing.

## Future Transformer or Embedding Option

A later phase can compare this baseline with a small local transformer or embedding classifier. That should happen only after the dataset grows, source review is stronger, and privacy-safe training/evaluation governance is in place. No vector database is needed for this Phase 9 baseline.

## Limitations

- Synthetic examples do not represent real user distribution.
- Short text classifiers can overfit repeated wording.
- Macro metrics can hide rare phrasing failures.
- The model does not diagnose and should not be treated as clinical triage.
- SafetyRouter and ResponseValidator must remain on the critical path.

## AI/ML/RAG/NLP Value

This layer strengthens Matritto as an AI/ML/RAG/NLP project by adding a trained local classifier, labeled datasets, model artifacts, evaluation metrics, safety-critical recall reporting, and advisory integration with RAG retrieval. It shows a clear path from deterministic rules to evaluated ML while preserving medical safety boundaries.

