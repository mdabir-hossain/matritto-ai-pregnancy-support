type SafetyNoticeProps = {
  route?: string;
};

export function SafetyNotice({ route }: SafetyNoticeProps) {
  const isEscalated = route === 'urgent' || route === 'emotional_crisis';
  return (
    <aside className={isEscalated ? 'notice notice-strong' : 'notice'} aria-label="Safety notice">
      <p>
        Educational support only. Matritto does not replace medical advice. If you mention urgent
        symptoms, Matritto may guide you to seek urgent professional support.
      </p>
      <p>For emergencies, contact local emergency services.</p>
    </aside>
  );
}
