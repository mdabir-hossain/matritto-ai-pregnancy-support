import { useState } from 'react';
import type { PregnancyContext, VisitPrepResponse } from '../api/matrittoClient';
import { prepareVisit } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';

type VisitPrepPanelProps = {
  context: PregnancyContext;
};

export function VisitPrepPanel({ context }: VisitPrepPanelProps) {
  const [visitType, setVisitType] = useState('midwife check-in');
  const [symptoms, setSymptoms] = useState('reduced baby movement');
  const [concerns, setConcerns] = useState('baby moving less today, what to tell maternity care');
  const [includeTimeline, setIncludeTimeline] = useState(true);
  const [result, setResult] = useState<VisitPrepResponse | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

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
          concerns: splitList(concerns),
          include_timeline: includeTimeline,
          timeline_stage: 'pregnancy'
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
        <h2 id="visit-title">Visit Prep</h2>
        <p>Convert the demo check-in into concise topics, questions, and reminders for a visit.</p>
      </div>
      <form onSubmit={handleSubmit} aria-describedby="visit-helper">
        <p className="helper-text" id="visit-helper">
          Write short notes you could say out loud. Saved Timeline concerns can be pulled in automatically.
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
        <button type="submit" disabled={loading}>{loading ? 'Preparing...' : 'Prepare visit'}</button>
      </form>
      {loading ? <LoadingState message="Preparing visit notes..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <ResultBlock title="Visit preparation">
          <List title="What to mention" items={result.what_to_mention} />
          <List title="Questions to ask" items={result.questions_to_ask} />
          <List title="Preparation reminders" items={result.preparation_reminders} />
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
          <p className="next-step">Demo complete: Timeline and Visit Prep use redacted backend storage and server-side safety checks.</p>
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
