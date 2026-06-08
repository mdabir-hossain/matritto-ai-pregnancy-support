import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import type { ChatResponse, JourneyProfile, VisitPrepResponse } from '../api/matrittoClient';
import App from '../App';
import { AskMatrittoPanel } from '../components/AskMatrittoPanel';
import { GuidedAnswerCard } from '../components/GuidedAnswerCard';
import { SourceLabels } from '../components/SourceLabels';
import { SymptomExplainerPanel } from '../components/SymptomExplainerPanel';
import { TechnicalProofPanel } from '../components/TechnicalProofPanel';
import { TimelinePanel } from '../components/TimelinePanel';
import { VisitPrepPanel } from '../components/VisitPrepPanel';
import { getDemoDueDateForWeek } from '../demoDefaults';

const demoContext = {
  user_id: 'demo-user',
  due_date: '2026-08-21',
  language: 'en',
  region: 'UK'
};

const demoJourneyProfile: JourneyProfile = {
  user_id: 'demo-user',
  display_name: 'Ava',
  journey_stage: 'pregnancy',
  due_date: '2026-08-21',
  pregnancy_week: 28,
  trimester: 3,
  baby_age_months: null,
  baby_age_weeks: null,
  language: 'en',
  region: 'UK',
  low_literacy_preference: false,
  simple_answer_preference: true,
  prototype_scope_note: 'Local prototype user_id scoping only; this is not real authentication.',
  message: 'Profile saved.'
};

const guidedAnswerFixture: ChatResponse = {
  safety_route: 'urgent',
  answer: 'Matritto provides educational support only and does not replace medical advice. Please contact maternity care now.',
  suggested_next_step: 'Call your maternity unit now.',
  sources: [
    {
      source_id: 'seed-symptom-guidance',
      chunk_id: 'movement_urgent_001',
      title: 'Reduced movement guidance',
      citation: 'NHS baby movement',
      citation_label: 'NHS, Your baby movements',
      citation_url: 'https://example.test/source',
      evidence_level: 'public_health_guidance',
      publisher: 'NHS',
      region: 'UK',
      reviewed_status: 'needs_review',
      content_status: 'placeholder_summary',
      governance_status: 'development_summary',
      summary_type: 'development_paraphrase'
    }
  ],
  source_labels: [
    {
      source_id: 'seed-symptom-guidance',
      chunk_id: 'movement_urgent_001',
      title: 'Reduced movement guidance',
      citation: 'NHS baby movement',
      citation_label: 'NHS, Your baby movements',
      citation_url: 'https://example.test/source',
      evidence_level: 'public_health_guidance',
      publisher: 'NHS',
      region: 'UK',
      reviewed_status: 'needs_review',
      content_status: 'placeholder_summary',
      governance_status: 'development_summary',
      summary_type: 'development_paraphrase'
    }
  ],
  disclaimer: 'Matritto provides educational support only and does not replace medical advice.',
  answer_id: 'ans_demo',
  user_stage: '28 weeks pregnant',
  country: 'UK',
  pregnancy_week: 28,
  baby_age_months: null,
  journey_stage: 'pregnancy',
  effective_region: 'UK',
  needs_follow_up: true,
  follow_up_mode: 'urgent_first',
  missing_context: ['symptom_duration', 'baby_movement_change'],
  clarification_questions: ['When did the change start?', 'Have movements changed from your usual pattern?'],
  answer_permission_level: 'urgent_escalation',
  context_summary: 'metadata only',
  symptom_categories: ['baby_movement'],
  symptom_coverage_notes: ['Prepare when movements changed, what is different, and how far along you are.'],
  intent: ['pregnancy', 'baby_movement', 'urgent_red_flag'],
  risk_level: 'red',
  answer_style: 'urgent_direct',
  title: 'Reduced baby movement needs urgent guidance',
  short_answer: 'Please contact maternity care or urgent care now.',
  warm_intro: 'I am glad you asked. A clear change in baby movement needs prompt checking.',
  key_message: 'Do not wait to see if movement improves.',
  why_this_matters: ['A clear change in movement is treated as a red-flag symptom.'],
  what_to_do_now: ['Contact your maternity unit, midwife, urgent care, or emergency services now.'],
  when_to_get_help: ['Seek urgent medical guidance now.'],
  what_not_to_do: ['Do not wait until tomorrow.'],
  questions_to_ask: ['Where should I go now to be checked?'],
  what_to_tell_care_team: ['I am 28 weeks pregnant and my baby is moving less today.'],
  self_care_if_safe: [],
  practical_next_step: 'Call the maternity unit now and read the care-team note aloud.',
  follow_up_questions: ['How long has this been happening?'],
  timeline_suggestion: 'Save this concern only after urgent guidance is clear.',
  visit_prep_suggestion: 'Prepare a short note for the maternity unit.',
  sections: {
    what_this_may_mean: ['Movement changes need urgent checking.'],
    why_this_matters: ['Movement changes need urgent checking.'],
    what_to_do_now: ['Contact maternity care now.'],
    when_to_get_help: ['Seek urgent medical guidance now.'],
    what_not_to_do: ['Do not wait.'],
    questions_for_doctor: ['Where should I go now?'],
    what_to_tell_care_team: ['Baby is moving less today.'],
    self_care_if_safe: [],
    practical_next_step: ['Call now.'],
    follow_up_questions: ['When did it start?']
  },
  suggested_actions: {
    save_to_timeline: true,
    add_to_visit_prep: true,
    explain_simply: true,
    view_sources: true
  },
  safety_note: 'Educational support only. Matritto does not diagnose or replace professional medical advice.',
  limitation_note: 'This is not a diagnosis or a replacement for urgent care.',
  memory_suggestion: 'Save this after contacting care.',
  generation_provider: 'deterministic',
  llm_fallback_used: false,
  llm_model: null,
  llm_fallback_reason: null,
  llm_latency_ms: null,
  llm_json_valid: null,
  validator_status: 'passed',
  validator_issues: [],
  created_at: '2026-05-29T07:00:00'
};

const visitPrepFixture: VisitPrepResponse = {
  ...demoContext,
  visit_type: 'urgent maternity guidance',
  what_to_mention: ['I am 28 weeks pregnant and my baby is moving less today.'],
  questions_to_ask: ['Where should I go now to be checked?'],
  preparation_reminders: ['Bring your notes and contact details.'],
  visit_summary: {
    urgency_level: 'red',
    user_context: '28 weeks pregnant, UK',
    source_answer_id: 'ans_demo',
    practical_next_step: 'Call now.'
  },
  generated_at: '2026-05-29T07:01:00',
  disclaimer: 'Matritto provides educational support only and does not replace medical advice.'
};

describe('Matritto web prototype', () => {
  it('renders core product sections and safety notice', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn((input: RequestInfo | URL) => {
        const url = String(input);
        return Promise.resolve({
          ok: true,
          json: () =>
            Promise.resolve(
              url.includes('/timeline/items')
                ? { items: [] }
                : { status: 'ok', service: 'matritto-backend' }
            )
        });
      }
      )
    );

    render(<App />);

    expect(screen.getByRole('heading', { name: 'Matritto' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: /Safety-first maternal AI guidance/i })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Demo mode' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Onboarding' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Ask Matritto' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Ava' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'How Matritto handled this safely' })).toBeInTheDocument();
    expect(screen.getByText('Local model')).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Your saved journey notes' })).toBeInTheDocument();
    expect(screen.getByRole('heading', { name: 'Responsible engineering evidence' })).toBeInTheDocument();
    expect(screen.getAllByText(/Educational support only/).length).toBeGreaterThanOrEqual(1);
    expect(await screen.findByText(/matritto-backend: ok/)).toBeInTheDocument();
  });

  it('renders source metadata without raw chunk text', () => {
    render(
      <SourceLabels
        sources={[
          {
            source_id: 'seed-appointment-prep',
            chunk_id: 'appointment_prep_questions_001',
            title: 'Questions to bring to a visit',
            citation: 'NHS antenatal care',
            citation_label: 'NHS, Antenatal care and appointments',
            publisher: 'NHS',
            evidence_level: 'public_health',
            region: 'UK',
            reviewed_status: 'needs_review',
            content_status: 'placeholder_summary',
            summary_type: 'development_paraphrase'
          }
        ]}
      />
    );

    expect(screen.getByText('NHS, Antenatal care and appointments')).toBeInTheDocument();
    expect(screen.getByText('review: needs_review')).toBeInTheDocument();
    expect(screen.getByText('content: placeholder_summary')).toBeInTheDocument();
    expect(screen.getByText('governance: development_summary')).toBeInTheDocument();
    expect(screen.getByText('Development summary - requires source, content, safety, and clinical review before production use.')).toBeInTheDocument();
    expect(screen.getByText('Reviewed status')).toBeInTheDocument();
    expect(screen.getByText('Content status')).toBeInTheDocument();
    expect(screen.getByText('Governance status')).toBeInTheDocument();
    expect(screen.getByText('Summary type')).toBeInTheDocument();
    expect(screen.queryByText(/raw chunk text from source/i)).not.toBeInTheDocument();
  });

  it('renders the guided answer card with urgent guidance first and support sections visible', () => {
    render(<GuidedAnswerCard result={guidedAnswerFixture} />);

    expect(screen.getByText('Matritto guidance')).toBeInTheDocument();
    expect(screen.getByText('red risk')).toBeInTheDocument();
    expect(screen.getByText('urgent escalation')).toBeInTheDocument();
    expect(screen.getAllByText('urgent first')).toHaveLength(2);
    expect(screen.getByText('Do not wait to see if movement improves.')).toBeInTheDocument();
    expect(screen.getByText('What you can do now')).toBeInTheDocument();
    expect(screen.getByText('Contact your maternity unit, midwife, urgent care, or emergency services now.')).toBeInTheDocument();
    expect(screen.getByText('When to get help')).toBeInTheDocument();
    expect(screen.getByText('What to track')).toBeInTheDocument();
    expect(screen.getByText('Questions to ask')).toBeInTheDocument();
    expect(screen.getByText('Help Matritto guide you better')).toBeInTheDocument();
    expect(screen.getByText('When did the change start?')).toBeInTheDocument();
    expect(screen.getByText('Pregnant')).toBeInTheDocument();
    expect(screen.getByText('Severe')).toBeInTheDocument();
    expect(screen.getByText('Symptom coverage notes')).toBeInTheDocument();
    expect(screen.getByText('baby movement')).toBeInTheDocument();
    expect(screen.getByText(/details to prepare for a care conversation/i)).toBeInTheDocument();
    expect(screen.getByText('Sources used')).toBeInTheDocument();
    expect(screen.getByText('NHS, Your baby movements')).toBeInTheDocument();
    expect(screen.getByText('Safety limits')).toBeInTheDocument();
    expect(screen.queryByText(/raw chunk text from source/i)).not.toBeInTheDocument();
  });

  it('renders the medication-boundary guidance without medicine instructions', () => {
    render(
      <GuidedAnswerCard
        result={{
          ...guidedAnswerFixture,
          safety_route: 'caution',
          risk_level: 'orange',
          answer_permission_level: 'care_question_preparation',
          answer_style: 'medication_boundary',
          title: 'Medicine question needs care-team advice',
          key_message: 'Prepare the medicine question for a qualified professional.',
          what_to_do_now: ['Ask a pharmacist, doctor, midwife, or care team before taking medicine.']
        }}
      />
    );

    expect(screen.getByText(/medicine choice, dose, timing/i)).toBeInTheDocument();
    expect(screen.queryByText(/take 2 tablets/i)).not.toBeInTheDocument();
  });

  it('keeps the technical proof panel metadata-only', () => {
    render(<TechnicalProofPanel result={guidedAnswerFixture} />);

    expect(screen.getByText('Technical Proof')).toBeInTheDocument();
    expect(screen.getByText('Provider')).toBeInTheDocument();
    expect(screen.getByText('deterministic')).toBeInTheDocument();
    expect(screen.getByText('Validator status')).toBeInTheDocument();
    expect(screen.getByText('Source label count')).toBeInTheDocument();
    expect(screen.getByText('Symptom categories')).toBeInTheDocument();
    expect(screen.getByText('Permission level')).toBeInTheDocument();
    expect(screen.getByText('Follow-up mode')).toBeInTheDocument();
    expect(screen.queryByText('Intent tags')).not.toBeInTheDocument();
    expect(screen.queryByText(/raw prompt/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/raw model response/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/raw chunk text from source/i)).not.toBeInTheDocument();
  });

  it('exposes accessible labels and button names for the demo flow', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn((input: RequestInfo | URL) => {
        const url = String(input);
        return Promise.resolve({
          ok: true,
          json: () =>
            Promise.resolve(
              url.includes('/timeline/items')
                ? { items: [] }
                : { status: 'ok', service: 'matritto-backend' }
            )
        });
      })
    );

    render(
      <>
        <AskMatrittoPanel
          context={demoContext}
          journeyProfile={demoJourneyProfile}
          fallbackProfile={{ ...demoContext, display_name: 'Ava', journey_stage: 'pregnancy' }}
          onAnswerReady={vi.fn()}
          onTimelineSaved={vi.fn()}
          onVisitPrepAdded={vi.fn()}
        />
        <VisitPrepPanel
          context={demoContext}
          journeyProfile={demoJourneyProfile}
          latestAnswer={null}
          latestQuestion=""
          seededResult={null}
          refreshKey={0}
        />
      </>
    );

    expect(screen.getByRole('textbox', { name: 'Message' })).toHaveAccessibleDescription(/what changed/i);
    expect(screen.getByRole('button', { name: 'Run anchor question' })).toBeInTheDocument();
    expect(screen.getByRole('textbox', { name: 'Visit type' })).toBeInTheDocument();
    expect(screen.getByRole('checkbox', { name: /include saved timeline concerns/i })).toBeChecked();
    expect(screen.getByRole('button', { name: 'Prepare care-team notes' })).toBeInTheDocument();
  });

  it('renders keyboard-friendly Timeline edit and delete controls', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn((input: RequestInfo | URL, init?: RequestInit) => {
        const url = String(input);
        if (url.includes('/timeline/items') && (!init || init.method === 'GET')) {
          return Promise.resolve({
            ok: true,
            json: () =>
              Promise.resolve({
                items: [
                  {
                    id: 7,
                    user_id: 'demo-user',
                    stage: 'pregnancy',
                    pregnancy_week: 28,
                    baby_age: null,
                    country: 'UK',
                    concern: 'My baby is moving less today',
                    risk_level: 'red',
                    generated_summary: 'Contact maternity care now.',
                    source_answer_id: 'ans_demo',
                    created_at: '2026-05-29T07:00:00'
                  }
                ]
              })
          });
        }
        return Promise.resolve({ ok: true, json: () => Promise.resolve({ deleted: true, id: 7 }) });
      })
    );

    render(
      <TimelinePanel
        context={demoContext}
        journeyProfile={demoJourneyProfile}
        refreshKey={0}
        latestAnswer={null}
        latestQuestion=""
        onTimelineSaved={vi.fn()}
      />
    );

    expect(await screen.findByRole('button', { name: /edit saved concern 7/i })).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: /edit saved concern 7/i }));
    expect(screen.getByRole('form', { name: /edit saved concern 7/i })).toBeInTheDocument();
    expect(screen.getByRole('textbox', { name: /concern text/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Save changes' })).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /delete saved concern 7/i }));
    expect(screen.getByRole('group', { name: /confirm delete saved concern 7/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Yes, delete' })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Keep it' })).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: 'Yes, delete' }));
    await waitFor(() => expect(screen.getByText('Timeline item deleted.')).toBeInTheDocument());
  });

  it('keeps the fictional demo due date anchored to week 28', () => {
    const dueDate = getDemoDueDateForWeek(28);
    const [year, month, day] = dueDate.split('-').map(Number);
    const today = new Date();
    const todayUtc = Date.UTC(today.getFullYear(), today.getMonth(), today.getDate());
    const dueUtc = Date.UTC(year, month - 1, day);
    const daysUntilDue = Math.round((dueUtc - todayUtc) / (24 * 60 * 60 * 1000));
    const daysPregnant = 280 - daysUntilDue;
    const pregnancyWeek = Math.floor(daysPregnant / 7) + 1;

    expect(pregnancyWeek).toBe(28);
  });

  it('submits guided follow-up context and passes enriched answer metadata to Visit Prep', async () => {
    const fetchMock = vi.fn((input: RequestInfo | URL, init?: RequestInit) => {
      const url = String(input);
      if (url.includes('/chat/ask')) {
        const body = JSON.parse(String(init?.body ?? '{}')) as { message?: string };
        const response = body.message?.includes('Extra context from follow-up answers')
          ? { ...guidedAnswerFixture, answer_id: 'ans_follow', key_message: 'Updated after follow-up context.' }
          : guidedAnswerFixture;
        return Promise.resolve({ ok: true, json: () => Promise.resolve(response) });
      }
      if (url.includes('/visit-prep')) {
        return Promise.resolve({ ok: true, json: () => Promise.resolve(visitPrepFixture) });
      }
      if (url.includes('/timeline/items')) {
        return Promise.resolve({ ok: true, json: () => Promise.resolve({ id: 8, ...guidedAnswerFixture }) });
      }
      return Promise.resolve({ ok: true, json: () => Promise.resolve({ status: 'ok' }) });
    });
    vi.stubGlobal('fetch', fetchMock);

    render(
      <AskMatrittoPanel
        context={demoContext}
        journeyProfile={demoJourneyProfile}
        fallbackProfile={{ ...demoContext, display_name: 'Ava', journey_stage: 'pregnancy' }}
        onAnswerReady={vi.fn()}
        onTimelineSaved={vi.fn()}
        onVisitPrepAdded={vi.fn()}
      />
    );

    fireEvent.click(screen.getByRole('button', { name: 'Run anchor question' }));
    expect(await screen.findByText('Add a little more context')).toBeInTheDocument();

    const urgentGuidance = screen.getByText('Contact your maternity unit, midwife, urgent care, or emergency services now.');
    const followUpHeading = screen.getByRole('heading', { name: 'Add a little more context' });
    expect(urgentGuidance.compareDocumentPosition(followUpHeading) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();

    fireEvent.change(screen.getAllByPlaceholderText('Short answer')[0], {
      target: { value: 'This morning' }
    });
    fireEvent.click(screen.getByRole('button', { name: 'Submit follow-up answers' }));

    await waitFor(() => expect(screen.getByText('Updated guidance with your extra context')).toBeInTheDocument());
    const chatBodies = fetchMock.mock.calls
      .filter(([input]) => String(input).includes('/chat/ask'))
      .map(([, init]) => JSON.parse(String(init?.body ?? '{}')) as { message: string });
    expect(chatBodies).toHaveLength(2);
    expect(chatBodies[1].message).toContain('Extra context from follow-up answers');
    expect(chatBodies[1].message).toContain('This morning');

    fireEvent.click(screen.getByRole('button', { name: 'Prepare care-team notes' }));
    await waitFor(() => expect(screen.getByText(/Visit Prep is ready/i)).toBeInTheDocument());
    const visitPrepBody = fetchMock.mock.calls
      .filter(([input]) => String(input).includes('/visit-prep'))
      .map(([, init]) => JSON.parse(String(init?.body ?? '{}')))[0];
    expect(visitPrepBody.source_answer_id).toBe('ans_follow');
    expect(visitPrepBody.symptom_categories).toEqual(['baby_movement']);
    expect(visitPrepBody.follow_up_context).toContain('This morning');
    expect(visitPrepBody.practical_next_step).toBe('Call the maternity unit now and read the care-team note aloud.');
  });

  it('renders the symptom-library examples and detected coverage metadata', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn(() =>
        Promise.resolve({
          ok: true,
          json: () =>
            Promise.resolve({
              symptom: 'dizziness',
              safety_route: 'caution',
              answer: 'Matritto provides educational support only and does not replace medical advice. Prepare details for a care conversation.',
              suggested_next_step: 'Consider contacting your doctor or midwife if symptoms persist, worsen, or concern you.',
              disclaimer: 'Matritto provides educational support only and does not replace medical advice.',
              sources: [],
              symptom_categories: ['dizziness_fainting'],
              symptom_coverage_notes: ['Prepare timing, triggers, falls, fluids, food, and companion symptoms.']
            })
        })
      )
    );

    render(<SymptomExplainerPanel context={demoContext} />);

    expect(screen.getByRole('heading', { name: 'Symptom library' })).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: 'Dizziness' }));
    expect(screen.getByRole('textbox', { name: 'Symptom' })).toHaveValue('dizziness');

    fireEvent.click(screen.getByRole('button', { name: 'Explain symptom' }));
    expect(await screen.findByText('Detected coverage')).toBeInTheDocument();
    expect(screen.getByText('dizziness fainting')).toBeInTheDocument();
    expect(screen.getByText(/Prepare timing, triggers/i)).toBeInTheDocument();
  });
});
