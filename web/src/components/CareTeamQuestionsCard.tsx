type CareTeamQuestionsCardProps = {
  questions: string[];
};

export function CareTeamQuestionsCard({ questions }: CareTeamQuestionsCardProps) {
  if (!questions.length) {
    return null;
  }

  return (
    <section className="answer-section-card care-team-questions-card">
      <p className="guided-section-label">Questions to ask</p>
      <ul>
        {questions.map((question) => <li key={question}>{question}</li>)}
      </ul>
    </section>
  );
}
