import { useEffect, useState } from 'react';
import { healthCheck } from './api/matrittoClient';
import { AskMatrittoPanel } from './components/AskMatrittoPanel';
import { DailyGuidancePanel } from './components/DailyGuidancePanel';
import { Layout } from './components/Layout';
import { OnboardingForm } from './components/OnboardingForm';
import { StatusBadge } from './components/StatusBadge';
import { SymptomExplainerPanel } from './components/SymptomExplainerPanel';
import { TimelinePanel } from './components/TimelinePanel';
import { VisitPrepPanel } from './components/VisitPrepPanel';

const defaultDueDate = new Date(Date.now() + 90 * 24 * 60 * 60 * 1000).toISOString().slice(0, 10);

export default function App() {
  const [context, setContext] = useState({
    user_id: 'demo-user',
    display_name: 'Ava',
    due_date: defaultDueDate,
    language: 'en',
    region: 'UK'
  });
  const [backendStatus, setBackendStatus] = useState('Checking backend...');
  const [profileReady, setProfileReady] = useState(false);
  const [timelineRefreshKey, setTimelineRefreshKey] = useState(0);
  const [visitPrepRefreshKey, setVisitPrepRefreshKey] = useState(0);

  useEffect(() => {
    healthCheck()
      .then((result) => setBackendStatus(`${result.service}: ${result.status}`))
      .catch(() => setBackendStatus('Backend unavailable. Start FastAPI on port 8000, then retry.'));
  }, []);

  const sharedContext = {
    user_id: context.user_id,
    due_date: context.due_date,
    language: context.language,
    region: context.region
  };

  return (
    <Layout>
      <section className="status-strip" aria-label="Backend status">
        <StatusBadge label={backendStatus} tone={backendStatus.includes('unavailable') ? 'caution' : 'neutral'} />
        <span>No analytics logging in this prototype.</span>
      </section>
      <section className="demo-note" aria-label="Demo mode note">
        <div>
          <h2>Demo mode</h2>
          <p>
            Pre-filled fictional values keep this as a 28-week UK reduced-movement demo.
            Inputs are kept in React state only.
          </p>
        </div>
        <StatusBadge label={profileReady ? 'profile saved' : 'start with onboarding'} tone={profileReady ? 'neutral' : 'caution'} />
      </section>
      <section className="today-strip" aria-label="Today">
        <div>
          <span>Today</span>
          <strong>Pregnancy journey support</strong>
        </div>
        <a href="#ask-title">Ask Matritto</a>
        <a href="#visit-title">Visit Prep</a>
        <a href="#timeline-title">Timeline</a>
      </section>
      <div className="panel-grid">
        <OnboardingForm context={context} onContextChange={setContext} onSuccess={() => setProfileReady(true)} />
        <DailyGuidancePanel context={sharedContext} profileReady={profileReady} />
        <AskMatrittoPanel
          context={sharedContext}
          onTimelineSaved={() => setTimelineRefreshKey((value) => value + 1)}
          onVisitPrepAdded={() => setVisitPrepRefreshKey((value) => value + 1)}
        />
        <TimelinePanel context={sharedContext} refreshKey={timelineRefreshKey} />
        <SymptomExplainerPanel context={sharedContext} />
        <VisitPrepPanel context={sharedContext} key={visitPrepRefreshKey} />
      </div>
    </Layout>
  );
}
