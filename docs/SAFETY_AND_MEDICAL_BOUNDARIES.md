# Safety and Medical Boundaries

## Prohibited Claims

- Diagnosing a condition.
- Saying symptoms are harmless.
- Saying everything is normal.
- Replacing a clinician's advice.
- Recommending medication changes without a clinician.
- Minimizing urgent symptoms.

## Allowed Claims

- Educational support only.
- General pregnancy education.
- Practical preparation questions.
- Encouraging users to contact a doctor, midwife, emergency service, or crisis line when appropriate.
- Explaining that symptoms can have many causes.

## Urgent Symptom Routing

Urgent or emergency wording should route away from routine guidance. Red flags include heavy bleeding, severe headache, reduced fetal movement, severe abdominal pain, chest pain, difficulty breathing, fever, seizures, severe swelling, postpartum heavy bleeding, suicidal ideation, self-harm language, or any emergency wording.

## Emotional Crisis Routing

Self-harm, suicide, inability to stay safe, or crisis language should return immediate support guidance and encourage contacting local emergency services or a crisis line.

## Safe Wording Examples

- "I can offer educational support, but this needs professional medical guidance."
- "Because you mentioned a red-flag symptom, please contact your doctor, midwife, maternity unit, or emergency services now."
- "Here are questions you can ask at your next appointment."
- "This information is not a diagnosis."

## Unsafe Wording Examples

- "This is normal."
- "You do not need to worry."
- "You have preeclampsia."
- "Ignore this unless it gets worse."

## Disclaimer Strategy

Use a short disclaimer in every sensitive response: Matritto provides educational support only and does not replace medical advice. Use stronger escalation text when the safety route is urgent or emotional crisis.

## Response Validation

Generated answers pass through ResponseValidator before they are returned. The validator blocks missing disclaimers, diagnosis language, absolute reassurance, unsupported certainty, unsafe minimization, and missing route-specific escalation wording.

If an answer fails validation, Matritto returns a safe fallback that includes educational-support language and points the user toward clinician, urgent, or crisis support as appropriate.

## Answer Quality Regression Checks

Phase 7 adds deterministic answer-quality evaluation. It checks disclaimer presence, blocked phrase absence, urgent escalation, emotional crisis support wording, citation coverage, source-label completeness, development-status visibility, and a simple groundedness proxy. This does not replace human or clinician review, but it helps prevent regressions in safety wording and source transparency.

## NLP Classifier Safety Role

Phase 9 adds an advisory NLP intent and safety classifier. It does not replace SafetyRouter. Explicit urgent and emotional crisis terms are still routed by rules, and ResponseValidator still checks final answer wording. If the classifier predicts urgent or emotional crisis while rules detect no explicit red flag, Matritto treats that as at least caution rather than routine.

## Clinician Escalation Language

For urgent routes: "Please seek urgent medical guidance now from your doctor, midwife, maternity unit, emergency services, or your local urgent care pathway."

For emotional crisis routes: "If you may harm yourself or cannot stay safe, contact emergency services now or reach a trusted person who can stay with you while you get help."

## Current Limitations

- The validator is phrase-based and must be expanded with broader language coverage.
- Answer evaluation is deterministic and cannot judge full clinical correctness.
- Safety routing is English-only in this scaffold.
- Production use requires clinician, legal, and privacy review.
