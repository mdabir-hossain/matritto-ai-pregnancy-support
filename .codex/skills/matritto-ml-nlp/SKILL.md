---
name: matritto-ml-nlp
description: Use when changing Matritto ML personalization, NLP intent classification, classifier datasets, model training, NLP evaluation, or recommendation logic.
---

# Matritto ML/NLP Skill

Before changing ML/NLP behavior, read:

- `AGENTS.md`
- `docs/ML_PERSONALIZATION_PLAN.md`
- `docs/NLP_INTENT_CLASSIFIER_PLAN.md`
- `docs/NLP_CLASSIFIER_EVALUATION_REPORT.md`
- `docs/SAFETY_AND_MEDICAL_BOUNDARIES.md`

Rules:

- NLP classifier is advisory only.
- SafetyRouter remains final authority for explicit urgent and emotional crisis terms.
- Do not use real personal data in datasets.
- Report urgent red-flag recall and emotional crisis recall.
- Run NLP eval after classifier changes.
