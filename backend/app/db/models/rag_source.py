from datetime import datetime

from sqlmodel import Field, SQLModel


class RAGSource(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    source_id: str = Field(index=True, unique=True)
    title: str
    source_type: str
    evidence_level: str
    journey_stage: str
    week_start: int | None = None
    week_end: int | None = None
    trimester: int | None = None
    topic: str
    urgency: str
    language: str
    region: str
    citation: str
    reviewed_status: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
