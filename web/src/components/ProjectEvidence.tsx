const evidenceItems = [
  ['Backend tests', '175 passing regression tests'],
  ['RAG eval', '58 deterministic retrieval cases'],
  ['Answer eval', '47 structured safety cases'],
  ['NLP eval', 'Safety-route accuracy 1.0'],
  ['Runtime', 'No external LLM by default'],
  ['DevOps', 'Docker and PostgreSQL smoke checks'],
  ['CI', 'Backend, eval, web, and image checks'],
  ['Boundary', 'Educational-support prototype only']
];

export function ProjectEvidence() {
  return (
    <section className="panel evidence-panel" aria-labelledby="evidence-title">
      <div className="panel-heading">
        <p className="step-label">Project Evidence</p>
        <h2 id="evidence-title">Responsible engineering evidence</h2>
        <p>Portfolio proof points for repeatability, safety regression checks, and honest product boundaries.</p>
      </div>
      <div className="evidence-grid">
        {evidenceItems.map(([label, value]) => (
          <article key={label} className="evidence-item">
            <span>{label}</span>
            <strong>{value}</strong>
          </article>
        ))}
      </div>
      <p className="muted">
        These checks help catch regressions. They are not clinical validation, and the source summaries still require
        clinical, content, privacy, legal, and license review before real use.
      </p>
    </section>
  );
}
