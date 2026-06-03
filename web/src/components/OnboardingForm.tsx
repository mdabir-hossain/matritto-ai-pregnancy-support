import { useState } from 'react';
import type { OnboardingResponse } from '../api/matrittoClient';
import { submitOnboarding } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';

type OnboardingFormProps = {
  context: {
    user_id: string;
    display_name: string;
    due_date: string;
    language: string;
    region: string;
  };
  onContextChange: (context: OnboardingFormProps['context']) => void;
  onSuccess: () => void;
};

export function OnboardingForm({ context, onContextChange, onSuccess }: OnboardingFormProps) {
  const [result, setResult] = useState<OnboardingResponse | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    try {
      setResult(await submitOnboarding(context));
      onSuccess();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not save the profile.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="panel" aria-labelledby="onboarding-title">
      <div className="panel-heading">
        <p className="step-label">Step 1</p>
        <h2 id="onboarding-title">Onboarding</h2>
        <p>Save the fictional profile so every demo step keeps the same week 28 UK context.</p>
      </div>
      <form onSubmit={handleSubmit}>
        <label>
          User ID
          <input
            value={context.user_id}
            onChange={(event) => onContextChange({ ...context, user_id: event.target.value })}
            required
          />
        </label>
        <label>
          Display name
          <input
            value={context.display_name}
            onChange={(event) => onContextChange({ ...context, display_name: event.target.value })}
          />
        </label>
        <label>
          Due date
          <input
            type="date"
            value={context.due_date}
            onChange={(event) => onContextChange({ ...context, due_date: event.target.value })}
            required
          />
        </label>
        <div className="form-row">
          <label>
            Language
            <input
              value={context.language}
              onChange={(event) => onContextChange({ ...context, language: event.target.value })}
            />
          </label>
          <label>
            Region
            <input
              value={context.region}
              onChange={(event) => onContextChange({ ...context, region: event.target.value })}
            />
          </label>
        </div>
        <button type="submit" disabled={loading}>{loading ? 'Saving...' : 'Save demo profile'}</button>
      </form>
      {loading ? <LoadingState message="Saving profile..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <ResultBlock title="Profile accepted">
          <p>{result.message}</p>
          <div className="metric-row">
            <span>Week {result.pregnancy_week}</span>
            <span>Trimester {result.trimester}</span>
          </div>
          <p className="next-step">Next: generate daily guidance with the same fictional pregnancy context.</p>
        </ResultBlock>
      ) : null}
    </section>
  );
}
