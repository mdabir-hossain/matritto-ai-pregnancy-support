type StatusBadgeProps = {
  label: string;
  tone?: 'neutral' | 'caution' | 'urgent';
};

export function StatusBadge({ label, tone = 'neutral' }: StatusBadgeProps) {
  return <span className={`status-badge status-badge-${tone}`}>{label}</span>;
}
