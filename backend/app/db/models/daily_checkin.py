from datetime import date as date_type
from datetime import datetime

from sqlmodel import Field, SQLModel


class DailyCheckIn(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    date: date_type = Field(default_factory=date_type.today)
    mood: str = "not_shared"
    energy_level: int
    sleep_quality: int
    symptoms_json: str = "[]"
    notes_redacted: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
