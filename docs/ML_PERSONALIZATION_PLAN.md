# ML Personalization Plan

## Maternal Journey Personalization Engine

The personalization engine recommends what to do next based on pregnancy stage, symptoms, check-ins, preferences, and engagement patterns. V1 is rule-based and transparent. V2 can introduce trained models once consented data and evaluation workflows exist.

## Next-Best-Action Recommender

V1 ranks practical actions such as preparing visit questions, reading symptom education, logging a follow-up check-in, reviewing warning signs, or planning nutrition basics.

## Content Ranking

Content ranking uses pregnancy week, trimester, symptoms, mood, energy, sleep, topic interest, source quality, and prior interactions.

## Question Suggestion

The system suggests appointment questions based on recent symptoms, current week, user concerns, and upcoming visit type.

## Disengagement and Churn Prediction

Future models can detect reduced check-ins, repeated abandoned flows, lower response usefulness ratings, and missed visit-prep prompts. The response should be supportive and privacy-aware, not manipulative.

## RAG Reranking

ML reranking can later improve retrieval ordering using user context and feedback, while the safety router remains rules-first.

## NLP Intent and Safety Classification

Phase 9 adds a deterministic NLP baseline for short user text:

- TF-IDF plus Logistic Regression intent classifier.
- TF-IDF plus Logistic Regression safety-route classifier.
- Local labeled train/eval datasets with no real personal data.
- Explicit reporting for urgent red-flag recall and emotional crisis recall.

The classifier is advisory. It can suggest intent/topic metadata for RAG retrieval and can lift routine handling to caution when model-only safety concern is detected. It does not replace SafetyRouter and cannot downgrade urgent or emotional crisis routes.

## Feature Store Plan

Features should be versioned and documented:

- Pregnancy week and trimester.
- Days since onboarding.
- Recent symptoms and severity.
- Mood, energy, and sleep trend.
- Completed recommendations.
- Visit proximity.
- Preferred content type.
- Safety route history.

## Event Logging Plan

Log minimal product events with separate analytics identifiers:

- Endpoint used.
- Recommendation shown.
- Recommendation accepted or dismissed.
- Content opened.
- Visit prep generated.
- Safety route triggered.

## Training Data Plan

Start with synthetic and rule-generated labels for offline testing. Move to consented, de-identified interaction data only after privacy review, retention policy, and evaluation governance are in place.

## Evaluation Metrics

- Recommendation acceptance rate.
- User usefulness rating.
- Repeat check-in rate.
- Safety false negative rate.
- Retrieval relevance.
- Diversity of recommended actions.
- Clinician-review pass rate for sensitive flows.

## Model Limitations

Models can encode bias, overfit engagement behavior, and recommend actions that are technically relevant but poorly timed. Pregnancy guidance must preserve safety constraints and clear uncertainty.

## V1 Rule-Based Baseline

V1 uses deterministic scoring and clear reasons for each recommendation.

## V2 Trained ML Models

V2 can add learning-to-rank for content, next-best-action prediction, transformer or embedding intent classification, and disengagement risk models after reviewed data pipelines exist.
