from datetime import datetime

from sqlmodel import Field, SQLModel


class VisitPrep(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    visit_type: str
    what_to_mention_json: str = "[]"
    questions_to_ask_json: str = "[]"
    preparation_reminders_json: str = "[]"
    visit_summary_json: str = "{}"
    generated_at: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
