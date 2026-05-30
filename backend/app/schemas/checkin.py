from pydantic import BaseModel, Field

from app.schemas.common import Priority, PregnancyContext


class DailyCheckInRequest(PregnancyContext):
    mood: str = "not_shared"
    energy_level: int = Field(3, ge=1, le=5)
    sleep_quality: int = Field(3, ge=1, le=5)
    symptoms: list[str] = []
    notes: str | None = None
    completed_actions: list[str] = []
    engagement_score: float = Field(0.5, ge=0.0, le=1.0)


class CheckInRecommendation(BaseModel):
    title: str
    reason: str
    priority: Priority
    safety_flag: bool


class DailyCheckInResponse(BaseModel):
    pregnancy_week: int
    trimester: int
    recommendation: CheckInRecommendation
