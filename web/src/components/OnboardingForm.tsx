import { useState } from 'react';
import type { JourneyProfile, OnboardingResponse } from '../api/matrittoClient';
import { submitOnboarding } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { JourneyProfileCard } from './JourneyProfileCard';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';

type OnboardingFormProps = {
  context: {
    user_id: string;
    display_name: string;
    due_date: string;
    language: string;
    region: string;
    journey_stage: 'planning' | 'pregnancy' | 'postpartum' | 'newborn';
    baby_age_months: string;
    baby_age_weeks: string;
    low_literacy_preference: boolean;
    simple_answer_preference: boolean;
  };
  onContextChange: (context: OnboardingFormProps['context']) => void;
  onSuccess: (profile: JourneyProfile) => void;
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
      const response = await submitOnboarding({
        ...context,
        baby_age_months: optionalNumber(context.baby_age_months),
        baby_age_weeks: optionalNumber(context.baby_age_weeks)
      });
      setResult(response);
      onSuccess(response);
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
        <label>
          Journey stage
          <select
            value={context.journey_stage}
            onChange={(event) => onContextChange({ ...context, journey_stage: event.target.value as OnboardingFormProps['context']['journey_stage'] })}
          >
            <option value="planning">Planning</option>
            <option value="pregnancy">Pregnancy</option>
            <option value="postpartum">After birth</option>
            <option value="newborn">Newborn/baby</option>
          </select>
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
          <label>
            Baby age months
            <input
              inputMode="numeric"
              min="0"
              type="number"
              value={context.baby_age_months}
              onChange={(event) => onContextChange({ ...context, baby_age_months: event.target.value })}
            />
          </label>
          <label>
            Baby age weeks
            <input
              inputMode="numeric"
              min="0"
              type="number"
              value={context.baby_age_weeks}
              onChange={(event) => onContextChange({ ...context, baby_age_weeks: event.target.value })}
            />
          </label>
        </div>
        <div className="preference-row" aria-label="Demo answer preferences">
          <label className="checkbox-label">
            <input
              type="checkbox"
              checked={context.simple_answer_preference}
              onChange={(event) => onContextChange({ ...context, simple_answer_preference: event.target.checked })}
            />
            Prefer simple answers
          </label>
          <label className="checkbox-label">
            <input
              type="checkbox"
              checked={context.low_literacy_preference}
              onChange={(event) => onContextChange({ ...context, low_literacy_preference: event.target.checked })}
            />
            Use low-literacy wording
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
            <span>{result.pregnancy_week ? `Week ${result.pregnancy_week}` : 'Week not set'}</span>
            <span>{result.trimester ? `Trimester ${result.trimester}` : 'Trimester not set'}</span>
            <span>{result.journey_stage}</span>
          </div>
          <JourneyProfileCard profile={result} fallback={context} />
          <p className="next-step">Next: generate daily guidance with the same fictional pregnancy context.</p>
        </ResultBlock>
      ) : null}
    </section>
  );
}

function optionalNumber(value: string): number | null {
  return value.trim() ? Number(value) : null;
}
