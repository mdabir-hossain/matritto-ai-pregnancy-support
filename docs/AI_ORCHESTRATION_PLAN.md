# AI Orchestration Plan

## Ask Matritto Assistant

Ask Matritto is the conversational support layer. It turns retrieved educational evidence and user context into simple, respectful guidance with practical next steps.

## Daily Guidance Generation

Daily guidance combines pregnancy stage, recent check-in signals, retrieved education, and one useful action for the day.

## Symptom Education Flow

1. Run safety router.
2. If urgent or emotional crisis, return urgent guidance.
3. Retrieve symptom education.
4. Explain possible general context without diagnosis.
5. Suggest what to monitor and what to ask a clinician.

## Visit Prep Generation

Visit prep turns symptoms, questions, pregnancy week, and visit type into:

- What to mention.
- Questions to ask.
- Preparation reminders.

## Weekly Summary Generation

Weekly summary explains symptom patterns, mood and energy trends, completed actions, and next week's suggested focus.

## Response Templates

Responses should include:

- Educational support disclaimer.
- Direct answer in plain language.
- Relevant evidence labels.
- Suggested next step.
- Escalation wording when needed.

## User Context Builder

The context builder assembles pregnancy week, trimester, symptoms, mood, energy, sleep, recent actions, visit type, language, and region.

## RAG Integration

The orchestrator receives top-ranked retrieved chunks and uses their labels in the answer. Production LLM calls should be constrained to retrieved evidence and response templates.

## Safety Router Integration

The safety router runs before generation. Urgent and emotional crisis routes override normal RAG answer generation.

## Response Validator

The ResponseValidator is the final safety gate after template generation. It checks every generated answer for:

- Missing educational-support disclaimer.
- Diagnosis language.
- Absolute reassurance.
- Unsupported certainty.
- Unsafe minimization.
- Missing urgent or emotional crisis escalation wording.

If validation fails, the orchestrator returns a safe fallback response while preserving source labels where available.

## Validation Flow

1. Safety router classifies the user message.
2. Urgent and emotional crisis routes bypass routine generation.
3. Routine and caution routes retrieve evidence and compose a template answer.
4. ResponseValidator checks the answer.
5. Invalid answers are replaced with route-appropriate fallback wording.

## No-Diagnosis Policy

Matritto may educate and help prepare questions. It must not diagnose, replace professional medical advice, or say that symptoms are safe.

## Current Limitations

- Template responses are deterministic and intentionally simple.
- Response validation is phrase-based and should be expanded with reviewed test cases.
- No external LLM provider is connected yet.
