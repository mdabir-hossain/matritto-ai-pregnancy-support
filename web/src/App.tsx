import { useEffect, useState } from 'react';
import type { ChatResponse, JourneyProfile, VisitPrepResponse } from './api/matrittoClient';
import { healthCheck } from './api/matrittoClient';
import { AskMatrittoPanel } from './components/AskMatrittoPanel';
import { DailyGuidancePanel } from './components/DailyGuidancePanel';
import { Layout } from './components/Layout';
import { OnboardingForm } from './components/OnboardingForm';
import { ProjectEvidence } from './components/ProjectEvidence';
import { RecruiterShowcase } from './components/RecruiterShowcase';
import { StatusBadge } from './components/StatusBadge';
import { SymptomExplainerPanel } from './components/SymptomExplainerPanel';
import { TechnicalProofPanel } from './components/TechnicalProofPanel';
import { TimelinePanel } from './components/TimelinePanel';
import { VisitPrepPanel } from './components/VisitPrepPanel';
import { ANCHOR_DEMO_QUESTION, getDemoDueDateForWeek } from './demoDefaults';

const demoDueDate = getDemoDueDateForWeek();

type DemoProfileContext = {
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

export default function App() {
  const [context, setContext] = useState<DemoProfileContext>({
    user_id: 'demo-user',
    display_name: 'Ava',
    due_date: demoDueDate,
    language: 'en',
    region: 'UK',
    journey_stage: 'pregnancy',
    baby_age_months: '',
    baby_age_weeks: '',
    low_literacy_preference: false,
    simple_answer_preference: true
  });
  const [backendStatus, setBackendStatus] = useState('Checking backend...');
  const [profileReady, setProfileReady] = useState(false);
  const [timelineRefreshKey, setTimelineRefreshKey] = useState(0);
  const [visitPrepRefreshKey, setVisitPrepRefreshKey] = useState(0);
  const [latestAnswer, setLatestAnswer] = useState<ChatResponse | null>(null);
  const [latestQuestion, setLatestQuestion] = useState(ANCHOR_DEMO_QUESTION);
  const [preparedVisitResult, setPreparedVisitResult] = useState<VisitPrepResponse | null>(null);
  const [journeyProfile, setJourneyProfile] = useState<JourneyProfile | null>(null);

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
      <RecruiterShowcase backendStatus={backendStatus} profileReady={profileReady} />
      <section className="status-strip" aria-label="Backend status">
        <StatusBadge label={backendStatus} tone={backendStatus.includes('unavailable') ? 'caution' : 'neutral'} />
        <span>Fictional demo profile. No client-side health-text storage.</span>
      </section>
      <section className="demo-note" aria-label="Demo mode note">
        <div>
          <h2>Demo mode</h2>
          <p>
            The default due date is recalculated from today so this fictional UK walkthrough stays at week 28.
            Demo inputs stay in React state unless you choose a backend action such as saving Timeline notes.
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
        <a href="#proof-title">Technical Proof</a>
      </section>
      <div className="panel-grid">
        <OnboardingForm
          context={context}
          onContextChange={setContext}
          onSuccess={(profile) => {
            setProfileReady(true);
            setJourneyProfile(profile);
          }}
        />
        <DailyGuidancePanel context={sharedContext} profileReady={profileReady} />
        <AskMatrittoPanel
          context={sharedContext}
          journeyProfile={journeyProfile}
          fallbackProfile={context}
          onAnswerReady={(answer, question) => {
            setLatestAnswer(answer);
            setLatestQuestion(question);
          }}
          onTimelineSaved={() => setTimelineRefreshKey((value) => value + 1)}
          onVisitPrepAdded={(visitPrepResult) => {
            if (visitPrepResult) {
              setPreparedVisitResult(visitPrepResult);
            }
            setVisitPrepRefreshKey((value) => value + 1);
          }}
        />
        <TechnicalProofPanel result={latestAnswer} />
        <TimelinePanel
          context={sharedContext}
          journeyProfile={journeyProfile}
          refreshKey={timelineRefreshKey}
          latestAnswer={latestAnswer}
          latestQuestion={latestQuestion}
          onTimelineSaved={() => setTimelineRefreshKey((value) => value + 1)}
        />
        <SymptomExplainerPanel context={sharedContext} />
        <VisitPrepPanel
          context={sharedContext}
          journeyProfile={journeyProfile}
          latestAnswer={latestAnswer}
          latestQuestion={latestQuestion}
          seededResult={preparedVisitResult}
          refreshKey={visitPrepRefreshKey}
        />
        <ProjectEvidence />
      </div>
      <footer className="app-footer">
        <strong>Educational-support prototype only.</strong>
        <span>Matritto is not production medical software, a diagnosis tool, or a replacement for qualified care.</span>
      </footer>
    </Layout>
  );
}
