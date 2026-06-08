import { useState } from 'react';
import type { ChatResponse, PregnancyContext, VisitPrepResponse } from '../api/matrittoClient';
import { askMatritto, explainSimply, prepareVisit, saveTimelineItem } from '../api/matrittoClient';
import { ANCHOR_DEMO_QUESTION } from '../demoDefaults';
import { ErrorMessage } from './ErrorMessage';
import { GuidedAnswerCard } from './GuidedAnswerCard';
import { LoadingState } from './LoadingState';
import { SafetyNotice } from './SafetyNotice';

type AskMatrittoPanelProps = {
  context: PregnancyContext;
  onAnswerReady: (answer: ChatResponse, question: string) => void;
  onTimelineSaved: () => void;
  onVisitPrepAdded: (visitPrepResult?: VisitPrepResponse) => void;
};

export function AskMatrittoPanel({ context, onAnswerReady, onTimelineSaved, onVisitPrepAdded }: AskMatrittoPanelProps) {
  const [message, setMessage] = useState(ANCHOR_DEMO_QUESTION);
  const [result, setResult] = useState<ChatResponse | null>(null);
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
        concern: message,
        risk_level: result.risk_level,
        generated_summary: result.key_message,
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
        concerns: [message, result.short_answer].filter(Boolean),
        questions: result.questions_to_ask.length ? result.questions_to_ask : result.sections.questions_for_doctor,
        pregnancy_week: parsePregnancyWeek(result.user_stage),
        risk_level: result.risk_level,
        source_answer_id: result.answer_id,
        what_mother_noticed: result.what_to_tell_care_team.length ? result.what_to_tell_care_team.join(' ') : message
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

  return (
    <section className="panel" aria-labelledby="ask-title">
      <div className="panel-heading">
        <p className="step-label">Step 3</p>
        <h2 id="ask-title">Ask Matritto</h2>
        <p>Run the anchor question or write your own concern in plain language. Urgent routes stay direct and care-focused.</p>
      </div>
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
          <GuidedAnswerCard
            result={result}
            simpleExplanation={simpleExplanation}
            actionMessage={actionMessage}
            actionLoading={actionLoading}
            onExplainSimply={handleExplainSimply}
            onSaveToTimeline={handleSaveToTimeline}
            onAddToVisitPrep={handleAddToVisitPrep}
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
