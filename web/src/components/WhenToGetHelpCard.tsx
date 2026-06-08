type WhenToGetHelpCardProps = {
  whenToGetHelp: string[];
  whatNotToDo: string[];
  urgent?: boolean;
};

export function WhenToGetHelpCard({ whenToGetHelp, whatNotToDo, urgent = false }: WhenToGetHelpCardProps) {
  if (!whenToGetHelp.length && !whatNotToDo.length) {
    return null;
  }

  return (
    <section className={`answer-section-card when-to-get-help-card ${urgent ? 'answer-section-card-urgent' : ''}`}>
      <p className="guided-section-label">When to get help</p>
      <List items={whenToGetHelp} />
      {whatNotToDo.length ? (
        <div className="what-not-to-do">
          <h4>What not to do</h4>
          <List items={whatNotToDo} />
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
