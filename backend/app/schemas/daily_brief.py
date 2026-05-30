from pydantic import BaseModel, Field

from app.schemas.common import PregnancyContext


class DailyBriefRequest(PregnancyContext):
    symptoms: list[str] = []
    mood: str = "not_shared"
    energy_level: int = Field(3, ge=1, le=5)
    sleep_quality: int = Field(3, ge=1, le=5)


class DailyBrief(BaseModel):
    stage_summary: str
    next_step: str
    suggested_question: str
    disclaimer: str


class DailyBriefResponse(BaseModel):
    brief: DailyBrief
