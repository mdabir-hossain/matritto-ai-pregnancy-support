from datetime import datetime

from sqlmodel import Field, SQLModel


class DailyBriefRecord(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    pregnancy_week: int
    trimester: int
    stage_summary_redacted: str
    next_step_redacted: str
    suggested_question_redacted: str
    disclaimer: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
