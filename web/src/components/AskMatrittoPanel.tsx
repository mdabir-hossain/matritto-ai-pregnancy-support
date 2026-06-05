import { useState } from 'react';
import type { ChatResponse, PregnancyContext, VisitPrepResponse } from '../api/matrittoClient';
import { askMatritto, explainSimply, prepareVisit, saveTimelineItem } from '../api/matrittoClient';
import { ANCHOR_DEMO_QUESTION } from '../demoDefaults';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';
import { SafetyNotice } from './SafetyNotice';
import { SourceLabels } from './SourceLabels';
import { StatusBadge } from './StatusBadge';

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
          <ResultBlock title="Structured guidance">
            <div className={`answer-card answer-card-${result.risk_level}`}>
              <div className="answer-card-topline">
                <StatusBadge
                  label={`${result.risk_level} risk`}
                  tone={result.safety_route === 'urgent' || result.safety_route === 'emotional_crisis' ? 'urgent' : result.safety_route === 'caution' ? 'caution' : 'neutral'}
                />
                <span>{result.user_stage} | {result.country}</span>
              </div>
              <h3>{result.title}</h3>
              {result.warm_intro ? <p className="warm-intro">{result.warm_intro}</p> : null}
              <div className="key-message-block" role="status" aria-live="polite">
                <span>Key safety message</span>
                <p className="key-message">{result.key_message}</p>
              </div>
              <div className="answer-meta-row" aria-label="Answer metadata">
                <span>{result.safety_route}</span>
                <span>{result.answer_style}</span>
                {result.answer_permission_level ? <span>{result.answer_permission_level}</span> : null}
                {result.follow_up_mode ? <span>{result.follow_up_mode}</span> : null}
                <span>{result.generation_provider}{result.llm_fallback_used ? ' fallback' : ''}</span>
              </div>
            </div>
            <div className="answer-priority-grid">
              <SectionList title="What to do now" items={result.what_to_do_now.length ? result.what_to_do_now : result.sections.what_to_do_now} urgent={result.risk_level === 'red'} priority />
              <SectionList title="What not to do" items={result.what_not_to_do.length ? result.what_not_to_do : result.sections.what_not_to_do} urgent={result.risk_level === 'red'} />
              <SectionList title="Tell your care team" items={result.what_to_tell_care_team.length ? result.what_to_tell_care_team : result.sections.what_to_tell_care_team} />
            </div>
            <FollowUpQuestionsCard result={result} />
            <div className="answer-section-grid answer-section-grid-secondary">
              <SectionList title="When to get help" items={result.when_to_get_help.length ? result.when_to_get_help : result.sections.when_to_get_help} />
              <SectionList title="Questions to ask" items={result.questions_to_ask.length ? result.questions_to_ask : result.sections.questions_for_doctor} />
              <SectionList title="Why this matters" items={result.why_this_matters.length ? result.why_this_matters : result.sections.what_this_may_mean} />
              <SectionList title="If safe today" items={result.self_care_if_safe.length ? result.self_care_if_safe : result.sections.self_care_if_safe} />
            </div>
            {result.practical_next_step ? <p className="next-step">{result.practical_next_step}</p> : null}
            {result.timeline_suggestion || result.visit_prep_suggestion ? (
              <div className="suggestion-pair">
                {result.timeline_suggestion ? <p><strong>Timeline:</strong> {result.timeline_suggestion}</p> : null}
                {result.visit_prep_suggestion ? <p><strong>Visit Prep:</strong> {result.visit_prep_suggestion}</p> : null}
              </div>
            ) : null}
            <section className="simple-explainer" aria-label="Simple explanation">
              <div className="simple-heading">
                <div>
                  <h4>Explain Simply</h4>
                  <span>Same safety guidance, simpler words.</span>
                </div>
                <button
                  type="button"
                  className="button-secondary button-simple"
                  onClick={handleExplainSimply}
                  disabled={Boolean(actionLoading)}
                  aria-label="Explain this answer in simpler words"
                >
                  {actionLoading === 'simple' ? 'Explaining...' : 'Explain Simply'}
                </button>
              </div>
              {simpleExplanation ? (
                <p>{simpleExplanation}</p>
              ) : (
                <p className="simple-placeholder">Use this when the user needs shorter sentences without changing the urgent advice.</p>
              )}
            </section>
            <div className="action-row action-row-priority" aria-label="Answer actions">
              <button type="button" onClick={handleSaveToTimeline} disabled={Boolean(actionLoading)}>
                {actionLoading === 'timeline' ? 'Saving...' : 'Save concern to journey notes'}
              </button>
              <button type="button" onClick={handleAddToVisitPrep} disabled={Boolean(actionLoading)}>
                {actionLoading === 'visit-prep' ? 'Preparing...' : 'Prepare care-team notes'}
              </button>
              <a className="button-link" href="#sources">View sources</a>
            </div>
            {actionMessage ? <p className="success-message" aria-live="polite">{actionMessage}</p> : null}
            <div className="answer-limits">
              <p>{result.safety_note}</p>
              <p>{result.limitation_note}</p>
            </div>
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

function FollowUpQuestionsCard({ result }: { result: ChatResponse }) {
  const questions = result.clarification_questions?.length
    ? result.clarification_questions
    : result.needs_follow_up
      ? result.follow_up_questions.length ? result.follow_up_questions : result.sections.follow_up_questions
      : [];
  if (!questions.length) {
    return null;
  }
  const chips = ['Pregnant', 'After birth', 'Newborn/baby', 'Not sure', 'Mild', 'Moderate', 'Severe', "I don't know"];
  return (
    <section className="follow-up-card" aria-labelledby="follow-up-title">
      <div>
        <span>{result.follow_up_mode ?? 'answer_then_ask'}</span>
        <h4 id="follow-up-title">Help Matritto guide you better</h4>
      </div>
      <ol>
        {questions.map((question) => <li key={question}>{question}</li>)}
      </ol>
      <div className="follow-up-chip-row" aria-label="Suggested clarification choices">
        {chips.map((chip) => <span key={chip}>{chip}</span>)}
      </div>
    </section>
  );
}

function SectionList({
  title,
  items,
  urgent = false,
  priority = false
}: {
  title: string;
  items: string[];
  urgent?: boolean;
  priority?: boolean;
}) {
  if (!items.length) {
    return null;
  }
  const className = [
    'answer-section',
    urgent ? 'answer-section-urgent' : '',
    priority ? 'answer-section-priority' : ''
  ].filter(Boolean).join(' ');
  return (
    <section className={className}>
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
