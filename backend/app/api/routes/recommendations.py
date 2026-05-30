import re

from fastapi import APIRouter, HTTPException
from fastapi import Depends
from sqlmodel import Session

from app.db.models.recommendation_event import RecommendationEvent
from app.db.session import get_session
from app.schemas.recommendation import RecommendationRequest, RecommendationResponse
from app.services.pregnancy_stage_service import PregnancyStageService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/recommendations", tags=["recommendations"])
stage_service = PregnancyStageService()
recommendation_service = RecommendationService()


@router.post("/next-best-action", response_model=RecommendationResponse)
def next_best_action(
    payload: RecommendationRequest,
    session: Session = Depends(get_session),
) -> RecommendationResponse:
    try:
        week, trimester = stage_service.get_stage(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    recommendations = recommendation_service.recommend(
        pregnancy_week=week,
        trimester=trimester,
        symptoms=payload.symptoms,
        mood=payload.mood,
        energy_level=payload.energy_level,
        sleep_quality=payload.sleep_quality,
        engagement_score=payload.engagement_score,
    )
    for recommendation in recommendations:
        recommendation_id = re.sub(r"[^a-z0-9]+", "-", recommendation.title.lower()).strip("-")
        session.add(
            RecommendationEvent(
                user_id=payload.user_id,
                recommendation_id=recommendation_id,
                title=recommendation.title,
                reason=recommendation.reason,
                priority=recommendation.priority,
            )
        )
    session.commit()
    return RecommendationResponse(recommendations=recommendations)
