type SimpleAnswerCardProps = {
  warmIntro?: string;
  shortAnswer?: string;
  keyMessage?: string;
  urgent?: boolean;
};

export function SimpleAnswerCard({ warmIntro, shortAnswer, keyMessage, urgent = false }: SimpleAnswerCardProps) {
  if (!warmIntro && !shortAnswer && !keyMessage) {
    return null;
  }

  return (
    <section className={`answer-section-card simple-answer-card ${urgent ? 'answer-section-card-urgent' : ''}`}>
      <p className="guided-section-label">Simple answer</p>
      {warmIntro ? <p className="warm-intro">{warmIntro}</p> : null}
      {shortAnswer ? <p className="simple-answer">{shortAnswer}</p> : null}
      {keyMessage ? (
        <div className="key-message-block" role="status" aria-live="polite">
          <span>{urgent ? 'Urgent guidance' : 'Key message'}</span>
          <p className="key-message">{keyMessage}</p>
        </div>
      ) : null}
    </section>
  );
}
