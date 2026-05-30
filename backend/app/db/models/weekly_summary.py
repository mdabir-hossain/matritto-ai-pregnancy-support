from datetime import date, datetime

from sqlmodel import Field, SQLModel


class WeeklySummary(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    week_start_date: date
    symptoms_json: str = "[]"
    mood_energy_pattern: str
    completed_actions_json: str = "[]"
    suggested_focus: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
