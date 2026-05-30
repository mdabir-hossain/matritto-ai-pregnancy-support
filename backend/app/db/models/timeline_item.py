from datetime import datetime

from sqlmodel import Field, SQLModel


class TimelineItem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    stage: str
    pregnancy_week: int | None = None
    baby_age: str | None = None
    country: str
    concern_redacted: str
    risk_level: str
    generated_summary_redacted: str
    source_answer_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
