from datetime import date

from pydantic import BaseModel

from app.schemas.common import PregnancyContext


class WeeklySummaryRequest(PregnancyContext):
    week_start_date: date | None = None
    symptoms: list[str] = []
    moods: list[str] = []
    energy_levels: list[int] = []
    completed_actions: list[str] = []


class WeeklySummaryResponse(BaseModel):
    symptom_summary: str
    mood_energy_pattern: str
    completed_actions_summary: str
    suggested_focus: str
    disclaimer: str
