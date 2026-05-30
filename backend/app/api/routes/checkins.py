import json

from fastapi import APIRouter, HTTPException
from fastapi import Depends
from sqlmodel import Session

from app.core.redaction import redact_sensitive_text
from app.db.models.daily_checkin import DailyCheckIn
from app.db.session import get_session
from app.schemas.checkin import DailyCheckInRequest, DailyCheckInResponse
from app.services.pregnancy_stage_service import PregnancyStageService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/checkins", tags=["checkins"])
stage_service = PregnancyStageService()
recommendation_service = RecommendationService()


@router.post("/daily", response_model=DailyCheckInResponse)
def daily_checkin(
    payload: DailyCheckInRequest,
    session: Session = Depends(get_session),
) -> DailyCheckInResponse:
    try:
        week, trimester = stage_service.get_stage(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    recommendation = recommendation_service.recommend(
        pregnancy_week=week,
        trimester=trimester,
        symptoms=payload.symptoms,
        mood=payload.mood,
        energy_level=payload.energy_level,
        sleep_quality=payload.sleep_quality,
        engagement_score=payload.engagement_score,
    )[0]
    session.add(
        DailyCheckIn(
            user_id=payload.user_id,
            mood=payload.mood,
            energy_level=payload.energy_level,
            sleep_quality=payload.sleep_quality,
            symptoms_json=json.dumps(payload.symptoms),
            notes_redacted=redact_sensitive_text(payload.notes),
        )
    )
    session.commit()
    return DailyCheckInResponse(pregnancy_week=week, trimester=trimester, recommendation=recommendation)
