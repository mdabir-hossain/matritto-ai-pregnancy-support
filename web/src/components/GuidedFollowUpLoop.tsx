type GuidedFollowUpLoopProps = {
  questions: string[];
  answers: string[];
  loading: boolean;
  onAnswerChange: (index: number, value: string) => void;
  onChipSelect: (value: string) => void;
  onSubmit: () => void;
};

const chips = ['Pregnant', 'After birth', 'Newborn/baby', 'Mild', 'Moderate', 'Severe', "I don't know"];

export function GuidedFollowUpLoop({
  questions,
  answers,
  loading,
  onAnswerChange,
  onChipSelect,
  onSubmit
}: GuidedFollowUpLoopProps) {
  if (!questions.length) {
    return null;
  }

  return (
    <section className="answer-section-card follow-up-card follow-up-loop" aria-labelledby="guided-follow-up-title">
      <div>
        <span>Prototype follow-up loop</span>
        <h4 id="guided-follow-up-title">Add a little more context</h4>
      </div>
      <p className="missing-context-line">
        Answer up to three questions, or use "I don't know". The backend still decides the safety route.
      </p>
      <div className="follow-up-answer-grid">
        {questions.slice(0, 3).map((question, index) => (
          <label key={question}>
            {question}
            <div className="follow-up-input-row">
              <input
                value={answers[index] ?? ''}
                onChange={(event) => onAnswerChange(index, event.target.value)}
                placeholder="Short answer"
              />
              <button
                type="button"
                className="button-secondary"
                onClick={() => onAnswerChange(index, "I don't know")}
                disabled={loading}
              >
                I don't know
              </button>
            </div>
          </label>
        ))}
      </div>
      <div className="follow-up-chip-row" aria-label="Suggested clarification choices">
        {chips.map((chip) => (
          <button
            key={chip}
            type="button"
            className="follow-up-chip-button"
            onClick={() => onChipSelect(chip)}
            disabled={loading}
          >
            {chip}
          </button>
        ))}
      </div>
      <button type="button" onClick={onSubmit} disabled={loading}>
        {loading ? 'Updating guidance...' : 'Submit follow-up answers'}
      </button>
    </section>
  );
}
