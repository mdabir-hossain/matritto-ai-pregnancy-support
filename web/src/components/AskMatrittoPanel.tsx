import { useState } from 'react';
import type { ChatResponse, JourneyProfile, PregnancyContext, VisitPrepResponse } from '../api/matrittoClient';
import { askMatritto, explainSimply, prepareVisit, saveTimelineItem } from '../api/matrittoClient';
import { ANCHOR_DEMO_QUESTION } from '../demoDefaults';
import { ErrorMessage } from './ErrorMessage';
import { GuidedFollowUpLoop } from './GuidedFollowUpLoop';
import { GuidedAnswerCard } from './GuidedAnswerCard';
import { JourneyProfileCard } from './JourneyProfileCard';
import { LoadingState } from './LoadingState';
import { SafetyNotice } from './SafetyNotice';

type AskMatrittoPanelProps = {
  context: PregnancyContext;
  journeyProfile: JourneyProfile | null;
  fallbackProfile: {
    user_id: string;
    display_name?: string;
    due_date: string;
    language: string;
    region: string;
    journey_stage?: string;
  };
  onAnswerReady: (answer: ChatResponse, question: string) => void;
  onTimelineSaved: () => void;
  onVisitPrepAdded: (visitPrepResult?: VisitPrepResponse) => void;
};

export function AskMatrittoPanel({
  context,
  journeyProfile,
  fallbackProfile,
  onAnswerReady,
  onTimelineSaved,
  onVisitPrepAdded
}: AskMatrittoPanelProps) {
  const [message, setMessage] = useState(ANCHOR_DEMO_QUESTION);
  const [result, setResult] = useState<ChatResponse | null>(null);
  const [answerLabel, setAnswerLabel] = useState('Initial guidance');
  const [submittedQuestion, setSubmittedQuestion] = useState(ANCHOR_DEMO_QUESTION);
  const [followUpAnswers, setFollowUpAnswers] = useState<string[]>([]);
  const [followUpContext, setFollowUpContext] = useState('');
  const [simpleExplanation, setSimpleExplanation] = useState('');
  const [error, setError] = useState('');
  const [actionMessage, setActionMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const [actionLoading, setActionLoading] = useState('');

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    setActionMessage('');
    try {
      const response = await askMatritto({ ...context, message });
      setResult(response);
      setSubmittedQuestion(message);
      setAnswerLabel('Initial guidance');
      setFollowUpAnswers([]);
      setFollowUpContext('');
      setSimpleExplanation('');
      onAnswerReady(response, message);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not answer the question.');
    } finally {
      setLoading(false);
    }
  }

  async function handleSaveToTimeline() {
    if (!result) {
      return;
    }
    setActionLoading('timeline');
    setError('');
    setActionMessage('');
    try {
      await saveTimelineItem({
        user_id: context.user_id,
        stage: result.journey_stage ?? 'pregnancy',
        pregnancy_week: parsePregnancyWeek(result.user_stage),
        baby_age: result.baby_age_months !== null && result.baby_age_months !== undefined ? `${result.baby_age_months} months` : null,
        country: result.country,
        concern: submittedQuestion,
        risk_level: result.risk_level,
        generated_summary: withFollowUpSummary(result.key_message, followUpContext),
        source_answer_id: result.answer_id
      });
      setActionMessage('Saved to Timeline for later care conversations.');
      onTimelineSaved();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not save to Timeline.');
    } finally {
      setActionLoading('');
    }
  }

  async function handleAddToVisitPrep() {
    if (!result) {
      return;
    }
    setActionLoading('visit-prep');
    setError('');
    setActionMessage('');
    try {
      const visitPrepResult = await prepareVisit({
        ...context,
        visit_type: result.safety_route === 'urgent' ? 'urgent maternity guidance' : 'care-team conversation',
        symptoms: result.intent.includes('baby_movement') ? ['reduced baby movement'] : [],
        concerns: [submittedQuestion, result.short_answer].filter(Boolean),
        questions: result.questions_to_ask.length ? result.questions_to_ask : result.sections.questions_for_doctor,
        journey_stage: result.journey_stage ?? journeyProfile?.journey_stage ?? fallbackProfile.journey_stage ?? 'pregnancy',
        symptom_categories: result.symptom_categories ?? [],
        follow_up_context: followUpContext || null,
        context_summary: result.context_summary ?? null,
        practical_next_step: result.practical_next_step || result.suggested_next_step,
        what_to_tell_care_team: result.what_to_tell_care_team.length ? result.what_to_tell_care_team.join(' ') : submittedQuestion,
        pregnancy_week: result.pregnancy_week ?? journeyProfile?.pregnancy_week ?? parsePregnancyWeek(result.user_stage),
        risk_level: result.risk_level,
        source_answer_id: result.answer_id,
        what_mother_noticed: result.what_to_tell_care_team.length ? result.what_to_tell_care_team.join(' ') : submittedQuestion
      });
      setActionMessage('Visit Prep is ready with urgency, context, and care-team notes.');
      onVisitPrepAdded(visitPrepResult);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not add this to Visit Prep.');
    } finally {
      setActionLoading('');
    }
  }

  async function handleExplainSimply() {
    setActionLoading('simple');
    setError('');
    setActionMessage('');
    try {
      const response = await explainSimply({ ...context, message });
      setSimpleExplanation(response.simple_explanation);
      setActionMessage('Simple explanation ready. It keeps the same urgent safety route.');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not explain this simply.');
    } finally {
      setActionLoading('');
    }
  }

  async function handleSubmitFollowUp() {
    if (!result) {
      return;
    }
    const questions = followUpQuestions(result);
    const contextText = buildFollowUpContext(questions, followUpAnswers);
    if (!contextText) {
      setError('Add one follow-up answer or choose "I don\'t know".');
      return;
    }
    setActionLoading('follow-up');
    setError('');
    setActionMessage('');
    try {
      const combinedMessage = `${submittedQuestion}\n\nExtra context from follow-up answers:\n${contextText}\n\nPlease update guidance with this extra context.`;
      const response = await askMatritto({ ...context, message: combinedMessage });
      setResult(response);
      setFollowUpContext(`Follow-up answer: ${contextText}`);
      setAnswerLabel('Updated guidance with your extra context');
      setSimpleExplanation('');
      setActionMessage('Follow-up answer updated through the backend safety pipeline.');
      onAnswerReady(response, submittedQuestion);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not submit follow-up answers.');
    } finally {
      setActionLoading('');
    }
  }

  function handleFollowUpAnswerChange(index: number, value: string) {
    setFollowUpAnswers((current) => {
      const next = [...current];
      next[index] = value;
      return next;
    });
  }

  function handleFollowUpChip(value: string) {
    const questions = result ? followUpQuestions(result) : [];
    const firstEmpty = questions.findIndex((_, index) => !followUpAnswers[index]?.trim());
    handleFollowUpAnswerChange(firstEmpty >= 0 ? firstEmpty : 0, value);
  }

  return (
    <section className="panel" aria-labelledby="ask-title">
      <div className="panel-heading">
        <p className="step-label">Step 3</p>
        <h2 id="ask-title">Ask Matritto</h2>
        <p>Run the anchor question or write your own concern in plain language. Urgent routes stay direct and care-focused.</p>
      </div>
      <JourneyProfileCard profile={journeyProfile} fallback={fallbackProfile} />
      <form onSubmit={handleSubmit} aria-describedby="ask-helper">
        <label htmlFor="ask-message">
          Message
          <textarea
            id="ask-message"
            value={message}
            onChange={(event) => setMessage(event.target.value)}
            aria-describedby="ask-helper"
            required
          />
        </label>
        <p className="helper-text" id="ask-helper">
          Use your own words. If something changed, say what changed, when it started, and what worries you most.
        </p>
        <div className="form-action-row">
          <button type="submit" disabled={loading}>{loading ? 'Preparing guidance...' : 'Run anchor question'}</button>
          <button
            type="button"
            className="button-secondary"
            onClick={() => setMessage(ANCHOR_DEMO_QUESTION)}
            disabled={loading}
          >
            Restore demo wording
          </button>
        </div>
      </form>
      {loading ? <LoadingState message="Preparing structured educational guidance..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <>
          <p className="answer-flow-label" aria-live="polite">{answerLabel}</p>
          <GuidedAnswerCard
            result={result}
            simpleExplanation={simpleExplanation}
            actionMessage={actionMessage}
            actionLoading={actionLoading}
            onExplainSimply={handleExplainSimply}
            onSaveToTimeline={handleSaveToTimeline}
            onAddToVisitPrep={handleAddToVisitPrep}
            followUpSlot={
              <GuidedFollowUpLoop
                questions={followUpQuestions(result)}
                answers={followUpAnswers}
                loading={actionLoading === 'follow-up'}
                onAnswerChange={handleFollowUpAnswerChange}
                onChipSelect={handleFollowUpChip}
                onSubmit={handleSubmitFollowUp}
              />
            }
          />
          <SafetyNotice route={result.safety_route} />
        </>
      ) : null}
    </section>
  );
}

function parsePregnancyWeek(stage: string): number | null {
  const match = stage.match(/(\d+)/);
  return match ? Number(match[1]) : null;
}

function followUpQuestions(result: ChatResponse): string[] {
  const questions = result.clarification_questions?.length
    ? result.clarification_questions
    : result.follow_up_questions.length
      ? result.follow_up_questions
      : result.sections.follow_up_questions;
  return questions.slice(0, 3);
}

function buildFollowUpContext(questions: string[], answers: string[]): string {
  return questions
    .map((question, index) => {
      const answer = answers[index]?.trim();
      return answer ? `${question}: ${answer}` : '';
    })
    .filter(Boolean)
    .join(' | ');
}

function withFollowUpSummary(summary: string, followUpContext: string): string {
  return followUpContext ? `${summary} ${followUpContext}` : summary;
}
