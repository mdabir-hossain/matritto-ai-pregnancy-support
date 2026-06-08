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

const SYMPTOM_LIBRARY_EXAMPLES = [
  {
    label: 'Fatigue',
    symptom: 'fatigue',
    description: 'I feel exhausted most days and want to know what to track before my appointment.'
  },
  {
    label: 'Constipation',
    symptom: 'constipation',
    description: 'I am constipated and want to prepare what to ask my pharmacist or midwife.'
  },
  {
    label: 'Poor sleep',
    symptom: 'poor sleep',
    description: 'I cannot sleep well and want to prepare what to ask at my next appointment.'
  },
  {
    label: 'Back pain',
    symptom: 'back pain',
    description: 'I have back pain and want to know what to track before asking for help.'
  },
  {
    label: 'Dizziness',
    symptom: 'dizziness',
    description: 'I feel dizzy sometimes when standing and want to know what details to tell my care team.'
  },
  {
    label: 'Urinary discomfort',
    symptom: 'urinary discomfort',
    description: 'It burns when I pee and I want to prepare what to ask my GP or midwife.'
  },
  {
    label: 'Fluid leak',
    symptom: 'possible fluid leak',
    description: 'I noticed wet underwear and want help preparing what to tell maternity care.'
  },
  {
    label: 'Leg cramps',
    symptom: 'leg cramps',
    description: 'I keep getting leg cramps at night and want to know what to track.'
  },
  {
    label: 'Piles',
    symptom: 'piles',
    description: 'I think I have piles and want to know what to ask a pharmacist or midwife.'
  },
  {
    label: 'Rash',
    symptom: 'rash',
    description: 'I have a rash and itching and want to know what details to prepare.'
  },
  {
    label: 'Cravings',
    symptom: 'appetite changes',
    description: 'My appetite has changed and I want to prepare nutrition questions.'
  },
  {
    label: 'Baby movement',
    symptom: 'baby movement changed',
    description: 'My baby is moving less today.'
  }
];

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
        <p>Choose a library example or write your own wording. Red-flag language stays on the safety-first route.</p>
      </div>
      <section className="symptom-library" aria-labelledby="symptom-library-title">
        <div>
          <h3 id="symptom-library-title">Symptom library</h3>
          <p>Development coverage only; every answer still runs SafetyRouter and ResponseValidator.</p>
        </div>
        <div className="symptom-chip-row" aria-label="Symptom examples">
          {SYMPTOM_LIBRARY_EXAMPLES.map((example) => (
            <button
              type="button"
              className="symptom-chip"
              key={example.label}
              onClick={() => {
                setSymptom(example.symptom);
                setDescription(example.description);
              }}
            >
              {example.label}
            </button>
          ))}
        </div>
      </section>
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
            {result.symptom_categories?.length ? (
              <div className="symptom-coverage-result" aria-label="Detected symptom-library coverage">
                <h4>Detected coverage</h4>
                <div className="symptom-category-row">
                  {result.symptom_categories.map((category) => <span key={category}>{formatCategory(category)}</span>)}
                </div>
                {result.symptom_coverage_notes?.length ? (
                  <ul>
                    {result.symptom_coverage_notes.map((note) => <li key={note}>{note}</li>)}
                  </ul>
                ) : null}
              </div>
            ) : null}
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

function formatCategory(category: string) {
  return category.replace(/_/g, ' ');
}
