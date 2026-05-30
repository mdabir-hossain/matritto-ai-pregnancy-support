from datetime import date, datetime

from sqlmodel import Field, SQLModel


class PregnancyProfile(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    due_date: date
    pregnancy_week: int
    trimester: int
    care_context: str | None = None
    known_preferences_json: str = "{}"
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
