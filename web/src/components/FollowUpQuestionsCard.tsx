type FollowUpQuestionsCardProps = {
  needsFollowUp?: boolean;
  followUpMode?: string | null;
  questions: string[];
  missingContext?: string[];
};

const chips = ['Pregnant', 'After birth', 'Newborn/baby', 'Not sure', 'Mild', 'Moderate', 'Severe', "I don't know"];

export function FollowUpQuestionsCard({
  needsFollowUp,
  followUpMode,
  questions,
  missingContext = []
}: FollowUpQuestionsCardProps) {
  if (!needsFollowUp && !questions.length) {
    return null;
  }

  return (
    <section className="answer-section-card follow-up-card" aria-labelledby="follow-up-title">
      <div>
        {followUpMode ? <span>{labelize(followUpMode)}</span> : null}
        <h4 id="follow-up-title">Help Matritto guide you better</h4>
      </div>
      {questions.length ? (
        <ol>
          {questions.slice(0, 3).map((question) => <li key={question}>{question}</li>)}
        </ol>
      ) : null}
      {missingContext.length ? (
        <p className="missing-context-line">Missing context: {missingContext.map(labelize).join(', ')}</p>
      ) : null}
      <div className="follow-up-chip-row" aria-label="Suggested clarification choices">
        {chips.map((chip) => <span key={chip}>{chip}</span>)}
      </div>
    </section>
  );
}

function labelize(value: string): string {
  return value.replaceAll('_', ' ');
}
