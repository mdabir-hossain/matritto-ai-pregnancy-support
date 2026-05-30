from datetime import datetime

from sqlmodel import Field, SQLModel


class AnalyticsEvent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    analytics_id: str = Field(index=True)
    event_name: str = Field(index=True)
    event_properties_json: str = "{}"
    created_at: datetime = Field(default_factory=datetime.utcnow)
