type WhatToTrackCardProps = {
  whyThisMatters: string[];
  selfCareIfSafe: string[];
  whatToTellCareTeam: string[];
};

export function WhatToTrackCard({ whyThisMatters, selfCareIfSafe, whatToTellCareTeam }: WhatToTrackCardProps) {
  if (!whyThisMatters.length && !selfCareIfSafe.length && !whatToTellCareTeam.length) {
    return null;
  }

  return (
    <section className="answer-section-card what-to-track-card">
      <p className="guided-section-label">What to track</p>
      <GroupedList title="What this may mean" items={whyThisMatters} />
      <GroupedList title="If safe today" items={selfCareIfSafe} />
      <GroupedList title="What to tell your care team" items={whatToTellCareTeam} />
    </section>
  );
}

function GroupedList({ title, items }: { title: string; items: string[] }) {
  if (!items.length) {
    return null;
  }
  return (
    <div>
      <h4>{title}</h4>
      <ul>
        {items.map((item) => <li key={item}>{item}</li>)}
      </ul>
    </div>
  );
}
