import type { JourneyProfile } from '../api/matrittoClient';
import { StatusBadge } from './StatusBadge';

type JourneyProfileCardProps = {
  profile: JourneyProfile | null;
  fallback: {
    user_id: string;
    display_name?: string;
    due_date: string;
    language: string;
    region: string;
    journey_stage?: string;
  };
};

export function JourneyProfileCard({ profile, fallback }: JourneyProfileCardProps) {
  const stage = profile?.journey_stage ?? fallback.journey_stage ?? 'pregnancy';
  const week = profile?.pregnancy_week ?? null;
  const babyAge = babyAgeLabel(profile?.baby_age_months, profile?.baby_age_weeks);

  return (
    <section className="journey-profile-card" aria-labelledby="journey-profile-title">
      <div className="journey-profile-topline">
        <div>
          <p className="guided-section-label">Journey Profile</p>
          <h3 id="journey-profile-title">{profile?.display_name || fallback.display_name || 'Demo profile'}</h3>
        </div>
        <StatusBadge label={profile ? 'saved profile' : 'fictional defaults'} tone={profile ? 'neutral' : 'caution'} />
      </div>
      <dl className="journey-profile-grid">
        <div>
          <dt>Stage</dt>
          <dd>{labelize(stage)}</dd>
        </div>
        <div>
          <dt>Pregnancy week</dt>
          <dd>{week ? `Week ${week}` : 'Not set'}</dd>
        </div>
        <div>
          <dt>Baby age</dt>
          <dd>{babyAge || 'Not set'}</dd>
        </div>
        <div>
          <dt>Region</dt>
          <dd>{profile?.region ?? fallback.region}</dd>
        </div>
        <div>
          <dt>Language</dt>
          <dd>{profile?.language ?? fallback.language}</dd>
        </div>
        <div>
          <dt>Answer preference</dt>
          <dd>{profile?.simple_answer_preference ? 'Simple answers preferred' : 'Structured guidance'}</dd>
        </div>
      </dl>
      <p className="prototype-scope-note">
        {profile?.prototype_scope_note ?? 'Local prototype user_id scoping only; this is not real authentication.'}
      </p>
    </section>
  );
}

function babyAgeLabel(months?: number | null, weeks?: number | null): string {
  if (months !== null && months !== undefined) {
    return `${months} month${months === 1 ? '' : 's'}`;
  }
  if (weeks !== null && weeks !== undefined) {
    return `${weeks} week${weeks === 1 ? '' : 's'}`;
  }
  return '';
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}
