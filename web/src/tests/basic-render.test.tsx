import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import App from '../App';
import { AskMatrittoPanel } from '../components/AskMatrittoPanel';
import { SourceLabels } from '../components/SourceLabels';
import { SymptomExplainerPanel } from '../components/SymptomExplainerPanel';
import { TimelinePanel } from '../components/TimelinePanel';
import { VisitPrepPanel } from '../components/VisitPrepPanel';
import { getDemoDueDateForWeek } from '../demoDefaults';

const demoContext = {
  user_id: 'demo-user',
  due_date: '2026-08-21',
  language: 'en',
  region: 'UK'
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
        <AskMatrittoPanel context={demoContext} onAnswerReady={vi.fn()} onTimelineSaved={vi.fn()} onVisitPrepAdded={vi.fn()} />
        <VisitPrepPanel context={demoContext} latestAnswer={null} latestQuestion="" seededResult={null} refreshKey={0} />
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

    render(<TimelinePanel context={demoContext} refreshKey={0} latestAnswer={null} latestQuestion="" onTimelineSaved={vi.fn()} />);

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
