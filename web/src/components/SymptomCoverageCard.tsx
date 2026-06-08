type SymptomCoverageCardProps = {
  categories?: string[];
  notes?: string[];
};

export function SymptomCoverageCard({ categories = [], notes = [] }: SymptomCoverageCardProps) {
  if (!categories.length && !notes.length) {
    return null;
  }

  return (
    <section className="answer-section-card symptom-coverage-card" aria-labelledby="symptom-coverage-title">
      <p className="guided-section-label">Details to prepare</p>
      <h4 id="symptom-coverage-title">Symptom coverage notes</h4>
      {categories.length ? (
        <div className="symptom-coverage-chips" aria-label="Detected symptom categories">
          {categories.map((category) => <span key={category}>{labelize(category)}</span>)}
        </div>
      ) : null}
      {notes.length ? (
        <ul>
          {notes.map((note) => <li key={note}>{note}</li>)}
        </ul>
      ) : null}
      <p className="coverage-note">These are details to prepare for a care conversation, not a diagnosis.</p>
    </section>
  );
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}
