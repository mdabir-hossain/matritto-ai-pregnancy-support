export const ANCHOR_DEMO_QUESTION = 'My baby is moving less today. What should I do?';
export const TARGET_DEMO_WEEK = 28;

const GESTATION_DAYS = 280;
const DAYS_PER_WEEK = 7;

export function getDemoDueDateForWeek(targetWeek = TARGET_DEMO_WEEK): string {
  const daysPregnantAtWeekMidpoint = (targetWeek - 1) * DAYS_PER_WEEK + 3;
  const daysUntilDueDate = GESTATION_DAYS - daysPregnantAtWeekMidpoint;
  const today = new Date();
  const dueDate = new Date(today.getFullYear(), today.getMonth(), today.getDate() + daysUntilDueDate);
  return formatLocalDate(dueDate);
}

function formatLocalDate(date: Date): string {
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${date.getFullYear()}-${month}-${day}`;
}
