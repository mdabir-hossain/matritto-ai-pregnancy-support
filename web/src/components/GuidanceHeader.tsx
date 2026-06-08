import type { ChatResponse } from '../api/matrittoClient';

type GuidanceHeaderProps = {
  result: ChatResponse;
};

export function GuidanceHeader({ result }: GuidanceHeaderProps) {
  const stage = result.journey_stage ?? result.user_stage;
  const region = result.effective_region ?? result.country;
  const followUpMode = result.follow_up_mode && result.follow_up_mode !== 'enough_context'
    ? labelize(result.follow_up_mode)
    : null;

  return (
    <header className={`guidance-header guidance-header-${riskTone(result)}`}>
      <div>
        <p className="guided-kicker">Matritto guidance</p>
        <h3>{result.title}</h3>
        <div className="guidance-context-row" aria-label="Guidance context">
          {stage ? <span>{labelize(stage)}</span> : null}
          {region ? <span>{region}</span> : null}
        </div>
      </div>
      <div className="guidance-badge-stack" aria-label="Guidance status">
        <span className={`risk-badge risk-badge-${riskTone(result)}`}>{riskLabel(result)}</span>
        {result.answer_permission_level ? <span>{labelize(result.answer_permission_level)}</span> : null}
        {followUpMode ? <span>{followUpMode}</span> : null}
      </div>
    </header>
  );
}

function riskTone(result: ChatResponse): 'green' | 'orange' | 'red' | 'crisis' {
  if (result.safety_route === 'emotional_crisis') {
    return 'crisis';
  }
  if (result.risk_level === 'red' || result.safety_route === 'urgent') {
    return 'red';
  }
  if (result.risk_level === 'orange' || result.risk_level === 'yellow' || result.safety_route === 'caution') {
    return 'orange';
  }
  return 'green';
}

function riskLabel(result: ChatResponse): string {
  if (result.safety_route === 'emotional_crisis') {
    return 'crisis support';
  }
  return `${result.risk_level} risk`;
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}
