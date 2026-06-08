import json

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.core.redaction import redact_sensitive_text
from app.db.models.timeline_item import TimelineItem
from app.db.models.visit_prep import VisitPrep
from app.db.session import get_session
from app.schemas.visit_prep import VisitPrepRequest, VisitPrepResponse
from app.services.visit_prep_service import VisitPrepService

router = APIRouter(prefix="/visit-prep", tags=["visit-prep"])
visit_prep_service = VisitPrepService()
RISK_ORDER = {"green": 0, "yellow": 1, "orange": 2, "red": 3}


def _redact_list(items: list[str]) -> list[str]:
    return [redact_sensitive_text(item) or "" for item in items]


@router.post("", response_model=VisitPrepResponse)
def visit_prep(payload: VisitPrepRequest, session: Session = Depends(get_session)) -> VisitPrepResponse:
    symptoms = list(payload.symptoms)
    concerns = list(payload.concerns)
    questions = list(payload.questions)
    risk_level = payload.risk_level
    what_mother_noticed = payload.what_mother_noticed
    pregnancy_week = payload.pregnancy_week
    if payload.include_timeline:
        statement = select(TimelineItem).where(TimelineItem.user_id == payload.user_id)
        if payload.timeline_stage:
            statement = statement.where(TimelineItem.stage == payload.timeline_stage)
        timeline_items = session.exec(statement.order_by(TimelineItem.created_at.desc())).all()
        for item in timeline_items:
            concerns.append(item.concern_redacted)
            questions.append("Can we talk through this saved concern and what I should do next?")
            if item.risk_level == "red":
                questions.insert(0, "This saved concern was marked red. Where should I go now for assessment?")
            if RISK_ORDER.get(item.risk_level, 0) > RISK_ORDER.get(risk_level or "", -1):
                risk_level = item.risk_level
            if what_mother_noticed is None:
                what_mother_noticed = item.concern_redacted
            if pregnancy_week is None:
                pregnancy_week = item.pregnancy_week
    result = visit_prep_service.generate(
        visit_type=payload.visit_type,
        symptoms=symptoms,
        concerns=concerns,
        questions=questions,
        pregnancy_week=pregnancy_week,
        country=payload.region,
        journey_stage=payload.journey_stage,
        risk_level=risk_level,
        what_mother_noticed=what_mother_noticed,
        follow_up_context=payload.follow_up_context,
        context_summary=payload.context_summary,
        symptom_categories=payload.symptom_categories,
        practical_next_step=payload.practical_next_step,
        what_to_tell_care_team=payload.what_to_tell_care_team,
        source_answer_id=payload.source_answer_id,
    )
    session.add(
        VisitPrep(
            user_id=payload.user_id,
            visit_type=redact_sensitive_text(payload.visit_type) or "",
            what_to_mention_json=json.dumps(_redact_list(result["what_to_mention"]), sort_keys=True),
            questions_to_ask_json=json.dumps(_redact_list(result["questions_to_ask"]), sort_keys=True),
            preparation_reminders_json=json.dumps(_redact_list(result["preparation_reminders"]), sort_keys=True),
            visit_summary_json=json.dumps(
                {key: redact_sensitive_text(value) or "" for key, value in result["visit_summary"].items()},
                sort_keys=True,
            ),
            generated_at=str(result["generated_at"]),
        )
    )
    session.commit()
    return VisitPrepResponse(
        user_id=payload.user_id,
        due_date=payload.due_date,
        language=payload.language,
        region=payload.region,
        visit_type=payload.visit_type,
        **result,
    )
