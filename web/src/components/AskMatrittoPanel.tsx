import { useState } from 'react';
import type { ChatResponse, PregnancyContext } from '../api/matrittoClient';
import { askMatritto, explainSimply, prepareVisit, saveTimelineItem } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';
import { SafetyNotice } from './SafetyNotice';
import { SourceLabels } from './SourceLabels';
import { StatusBadge } from './StatusBadge';

type AskMatrittoPanelProps = {
  context: PregnancyContext;
  onTimelineSaved: () => void;
  onVisitPrepAdded: () => void;
};

export function AskMatrittoPanel({ context, onTimelineSaved, onVisitPrepAdded }: AskMatrittoPanelProps) {
  const [message, setMessage] = useState('My baby is moving less today. What should I do?');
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
      setResult(await askMatritto({ ...context, message }));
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
        stage: 'pregnancy',
        pregnancy_week: parsePregnancyWeek(result.user_stage),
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
      await prepareVisit({
        ...context,
        visit_type: 'urgent maternity guidance',
        symptoms: ['reduced baby movement'],
        concerns: [message],
        questions: result.sections.questions_for_doctor,
        pregnancy_week: parsePregnancyWeek(result.user_stage),
        risk_level: result.risk_level,
        source_answer_id: result.answer_id,
        what_mother_noticed: message
      });
      setActionMessage('Added to Visit Prep with doctor/midwife-ready questions.');
      onVisitPrepAdded();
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
      setActionMessage('Simple explanation ready below.');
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
        <p>Ask anything in simple words. Matritto keeps urgent concerns clear and care-focused.</p>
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
        <button type="submit" disabled={loading}>{loading ? 'Asking...' : 'Ask'}</button>
      </form>
      {loading ? <LoadingState message="Preparing an educational answer..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <>
          <ResultBlock title="Answer">
            <div className={`answer-card answer-card-${result.risk_level}`}>
              <StatusBadge
                label={`${result.risk_level} risk`}
                tone={result.safety_route === 'urgent' || result.safety_route === 'emotional_crisis' ? 'urgent' : result.safety_route === 'caution' ? 'caution' : 'neutral'}
              />
              <h3>{result.title}</h3>
              <p className="key-message">{result.key_message}</p>
              <p className="muted">{result.user_stage} | {result.country} | {result.intent.join(', ')}</p>
            </div>
            <SectionList title="What to do now" items={result.sections.what_to_do_now} urgent={result.risk_level === 'red'} />
            <SectionList title="When to get help" items={result.sections.when_to_get_help} />
            <SectionList title="Questions to ask" items={result.sections.questions_for_doctor} />
            <SectionList title="What this may mean" items={result.sections.what_this_may_mean} />
            {simpleExplanation ? (
              <section className="simple-explainer" aria-label="Simple explanation">
                <h4>Explain simply</h4>
                <p>{simpleExplanation}</p>
              </section>
            ) : null}
            <div className="action-row action-row-priority" aria-label="Answer actions">
              <button
                type="button"
                className="button-secondary button-simple"
                onClick={handleExplainSimply}
                disabled={Boolean(actionLoading)}
                aria-label="Explain this answer in simpler words"
              >
                {actionLoading === 'simple' ? 'Explaining...' : 'Explain Simply'}
              </button>
              <button type="button" onClick={handleSaveToTimeline} disabled={Boolean(actionLoading)}>
                {actionLoading === 'timeline' ? 'Saving...' : 'Save to Timeline'}
              </button>
              <button type="button" onClick={handleAddToVisitPrep} disabled={Boolean(actionLoading)}>
                {actionLoading === 'visit-prep' ? 'Adding...' : 'Add to Visit Prep'}
              </button>
              <a className="button-link" href="#sources">View sources</a>
            </div>
            {actionMessage ? <p className="success-message" aria-live="polite">{actionMessage}</p> : null}
            <p className="muted">{result.safety_note}</p>
          </ResultBlock>
          <SafetyNotice route={result.safety_route} />
          <div id="sources">
            <SourceLabels sources={result.sources} />
          </div>
        </>
      ) : null}
    </section>
  );
}

function SectionList({ title, items, urgent = false }: { title: string; items: string[]; urgent?: boolean }) {
  if (!items.length) {
    return null;
  }
  return (
    <section className={urgent ? 'answer-section answer-section-urgent' : 'answer-section'}>
      <h4>{title}</h4>
      <ul>
        {items.map((item) => <li key={item}>{item}</li>)}
      </ul>
    </section>
  );
}

function parsePregnancyWeek(stage: string): number | null {
  const match = stage.match(/(\d+)/);
  return match ? Number(match[1]) : null;
}
