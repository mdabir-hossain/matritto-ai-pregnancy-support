import { useState } from 'react';
import type { DailyBriefResponse, PregnancyContext } from '../api/matrittoClient';
import { getDailyBrief } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';

type DailyGuidancePanelProps = {
  context: PregnancyContext;
  profileReady: boolean;
};

export function DailyGuidancePanel({ context, profileReady }: DailyGuidancePanelProps) {
  const [symptoms, setSymptoms] = useState('fatigue, mild nausea');
  const [mood, setMood] = useState('a little tired but coping');
  const [energyLevel, setEnergyLevel] = useState(3);
  const [sleepQuality, setSleepQuality] = useState(3);
  const [result, setResult] = useState<DailyBriefResponse | null>(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    try {
      setResult(
        await getDailyBrief({
          ...context,
          symptoms: splitList(symptoms),
          mood,
          energy_level: energyLevel,
          sleep_quality: sleepQuality
        })
      );
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not load daily guidance.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="panel" aria-labelledby="daily-title">
      <div className="panel-heading">
        <p className="step-label">Step 2</p>
        <h2 id="daily-title">Daily Guidance</h2>
        <p>Turn a short fictional check-in into an educational brief and one practical next step.</p>
      </div>
      <form onSubmit={handleSubmit}>
        <label>
          Symptoms
          <input value={symptoms} onChange={(event) => setSymptoms(event.target.value)} />
        </label>
        <div className="form-row">
          <label>
            Mood
            <input value={mood} onChange={(event) => setMood(event.target.value)} />
          </label>
          <label>
            Energy
            <input
              type="number"
              min="1"
              max="5"
              value={energyLevel}
              onChange={(event) => setEnergyLevel(Number(event.target.value))}
            />
          </label>
          <label>
            Sleep
            <input
              type="number"
              min="1"
              max="5"
              value={sleepQuality}
              onChange={(event) => setSleepQuality(Number(event.target.value))}
            />
          </label>
        </div>
        <button type="submit" disabled={loading || !profileReady}>
          {loading ? 'Loading...' : profileReady ? 'Generate daily guidance' : 'Save profile first'}
        </button>
      </form>
      {!profileReady ? <p className="helper-text">Start with onboarding so the daily brief can use the demo profile.</p> : null}
      {loading ? <LoadingState message="Generating guidance..." /> : null}
      <ErrorMessage message={error} />
      {result ? (
        <ResultBlock title="Daily brief">
          <p>{result.brief.stage_summary}</p>
          <p><strong>Next step:</strong> {result.brief.next_step}</p>
          <p><strong>Suggested question:</strong> {result.brief.suggested_question}</p>
          <p className="muted">{result.brief.disclaimer}</p>
          <p className="next-step">Next: ask the anchor question to see urgent routing, source labels, and validation.</p>
        </ResultBlock>
      ) : null}
    </section>
  );
}

function splitList(value: string): string[] {
  return value.split(',').map((item) => item.trim()).filter(Boolean);
}
