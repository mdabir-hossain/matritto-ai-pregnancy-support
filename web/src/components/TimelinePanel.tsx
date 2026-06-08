import { useEffect, useState } from 'react';
import type { ChatResponse, JourneyProfile, PregnancyContext, TimelineItemResponse } from '../api/matrittoClient';
import { deleteTimelineItem, listTimelineItems, saveTimelineItem, updateTimelineItem } from '../api/matrittoClient';
import { ErrorMessage } from './ErrorMessage';
import { LoadingState } from './LoadingState';
import { ResultBlock } from './ResultBlock';
import { StatusBadge } from './StatusBadge';

type TimelinePanelProps = {
  context: PregnancyContext;
  journeyProfile: JourneyProfile | null;
  refreshKey: number;
  latestAnswer: ChatResponse | null;
  latestQuestion: string;
  onTimelineSaved: () => void;
};

export function TimelinePanel({ context, journeyProfile, refreshKey, latestAnswer, latestQuestion, onTimelineSaved }: TimelinePanelProps) {
  const [items, setItems] = useState<TimelineItemResponse[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [statusMessage, setStatusMessage] = useState('');
  const [savingPreview, setSavingPreview] = useState(false);
  const profileStage = latestAnswer?.journey_stage ?? journeyProfile?.journey_stage ?? 'pregnancy';
  const profileContextLabel = journeyProfile
    ? `${labelize(profileStage)}${journeyProfile.pregnancy_week ? `, week ${journeyProfile.pregnancy_week}` : ''} - ${journeyProfile.region}`
    : 'Fictional profile defaults until onboarding is saved';

  function refreshItems() {
    setLoading(true);
    setError('');
    listTimelineItems(context.user_id, profileStage)
      .then((response) => setItems(Array.isArray(response.items) ? response.items : []))
      .catch((err) => setError(err instanceof Error ? err.message : 'Could not load Timeline.'))
      .finally(() => setLoading(false));
  }

  useEffect(() => {
    refreshItems();
  }, [context.user_id, profileStage, refreshKey]);

  function handleChanged(message: string) {
    setStatusMessage(message);
    refreshItems();
  }

  async function handleSaveLatestAnswer() {
    if (!latestAnswer) {
      return;
    }
    setSavingPreview(true);
    setError('');
    setStatusMessage('');
    try {
      await saveTimelineItem({
        user_id: context.user_id,
        stage: latestAnswer.journey_stage ?? profileStage,
        pregnancy_week: latestAnswer.pregnancy_week ?? journeyProfile?.pregnancy_week ?? parsePregnancyWeek(latestAnswer.user_stage),
        baby_age: babyAgeLabel(latestAnswer.baby_age_months ?? journeyProfile?.baby_age_months ?? null),
        country: latestAnswer.country ?? journeyProfile?.region ?? context.region,
        concern: latestQuestion,
        risk_level: latestAnswer.risk_level,
        generated_summary: latestAnswer.key_message,
        source_answer_id: latestAnswer.answer_id
      });
      setStatusMessage('Demo concern saved to journey notes.');
      onTimelineSaved();
      refreshItems();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not save the demo concern.');
    } finally {
      setSavingPreview(false);
    }
  }

  return (
    <section className="panel timeline-panel" aria-labelledby="timeline-title">
      <div className="panel-heading">
        <p className="step-label">Step 4</p>
        <h2 id="timeline-title">Your saved journey notes</h2>
        <p>Review concerns you chose to save for later care conversations. Only user-confirmed items appear here.</p>
      </div>
      <p className="profile-context-line">{profileContextLabel}</p>
      {loading ? <LoadingState message="Loading saved concerns..." /> : null}
      <ErrorMessage message={error} />
      {statusMessage ? <p className="success-message" aria-live="polite">{statusMessage}</p> : null}
      <ResultBlock title="Saved concerns">
        {items.length ? (
          <div className="timeline-list">
            {items.map((item) => (
              <TimelineItemCard
                context={context}
                item={item}
                key={item.id}
                onChanged={handleChanged}
                onError={setError}
              />
            ))}
          </div>
        ) : (
          <div className="timeline-empty-state">
            <h3>Journey notes appear after you choose to save a concern.</h3>
            <p>
              Only user-confirmed items appear here. For the screenshot walkthrough, run the anchor question and save
              the reduced-movement concern when you are ready.
            </p>
            {latestAnswer ? (
              <article className={`timeline-preview timeline-preview-${latestAnswer.risk_level}`} aria-label="Fictional demo Timeline preview">
                <div className="timeline-item-heading">
                  <StatusBadge label={`${latestAnswer.risk_level} risk`} tone={latestAnswer.risk_level === 'red' ? 'urgent' : 'neutral'} />
                  <span>Fictional demo preview</span>
                </div>
                <h4>{latestQuestion}</h4>
                <p>{latestAnswer.key_message}</p>
                <div className="timeline-chip-row">
                  <span>{latestAnswer.user_stage}</span>
                  <span>{latestAnswer.country}</span>
                  <span>answer {latestAnswer.answer_id}</span>
                </div>
                <button type="button" onClick={handleSaveLatestAnswer} disabled={savingPreview}>
                  {savingPreview ? 'Saving...' : 'Save this concern to journey notes'}
                </button>
              </article>
            ) : (
              <p className="muted">The preview will appear after the anchor answer is generated.</p>
            )}
          </div>
        )}
      </ResultBlock>
    </section>
  );
}

function parsePregnancyWeek(stage: string): number | null {
  const match = stage.match(/(\d+)/);
  return match ? Number(match[1]) : null;
}

function babyAgeLabel(months?: number | null): string | null {
  if (months === null || months === undefined) {
    return null;
  }
  return `${months} month${months === 1 ? '' : 's'}`;
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}

function TimelineItemCard({
  context,
  item,
  onChanged,
  onError
}: {
  context: PregnancyContext;
  item: TimelineItemResponse;
  onChanged: (message: string) => void;
  onError: (message: string) => void;
}) {
  const [editing, setEditing] = useState(false);
  const [confirmingDelete, setConfirmingDelete] = useState(false);
  const [busy, setBusy] = useState('');
  const [draft, setDraft] = useState({
    concern: item.concern,
    stage: item.stage,
    country: item.country,
    pregnancy_week: item.pregnancy_week?.toString() ?? '',
    baby_age: item.baby_age ?? ''
  });
  const stageLabel = item.pregnancy_week
    ? `${item.stage}, week ${item.pregnancy_week}`
    : item.baby_age
      ? `${item.stage}, ${item.baby_age}`
      : item.stage;

  async function handleSaveEdit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy('edit');
    onError('');
    try {
      await updateTimelineItem(item.id, {
        user_id: context.user_id,
        concern: draft.concern,
        stage: draft.stage,
        country: draft.country,
        pregnancy_week: draft.pregnancy_week ? Number(draft.pregnancy_week) : null,
        baby_age: draft.baby_age || null,
        generated_summary: item.generated_summary
      });
      setEditing(false);
      onChanged('Timeline item updated.');
    } catch (err) {
      onError(err instanceof Error ? err.message : 'Could not update this Timeline item.');
    } finally {
      setBusy('');
    }
  }

  async function handleDelete() {
    setBusy('delete');
    onError('');
    try {
      await deleteTimelineItem(item.id, context.user_id);
      onChanged('Timeline item deleted.');
    } catch (err) {
      onError(err instanceof Error ? err.message : 'Could not delete this Timeline item.');
    } finally {
      setBusy('');
      setConfirmingDelete(false);
    }
  }

  return (
    <article className={`timeline-item timeline-item-${item.risk_level}`}>
      <div className="timeline-item-heading">
        <StatusBadge label={`${item.risk_level} risk`} tone={item.risk_level === 'red' ? 'urgent' : item.risk_level === 'orange' ? 'caution' : 'neutral'} />
        <span>{new Date(item.created_at).toLocaleDateString()}</span>
      </div>
      <h3>{item.concern_title || item.concern}</h3>
      <div className="timeline-chip-row" aria-label="Saved concern context">
        <span>{stageLabel}</span>
        <span>{item.country}</span>
        <span>answer {item.source_answer_id}</span>
      </div>
      <dl className="summary-list">
        <div>
          <dt>Stage</dt>
          <dd>{stageLabel}</dd>
        </div>
        <div>
          <dt>Country</dt>
          <dd>{item.country}</dd>
        </div>
        <div>
          <dt>Concise summary</dt>
          <dd>{item.concise_summary || item.generated_summary}</dd>
        </div>
        <div>
          <dt>Suggested follow-up</dt>
          <dd>{item.suggested_follow_up}</dd>
        </div>
        <div>
          <dt>Answer ID</dt>
          <dd>{item.source_answer_id}</dd>
        </div>
      </dl>
      {editing ? (
        <form className="timeline-edit-form" onSubmit={handleSaveEdit} aria-label={`Edit saved concern ${item.id}`}>
          <label>
            Concern text
            <textarea
              value={draft.concern}
              onChange={(event) => setDraft({ ...draft, concern: event.target.value })}
              required
            />
          </label>
          <div className="form-row">
            <label>
              Stage
              <input value={draft.stage} onChange={(event) => setDraft({ ...draft, stage: event.target.value })} />
            </label>
            <label>
              Pregnancy week
              <input
                inputMode="numeric"
                min="1"
                max="42"
                type="number"
                value={draft.pregnancy_week}
                onChange={(event) => setDraft({ ...draft, pregnancy_week: event.target.value })}
              />
            </label>
            <label>
              Baby age
              <input value={draft.baby_age} onChange={(event) => setDraft({ ...draft, baby_age: event.target.value })} />
            </label>
          </div>
          <label>
            Country
            <input value={draft.country} onChange={(event) => setDraft({ ...draft, country: event.target.value })} />
          </label>
          <div className="action-row">
            <button type="submit" disabled={Boolean(busy)}>
              {busy === 'edit' ? 'Saving...' : 'Save changes'}
            </button>
            <button type="button" className="button-secondary" onClick={() => setEditing(false)} disabled={Boolean(busy)}>
              Cancel
            </button>
          </div>
        </form>
      ) : null}
      <div className="timeline-controls" aria-label={`Controls for saved concern ${item.id}`}>
        <button
          type="button"
          className="button-secondary"
          onClick={() => {
            setEditing(true);
            setConfirmingDelete(false);
          }}
          disabled={Boolean(busy)}
          aria-label={`Edit saved concern ${item.id}`}
        >
          Edit
        </button>
        {confirmingDelete ? (
          <div className="confirm-row" role="group" aria-label={`Confirm delete saved concern ${item.id}`}>
            <span>Delete this saved concern?</span>
            <button type="button" className="button-danger" onClick={handleDelete} disabled={Boolean(busy)}>
              {busy === 'delete' ? 'Deleting...' : 'Yes, delete'}
            </button>
            <button type="button" className="button-secondary" onClick={() => setConfirmingDelete(false)} disabled={Boolean(busy)}>
              Keep it
            </button>
          </div>
        ) : (
          <button
            type="button"
            className="button-danger"
            onClick={() => {
              setConfirmingDelete(true);
              setEditing(false);
            }}
            disabled={Boolean(busy)}
            aria-label={`Delete saved concern ${item.id}`}
          >
            Delete
          </button>
        )}
      </div>
    </article>
  );
}
