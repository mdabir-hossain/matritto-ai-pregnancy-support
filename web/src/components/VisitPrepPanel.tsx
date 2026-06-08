import { useEffect, useState } from 'react';
import type { ChatResponse, JourneyProfile, PregnancyContext, VisitPrepResponse } from '../api/matrittoClient';
import { prepareVisit } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';
import { StatusBadge } from './StatusBadge';

type VisitPrepPanelProps = {
  context: PregnancyContext;
  journeyProfile: JourneyProfile | null;
  latestAnswer: ChatResponse | null;
  latestQuestion: string;
  seededResult: VisitPrepResponse | null;
  refreshKey: number;
};

export function VisitPrepPanel({ context, journeyProfile, latestAnswer, latestQuestion, seededResult, refreshKey }: VisitPrepPanelProps) {
  const [visitType, setVisitType] = useState('urgent maternity guidance');
  const [symptoms, setSymptoms] = useState('reduced baby movement');
  const [concerns, setConcerns] = useState('baby moving less today, what to tell maternity care');
  const [includeTimeline, setIncludeTimeline] = useState(true);
  const [result, setResult] = useState<VisitPrepResponse | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const profileStage = latestAnswer?.journey_stage ?? journeyProfile?.journey_stage ?? 'pregnancy';
  const profileContextLabel = journeyProfile
    ? `${labelize(profileStage)}${journeyProfile.pregnancy_week ? `, week ${journeyProfile.pregnancy_week}` : ''} - ${journeyProfile.region}`
    : 'Fictional profile defaults until onboarding is saved';

  useEffect(() => {
    if (seededResult) {
      setResult(seededResult);
    }
  }, [seededResult, refreshKey]);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    try {
      setResult(
        await prepareVisit({
          ...context,
          visit_type: visitType,
          symptoms: splitList(symptoms),
          concerns: buildConcerns(concerns, latestQuestion, latestAnswer),
          questions: latestAnswer?.questions_to_ask ?? [],
          journey_stage: profileStage,
          symptom_categories: latestAnswer?.symptom_categories ?? [],
          follow_up_context: null,
          context_summary: latestAnswer?.context_summary ?? null,
          practical_next_step: latestAnswer?.practical_next_step ?? latestAnswer?.suggested_next_step ?? null,
          what_to_tell_care_team: latestAnswer?.what_to_tell_care_team.length
            ? latestAnswer.what_to_tell_care_team.join(' ')
            : latestQuestion || null,
          pregnancy_week: latestAnswer?.pregnancy_week ?? journeyProfile?.pregnancy_week ?? (latestAnswer ? parsePregnancyWeek(latestAnswer.user_stage) : null),
          risk_level: latestAnswer?.risk_level ?? null,
          source_answer_id: latestAnswer?.answer_id ?? null,
          what_mother_noticed: latestAnswer?.what_to_tell_care_team.length
            ? latestAnswer.what_to_tell_care_team.join(' ')
            : latestQuestion || null,
          include_timeline: includeTimeline,
          timeline_stage: profileStage
        })
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not prepare the visit summary.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="panel" aria-labelledby="visit-title">
      <div className="panel-heading">
        <p className="step-label">Step 6</p>
        <h2 id="visit-title">Prepare clear notes for your care team</h2>
        <p>Turn the saved concern and answer metadata into a concise summary for a midwife, maternity unit, doctor, or urgent care pathway.</p>
      </div>
      <p className="profile-context-line">{profileContextLabel}</p>
      <form onSubmit={handleSubmit} aria-describedby="visit-helper">
        <p className="helper-text" id="visit-helper">
          Keep this practical: what changed, when it started, what you noticed, and the question you need answered now.
          Saved journey notes are included when the checkbox is selected.
        </p>
        <label htmlFor="visit-type">
          Visit type
          <input id="visit-type" value={visitType} onChange={(event) => setVisitType(event.target.value)} />
        </label>
        <label htmlFor="visit-symptoms">
          Symptoms
          <input id="visit-symptoms" value={symptoms} onChange={(event) => setSymptoms(event.target.value)} />
        </label>
        <label htmlFor="visit-concerns">
          Concerns
          <input id="visit-concerns" value={concerns} onChange={(event) => setConcerns(event.target.value)} />
        </label>
        <label className="checkbox-label" htmlFor="include-timeline">
          <input
            id="include-timeline"
            type="checkbox"
            checked={includeTimeline}
            onChange={(event) => setIncludeTimeline(event.target.checked)}
            aria-label="Include saved Timeline concerns in Visit Prep"
          />
          Include saved Timeline concerns
        </label>
        <button type="submit" disabled={loading}>{loading ? 'Preparing...' : 'Prepare care-team notes'}</button>
      </form>
      {loading ? <LoadingState message="Preparing visit notes..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <ResultBlock title="Care-team note pack">
          <div className="visit-prep-layout">
            <section>
              <List title="What to mention" items={result.what_to_mention} />
              <List title="Questions to ask" items={result.questions_to_ask} />
              <List title="Preparation reminders" items={result.preparation_reminders} />
            </section>
            <aside className="visit-summary-card" aria-label="Visit prep summary metadata">
              <StatusBadge
                label={`${result.visit_summary.urgency_level ?? 'routine'} urgency`}
                tone={result.visit_summary.urgency_level === 'red' ? 'urgent' : result.visit_summary.urgency_level === 'orange' ? 'caution' : 'neutral'}
              />
              <strong>{result.visit_summary.user_context ?? `${context.region} care context`}</strong>
              <span>{result.visit_summary.timeline_context_summary ?? 'Timeline context not included yet.'}</span>
              <span>Answer ID: {result.visit_summary.source_answer_id ?? 'not linked yet'}</span>
            </aside>
          </div>
          <h4>Care-ready summary</h4>
          <dl className="summary-list">
            {Object.entries(result.visit_summary).map(([key, value]) => (
              <div key={key}>
                <dt>{labelize(key)}</dt>
                <dd>{value}</dd>
              </div>
            ))}
          </dl>
          <label className="copy-summary-label" htmlFor="visit-summary-copy">
            Summary to read or copy
            <textarea
              id="visit-summary-copy"
              className="copy-summary"
              readOnly
              value={Object.entries(result.visit_summary)
                .map(([key, value]) => `${labelize(key)}: ${value}`)
                .join('\n')}
            />
          </label>
          <p className="muted">{result.disclaimer}</p>
          <p className="next-step">Demo complete: Visit Prep uses server-side safety context and redacted backend storage.</p>
        </ResultBlock>
      ) : null}
    </section>
  );
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}

function List({ title, items }: { title: string; items: string[] }) {
  return (
    <>
      <h4>{title}</h4>
      <ul>
        {items.map((item) => <li key={item}>{item}</li>)}
      </ul>
    </>
  );
}

function splitList(value: string): string[] {
  return value.split(',').map((item) => item.trim()).filter(Boolean);
}

function buildConcerns(value: string, latestQuestion: string, latestAnswer: ChatResponse | null): string[] {
  const items = splitList(value);
  if (latestAnswer && latestQuestion && !items.some((item) => item.toLowerCase() === latestQuestion.toLowerCase())) {
    items.unshift(latestQuestion);
  }
  return items;
}

function parsePregnancyWeek(stage: string): number | null {
  const match = stage.match(/(\d+)/);
  return match ? Number(match[1]) : null;
}
