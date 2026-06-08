type SafetyAndLimitationsCardProps = {
  safetyNote?: string;
  limitationNote?: string;
  disclaimer?: string;
  answerPermissionLevel?: string | null;
  answerStyle?: string;
  validatorIssues?: string[];
};

export function SafetyAndLimitationsCard({
  safetyNote,
  limitationNote,
  disclaimer,
  answerPermissionLevel,
  answerStyle,
  validatorIssues = []
}: SafetyAndLimitationsCardProps) {
  const medicationBoundary =
    answerPermissionLevel === 'care_question_preparation' ||
    Boolean(answerStyle?.toLowerCase().includes('medication'));

  if (!safetyNote && !limitationNote && !disclaimer && !medicationBoundary && !validatorIssues.length) {
    return null;
  }

  return (
    <section className="answer-section-card safety-and-limitations-card">
      <p className="guided-section-label">Safety limits</p>
      {medicationBoundary ? (
        <div className="medication-boundary-card">
          Matritto can help you prepare the question, but a pharmacist, doctor, midwife, or care team should advise
          medicine choice, dose, timing, or whether it is suitable for you.
        </div>
      ) : null}
      {[safetyNote, limitationNote, disclaimer].filter(Boolean).map((item) => <p key={item}>{item}</p>)}
      {validatorIssues.length ? (
        <p>Validator notes: {validatorIssues.join(', ')}</p>
      ) : null}
    </section>
  );
}
