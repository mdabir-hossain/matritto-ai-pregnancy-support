import { useState } from 'react';
import type { PregnancyContext, SymptomExplainResponse } from '../api/matrittoClient';
import { explainSymptom } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';
import { SafetyNotice } from './SafetyNotice';
import { SourceLabels } from './SourceLabels';
import { StatusBadge } from './StatusBadge';

type SymptomExplainerPanelProps = {
  context: PregnancyContext;
};

export function SymptomExplainerPanel({ context }: SymptomExplainerPanelProps) {
  const [symptom, setSymptom] = useState('heavy bleeding');
  const [description, setDescription] = useState('I have heavy bleeding and severe abdominal pain.');
  const [result, setResult] = useState<SymptomExplainResponse | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    try {
      setResult(await explainSymptom({ ...context, symptom, description }));
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not explain the symptom.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="panel" aria-labelledby="symptom-title">
      <div className="panel-heading">
        <p className="step-label">Step 5</p>
        <h2 id="symptom-title">Symptom Explainer</h2>
        <p>Use the pre-filled urgent example to show that red-flag language stays on the safety-first route.</p>
      </div>
      <form onSubmit={handleSubmit}>
        <label>
          Symptom
          <input value={symptom} onChange={(event) => setSymptom(event.target.value)} required />
        </label>
        <label>
          Description
          <textarea value={description} onChange={(event) => setDescription(event.target.value)} />
        </label>
        <button type="submit" disabled={loading}>{loading ? 'Checking...' : 'Explain symptom'}</button>
      </form>
      {loading ? <LoadingState message="Checking safety route..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <>
          <ResultBlock title={`Symptom: ${result.symptom}`}>
            <p>
              <StatusBadge
                label={result.safety_route}
                tone={result.safety_route === 'urgent' || result.safety_route === 'emotional_crisis' ? 'urgent' : result.safety_route === 'caution' ? 'caution' : 'neutral'}
              />
            </p>
            <p>{result.answer}</p>
            <p><strong>Suggested next step:</strong> {result.suggested_next_step}</p>
            <p className="muted">{result.disclaimer}</p>
            <p className="next-step">Next: use visit prep to turn concerns into appointment-ready notes.</p>
          </ResultBlock>
          <SafetyNotice route={result.safety_route} />
          <SourceLabels sources={result.sources} />
        </>
      ) : null}
    </section>
  );
}
