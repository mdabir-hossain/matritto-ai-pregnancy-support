from datetime import date, timedelta


class PregnancyStageService:
    gestation_days = 280

    def calculate_pregnancy_week(self, due_date: date, today: date | None = None) -> int:
        today = today or date.today()
        conception_baseline = due_date - timedelta(days=self.gestation_days)
        days_pregnant = (today - conception_baseline).days
        if days_pregnant < 0:
            raise ValueError("Due date is too far in the future for a current pregnancy.")
        if days_pregnant > self.gestation_days + 42:
            raise ValueError("Due date appears too far in the past for pregnancy-stage guidance.")
        return max(1, min(42, days_pregnant // 7 + 1))

    def calculate_trimester(self, pregnancy_week: int) -> int:
        if pregnancy_week < 1 or pregnancy_week > 42:
            raise ValueError("Pregnancy week must be between 1 and 42.")
        if pregnancy_week <= 13:
            return 1
        if pregnancy_week <= 27:
            return 2
        return 3

    def get_stage(self, due_date: date, today: date | None = None) -> tuple[int, int]:
        week = self.calculate_pregnancy_week(due_date=due_date, today=today)
        return week, self.calculate_trimester(week)
