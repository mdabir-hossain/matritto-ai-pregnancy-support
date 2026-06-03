import { StatusBadge } from './StatusBadge';

type RecruiterShowcaseProps = {
  backendStatus: string;
  profileReady: boolean;
};

const walkthroughItems = [
  ['Profile', 'Fictional week 28, UK context'],
  ['Ask', 'Reduced movement routes urgent/red'],
  ['Explain', 'Same safety guidance, simpler words'],
  ['Timeline', 'User-confirmed journey note'],
  ['Visit Prep', 'Clear notes for the care team'],
  ['Proof', 'Metadata-only safety pipeline']
];

export function RecruiterShowcase({ backendStatus, profileReady }: RecruiterShowcaseProps) {
  const connected = backendStatus.includes('ok');

  return (
    <section className="showcase" aria-labelledby="showcase-title">
      <div className="showcase-copy">
        <p className="eyebrow">Recruiter demo mode</p>
        <h2 id="showcase-title">Safety-first maternal AI guidance, shown as one coherent product flow.</h2>
        <p>
          A fictional mother at 28 weeks in the UK asks about reduced baby movement. Matritto keeps the guidance
          urgent, source-labelled, easier to explain, and ready for a care-team conversation.
        </p>
        <div className="showcase-proof-row" aria-label="Demo scope">
          <span>28-week UK demo</span>
          <span>Ask - Explain - Timeline - Visit Prep - Proof</span>
          <span>Educational support only</span>
        </div>
        <div className="showcase-actions" aria-label="Demo anchors">
          <a href="#ask-title">Open anchor question</a>
          <a href="#proof-title">View safety pipeline</a>
          <a href="#visit-title">Prepare visit notes</a>
        </div>
      </div>
      <aside className="showcase-card" aria-label="Demo walkthrough">
        <div className="showcase-status">
          <StatusBadge label={connected ? 'backend connected' : 'backend check'} tone={connected ? 'neutral' : 'caution'} />
          <StatusBadge label={profileReady ? 'profile ready' : 'fictional profile'} tone={profileReady ? 'neutral' : 'caution'} />
        </div>
        <ol className="walkthrough-list">
          {walkthroughItems.map(([title, detail]) => (
            <li key={title}>
              <div>
                <span>{title}</span>
                <strong>{detail}</strong>
              </div>
            </li>
          ))}
        </ol>
      </aside>
    </section>
  );
}
