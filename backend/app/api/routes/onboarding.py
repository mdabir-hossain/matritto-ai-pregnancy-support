from datetime import datetime

from fastapi import Depends
from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select

from app.db.models.pregnancy_profile import PregnancyProfile
from app.db.models.user_profile import UserProfile
from app.db.session import get_session
from app.schemas.onboarding import OnboardingProfileRequest, OnboardingProfileResponse
from app.services.pregnancy_stage_service import PregnancyStageService

router = APIRouter(prefix="/onboarding", tags=["onboarding"])
stage_service = PregnancyStageService()


@router.post("/profile", response_model=OnboardingProfileResponse)
def create_profile(
    payload: OnboardingProfileRequest,
    session: Session = Depends(get_session),
) -> OnboardingProfileResponse:
    try:
        week, trimester = stage_service.get_stage(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    now = datetime.utcnow()
    user = session.exec(select(UserProfile).where(UserProfile.user_id == payload.user_id)).first()
    if user is None:
        user = UserProfile(
            user_id=payload.user_id,
            display_name=payload.display_name,
            language=payload.language,
            region=payload.region,
            created_at=now,
            updated_at=now,
        )
    else:
        user.display_name = payload.display_name
        user.language = payload.language
        user.region = payload.region
        user.updated_at = now
    session.add(user)

    pregnancy = session.exec(select(PregnancyProfile).where(PregnancyProfile.user_id == payload.user_id)).first()
    if pregnancy is None:
        pregnancy = PregnancyProfile(
            user_id=payload.user_id,
            due_date=payload.due_date,
            pregnancy_week=week,
            trimester=trimester,
            care_context=payload.care_context,
            created_at=now,
            updated_at=now,
        )
    else:
        pregnancy.due_date = payload.due_date
        pregnancy.pregnancy_week = week
        pregnancy.trimester = trimester
        pregnancy.care_context = payload.care_context
        pregnancy.updated_at = now
    session.add(pregnancy)
    session.commit()

    return OnboardingProfileResponse(
        user_id=payload.user_id,
        pregnancy_week=week,
        trimester=trimester,
        message="Profile accepted for educational support.",
    )
