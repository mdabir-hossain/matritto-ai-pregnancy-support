import type { ChatResponse } from '../api/matrittoClient';
import { ResultBlock } from './ResultBlock';
import { StatusBadge } from './StatusBadge';

type TechnicalProofPanelProps = {
  result: ChatResponse | null;
};

const pipeline = [
  'SafetyRouter',
  'Intent Classifier',
  'RAG Retrieval',
  'Evidence Ranking',
  'Structured Answer',
  'ResponseValidator',
  'Timeline / Visit Prep'
];

export function TechnicalProofPanel({ result }: TechnicalProofPanelProps) {
  const route = result?.safety_route ?? 'waiting for answer';
  const risk = result?.risk_level ?? 'not set';
  const sourceCount = result?.sources.length ?? 0;
  const provider = result?.generation_provider ?? 'deterministic';
  const model = result?.llm_model ?? 'none';
  const fallback = result?.llm_fallback_used ? 'yes' : 'no';
  const validatorStatus = result?.validator_status ?? (result ? 'passed' : 'pending answer');
  const intents = result?.intent.length ? result.intent.join(', ') : 'shown after Ask Matritto';
  const permission = result?.answer_permission_level ?? 'waiting for answer';
  const followUpMode = result?.follow_up_mode ?? 'waiting for answer';
  const missingContext = result?.missing_context?.length ?? 0;
  const journeyStage = result?.journey_stage ?? 'waiting for answer';
  const sectionCount = result
    ? [
      result.why_this_matters,
      result.what_to_do_now,
      result.when_to_get_help,
      result.what_not_to_do,
      result.questions_to_ask,
      result.what_to_tell_care_team,
      result.follow_up_questions
    ].filter((items) => items.length).length
    : 0;

  return (
    <section className="panel proof-panel" aria-labelledby="proof-title">
      <div className="panel-heading">
        <p className="step-label">Technical Proof</p>
        <h2 id="proof-title">How Matritto handled this safely</h2>
        <p>
          Plain-English pipeline view for reviewers. It shows routing and validation metadata only, not private
          health text or raw retrieved chunks.
        </p>
      </div>
      <div className="pipeline-flow" aria-label="Safety pipeline">
        {pipeline.map((step) => <span key={step}>{step}</span>)}
      </div>
      <ResultBlock title="Safe metadata counters">
        <p className="proof-intro">
          The important part is order: safety routing happens before retrieval or answer composition, and validation
          checks the final response before it reaches the user.
        </p>
        <dl className="proof-metrics">
          <Metric label="Route selected" value={route} tone={route === 'urgent' || route === 'emotional_crisis' ? 'urgent' : 'neutral'} />
          <Metric label="Risk level" value={risk} tone={risk === 'red' ? 'urgent' : risk === 'orange' || risk === 'yellow' ? 'caution' : 'neutral'} />
          <Metric label="Intent tags" value={intents} />
          <Metric label="Journey stage" value={journeyStage} />
          <Metric label="Permission level" value={permission} tone={permission.includes('urgent') || permission.includes('crisis') ? 'urgent' : permission.includes('caution') || permission.includes('preparation') || permission.includes('insufficient') ? 'caution' : 'neutral'} />
          <Metric label="Follow-up mode" value={followUpMode} tone={followUpMode === 'urgent_first' ? 'urgent' : followUpMode === 'answer_then_ask' || followUpMode === 'clarify_then_answer' ? 'caution' : 'neutral'} />
          <Metric label="Missing context items" value={String(missingContext)} />
          <Metric label="Retrieval strategy" value="hybrid" />
          <Metric label="Source label count" value={String(sourceCount)} />
          <Metric label="Provider" value={provider} />
          <Metric label="Local model" value={model} />
          <Metric label="Provider fallback" value={fallback} />
          <Metric label="Validator status" value={validatorStatus} />
          <Metric label="Response sections" value={String(sectionCount)} />
          <Metric label="Storage boundary" value="redacted Timeline / Visit Prep" />
        </dl>
        <p className="privacy-proof">No raw health-text logging. No raw RAG chunks in the UI. NLP remains advisory.</p>
      </ResultBlock>
    </section>
  );
}

function Metric({ label, value, tone = 'neutral' }: { label: string; value: string; tone?: 'neutral' | 'caution' | 'urgent' }) {
  return (
    <div>
      <dt>{label}</dt>
      <dd>
        <StatusBadge label={value} tone={tone} />
      </dd>
    </div>
  );
}
