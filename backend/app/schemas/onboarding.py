from datetime import date
from typing import Literal

from pydantic import BaseModel, Field

JourneyStage = Literal["planning", "pregnancy", "postpartum", "newborn"]


class OnboardingProfileRequest(BaseModel):
    user_id: str = Field(..., min_length=1)
    display_name: str | None = None
    due_date: date
    journey_stage: JourneyStage = "pregnancy"
    baby_age_months: int | None = Field(default=None, ge=0, le=36)
    baby_age_weeks: int | None = Field(default=None, ge=0, le=156)
    language: str = "en"
    region: str = "global"
    care_context: str | None = None
    low_literacy_preference: bool = False
    simple_answer_preference: bool = False


class OnboardingProfileResponse(BaseModel):
    user_id: str
    display_name: str | None = None
    journey_stage: JourneyStage = "pregnancy"
    due_date: date
    pregnancy_week: int | None = None
    trimester: int | None = None
    baby_age_months: int | None = None
    baby_age_weeks: int | None = None
    language: str = "en"
    region: str = "global"
    low_literacy_preference: bool = False
    simple_answer_preference: bool = False
    prototype_scope_note: str = "Local prototype user_id scoping only; this is not real authentication."
    message: str
