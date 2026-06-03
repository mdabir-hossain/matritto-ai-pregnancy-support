from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


SafetyRouteName = Literal["routine", "caution", "urgent", "emotional_crisis"]
Priority = Literal["low", "medium", "high", "urgent"]


class SourceLabel(BaseModel):
    source_id: str
    title: str
    citation: str
    reviewed_status: str
    chunk_id: str | None = None
    citation_label: str | None = None
    citation_url: str | None = None
    evidence_level: str | None = None
    publisher: str | None = None
    region: str | None = None
    content_status: str | None = None
    governance_status: str | None = None
    summary_type: str | None = None


class PregnancyContext(BaseModel):
    user_id: str = Field(..., min_length=1)
    due_date: date
    language: str = "en"
    region: str = "global"
