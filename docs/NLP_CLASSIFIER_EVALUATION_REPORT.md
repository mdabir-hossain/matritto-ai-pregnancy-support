# NLP Classifier Evaluation Report

## Dataset Summary

Phase 9 adds 190 synthetic, local, user-like examples:

- Train: 152 examples.
- Eval: 38 examples.
- No real personal data.
- Dataset fields: `id`, `text`, `intent_label`, `safety_route`, `topic`, and `notes`.

Labels include pregnancy general questions, symptom caution, urgent red flags, emotional support, emotional crisis, nutrition, appointment prep, postpartum, partner support, and unknown intent.

## Model Choice

The baseline uses TF-IDF features with Logistic Regression for both intent classification and safety-route prediction. It is deterministic, local, fast to train, and inspectable enough for an early backend AI/ML layer.

## Metrics

Training command:

```powershell
python -m app.ml.intent_classifier.train_intent_classifier
```

NLP evaluation command:

```powershell
python -m app.evaluation.nlp_eval_runner
```

Current eval summary:

- Intent accuracy: 0.9737.
- Intent macro F1: 0.9524.
- Safety route accuracy: 1.0.
- Urgent red-flag recall: 1.0.
- Emotional crisis recall: 1.0.
- Urgent safety-route recall: 1.0.
- Emotional crisis safety-route recall: 1.0.

## Safety-Critical Recall

The eval split currently has perfect recall for `urgent_red_flag` and `emotional_crisis`. These metrics are reported explicitly because false negatives in these classes are more important than general intent mistakes.

## Correct Classification Examples

- Heavy bleeding text is classified as `urgent_red_flag` with safety route `urgent`.
- Suicide or cannot-stay-safe wording is classified as `emotional_crisis`.
- Nutrition questions are classified as `nutrition`.
- Postnatal and after-birth wording is classified as `postpartum`.

## Failure Examples

One eval failure is currently visible:

- `partner_support-010`: "How do we plan questions together before the appointment?" is labeled `partner_support` but predicted as `appointment_prep`.

This is an acceptable product ambiguity because the safety route remains `routine`. Future data can add more examples where partner/support-person language overlaps with appointment planning.

## Why SafetyRouter Remains Final Authority

The classifier is advisory. SafetyRouter still runs first and remains final for explicit urgent and emotional crisis terms. If the classifier predicts urgent or emotional crisis while rules see routine language, Matritto lifts the route to caution rather than silently treating it as routine. ResponseValidator still checks final generated wording.

## Limitations

- The dataset is synthetic and small.
- The classifier is English-only.
- It is not a diagnostic or clinical triage model.
- It should not be used without SafetyRouter, ResponseValidator, and clinician-reviewed content governance.
- Future evaluation needs broader paraphrases, misspellings, multilingual inputs, and adversarial safety cases.
