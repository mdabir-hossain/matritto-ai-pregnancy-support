import json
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
PROTOTYPE_SCOPE_NOTE = "Local prototype user_id scoping only; this is not real authentication."
JOURNEY_STAGES = {"planning", "pregnancy", "postpartum", "newborn"}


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

    preferences_json = _preferences_json(payload)
    pregnancy = session.exec(select(PregnancyProfile).where(PregnancyProfile.user_id == payload.user_id)).first()
    if pregnancy is None:
        pregnancy = PregnancyProfile(
            user_id=payload.user_id,
            due_date=payload.due_date,
            pregnancy_week=week,
            trimester=trimester,
            care_context=payload.care_context,
            known_preferences_json=preferences_json,
            created_at=now,
            updated_at=now,
        )
    else:
        pregnancy.due_date = payload.due_date
        pregnancy.pregnancy_week = week
        pregnancy.trimester = trimester
        pregnancy.care_context = payload.care_context
        pregnancy.known_preferences_json = preferences_json
        pregnancy.updated_at = now
    session.add(pregnancy)
    session.commit()

    return _profile_response(
        user=user,
        pregnancy=pregnancy,
        message="Profile accepted for educational support.",
    )


@router.get("/profile/{user_id}", response_model=OnboardingProfileResponse)
def get_profile(user_id: str, session: Session = Depends(get_session)) -> OnboardingProfileResponse:
    user = session.exec(select(UserProfile).where(UserProfile.user_id == user_id)).first()
    pregnancy = session.exec(select(PregnancyProfile).where(PregnancyProfile.user_id == user_id)).first()
    if user is None or pregnancy is None:
        raise HTTPException(status_code=404, detail="Prototype profile not found")
    return _profile_response(user=user, pregnancy=pregnancy, message="Profile loaded for local prototype use.")


def _preferences_json(payload: OnboardingProfileRequest) -> str:
    return json.dumps(
        {
            "journey_stage": payload.journey_stage,
            "baby_age_months": payload.baby_age_months,
            "baby_age_weeks": payload.baby_age_weeks,
            "low_literacy_preference": payload.low_literacy_preference,
            "simple_answer_preference": payload.simple_answer_preference,
        },
        sort_keys=True,
    )


def _load_preferences(pregnancy: PregnancyProfile) -> dict[str, object]:
    try:
        value = json.loads(pregnancy.known_preferences_json or "{}")
    except json.JSONDecodeError:
        return {}
    return value if isinstance(value, dict) else {}


def _profile_response(
    *,
    user: UserProfile,
    pregnancy: PregnancyProfile,
    message: str,
) -> OnboardingProfileResponse:
    preferences = _load_preferences(pregnancy)
    return OnboardingProfileResponse(
        user_id=user.user_id,
        display_name=user.display_name,
        journey_stage=_journey_stage(preferences.get("journey_stage")),
        due_date=pregnancy.due_date,
        pregnancy_week=pregnancy.pregnancy_week,
        trimester=pregnancy.trimester,
        baby_age_months=_optional_int(preferences.get("baby_age_months")),
        baby_age_weeks=_optional_int(preferences.get("baby_age_weeks")),
        language=user.language,
        region=user.region,
        low_literacy_preference=bool(preferences.get("low_literacy_preference", False)),
        simple_answer_preference=bool(preferences.get("simple_answer_preference", False)),
        prototype_scope_note=PROTOTYPE_SCOPE_NOTE,
        message=message,
    )


def _optional_int(value: object) -> int | None:
    if value is None:
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _journey_stage(value: object) -> str:
    stage = str(value or "pregnancy")
    return stage if stage in JOURNEY_STAGES else "pregnancy"
