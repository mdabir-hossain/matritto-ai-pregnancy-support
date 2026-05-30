from pydantic import BaseModel, Field

from app.schemas.checkin import CheckInRecommendation
from app.schemas.common import PregnancyContext


class RecommendationRequest(PregnancyContext):
    symptoms: list[str] = []
    mood: str = "not_shared"
    energy_level: int = Field(3, ge=1, le=5)
    sleep_quality: int = Field(3, ge=1, le=5)
    engagement_score: float = Field(0.5, ge=0.0, le=1.0)


class RecommendationResponse(BaseModel):
    recommendations: list[CheckInRecommendation]
