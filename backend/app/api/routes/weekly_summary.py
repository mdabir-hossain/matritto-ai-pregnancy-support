import json
from datetime import date, timedelta

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.core.redaction import redact_sensitive_text
from app.db.models.weekly_summary import WeeklySummary
from app.db.session import get_session
from app.schemas.weekly_summary import WeeklySummaryRequest, WeeklySummaryResponse
from app.services.weekly_summary_service import WeeklySummaryService

router = APIRouter(prefix="/weekly-summary", tags=["weekly-summary"])
summary_service = WeeklySummaryService()


def _week_start(value: date | None) -> date:
    if value is not None:
        return value
    today = date.today()
    return today - timedelta(days=today.weekday())


def _redact_list(items: list[str]) -> list[str]:
    return [redact_sensitive_text(item) or "" for item in items]


@router.post("", response_model=WeeklySummaryResponse)
def weekly_summary(payload: WeeklySummaryRequest, session: Session = Depends(get_session)) -> WeeklySummaryResponse:
    result = summary_service.summarize(
        symptoms=payload.symptoms,
        moods=payload.moods,
        energy_levels=payload.energy_levels,
        completed_actions=payload.completed_actions,
    )
    session.add(
        WeeklySummary(
            user_id=payload.user_id,
            week_start_date=_week_start(payload.week_start_date),
            symptoms_json=json.dumps(_redact_list(payload.symptoms), sort_keys=True),
            mood_energy_pattern=redact_sensitive_text(result["mood_energy_pattern"]) or "",
            completed_actions_json=json.dumps(_redact_list(payload.completed_actions), sort_keys=True),
            suggested_focus=redact_sensitive_text(result["suggested_focus"]) or "",
        )
    )
    session.commit()
    return WeeklySummaryResponse(**result)
