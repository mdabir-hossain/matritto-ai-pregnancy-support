from datetime import datetime

from sqlmodel import Field, SQLModel


class SymptomLog(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    symptom: str
    severity: str | None = None
    duration: str | None = None
    free_text_redacted: str | None = None
    safety_route: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
