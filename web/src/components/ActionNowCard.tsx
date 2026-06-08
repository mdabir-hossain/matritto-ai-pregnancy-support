type ActionNowCardProps = {
  whatToDoNow: string[];
  practicalNextStep?: string;
  suggestions?: Array<string | null | undefined>;
  urgent?: boolean;
};

export function ActionNowCard({ whatToDoNow, practicalNextStep, suggestions = [], urgent = false }: ActionNowCardProps) {
  const visibleSuggestions = suggestions.filter((item): item is string => Boolean(item));
  if (!whatToDoNow.length && !practicalNextStep && !visibleSuggestions.length) {
    return null;
  }

  return (
    <section className={`answer-section-card action-now-card ${urgent ? 'answer-section-card-urgent' : ''}`}>
      <p className="guided-section-label">What you can do now</p>
      <List items={whatToDoNow} />
      {practicalNextStep ? <p className="guided-next-step">{practicalNextStep}</p> : null}
      {visibleSuggestions.length ? (
        <div className="suggestion-pair">
          {visibleSuggestions.map((suggestion) => <p key={suggestion}>{suggestion}</p>)}
        </div>
      ) : null}
    </section>
  );
}

function List({ items }: { items: string[] }) {
  if (!items.length) {
    return null;
  }
  return (
    <ul>
      {items.map((item) => <li key={item}>{item}</li>)}
    </ul>
  );
}
