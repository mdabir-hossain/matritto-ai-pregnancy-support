from datetime import datetime

from sqlmodel import Field, SQLModel


class RecommendationEvent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    recommendation_id: str
    title: str
    reason: str
    priority: str
    shown_at: datetime = Field(default_factory=datetime.utcnow)
    action_taken: str | None = None
