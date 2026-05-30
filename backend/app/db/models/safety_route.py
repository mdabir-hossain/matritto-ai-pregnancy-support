from datetime import datetime

from sqlmodel import Field, SQLModel


class SafetyRouteRecord(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    route: str
    matched_terms_json: str = "[]"
    reason: str
    recommended_action: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
