from datetime import date

from pydantic import BaseModel, Field


class OnboardingProfileRequest(BaseModel):
    user_id: str = Field(..., min_length=1)
    display_name: str | None = None
    due_date: date
    language: str = "en"
    region: str = "global"
    care_context: str | None = None


class OnboardingProfileResponse(BaseModel):
    user_id: str
    pregnancy_week: int
    trimester: int
    message: str
