from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class TimelineItemCreate(BaseModel):
    user_id: str = Field(..., min_length=1)
    stage: str = "pregnancy"
    pregnancy_week: int | None = None
    baby_age: str | None = None
    country: str = "global"
    concern: str
    risk_level: Literal["green", "yellow", "orange", "red"]
    generated_summary: str
    source_answer_id: str


class TimelineItemUpdate(BaseModel):
    user_id: str = Field(..., min_length=1)
    stage: str | None = None
    pregnancy_week: int | None = None
    baby_age: str | None = None
    country: str | None = None
    concern: str | None = None
    generated_summary: str | None = None


class TimelineItemResponse(BaseModel):
    id: int
    user_id: str
    stage: str
    pregnancy_week: int | None = None
    baby_age: str | None = None
    country: str
    concern: str
    risk_level: str
    concern_title: str
    concise_summary: str
    suggested_follow_up: str
    generated_summary: str
    source_answer_id: str
    created_at: datetime


class TimelineItemsResponse(BaseModel):
    items: list[TimelineItemResponse]


class TimelineDeleteResponse(BaseModel):
    deleted: bool
    id: int
