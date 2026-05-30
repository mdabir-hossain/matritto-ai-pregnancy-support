from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.redaction import redact_sensitive_text
from app.db.models.daily_brief_record import DailyBriefRecord
from app.db.session import get_session
from app.schemas.daily_brief import DailyBrief, DailyBriefRequest, DailyBriefResponse
from app.services.daily_brief_service import DailyBriefService
from app.services.pregnancy_stage_service import PregnancyStageService

router = APIRouter(prefix="/daily-brief", tags=["daily-brief"])
stage_service = PregnancyStageService()
brief_service = DailyBriefService()


@router.post("", response_model=DailyBriefResponse)
def daily_brief(payload: DailyBriefRequest, session: Session = Depends(get_session)) -> DailyBriefResponse:
    try:
        week, trimester = stage_service.get_stage(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    brief = brief_service.generate(
        pregnancy_week=week,
        trimester=trimester,
        symptoms=payload.symptoms,
        mood=payload.mood,
        energy_level=payload.energy_level,
        sleep_quality=payload.sleep_quality,
    )
    session.add(
        DailyBriefRecord(
            user_id=payload.user_id,
            pregnancy_week=week,
            trimester=trimester,
            stage_summary_redacted=redact_sensitive_text(brief["stage_summary"]) or "",
            next_step_redacted=redact_sensitive_text(brief["next_step"]) or "",
            suggested_question_redacted=redact_sensitive_text(brief["suggested_question"]) or "",
            disclaimer=brief["disclaimer"],
        )
    )
    session.commit()
    return DailyBriefResponse(brief=DailyBrief(**brief))
