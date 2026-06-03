from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select

from app.api.dependencies.user_context import (
    CurrentUserContext,
    get_current_user_context,
    require_owned_resource,
)
from app.core.redaction import redact_sensitive_text
from app.db.models.timeline_item import TimelineItem
from app.db.session import get_session
from app.schemas.timeline import (
    TimelineDeleteResponse,
    TimelineItemCreate,
    TimelineItemResponse,
    TimelineItemsResponse,
    TimelineItemUpdate,
)
from app.services.audit_log_service import AuditLogService

router = APIRouter(prefix="/timeline", tags=["timeline"])


def _response_from_item(item: TimelineItem) -> TimelineItemResponse:
    concern = item.concern_redacted
    summary = item.generated_summary_redacted
    return TimelineItemResponse(
        id=item.id or 0,
        user_id=item.user_id,
        stage=item.stage,
        pregnancy_week=item.pregnancy_week,
        baby_age=item.baby_age,
        country=item.country,
        concern=concern,
        risk_level=item.risk_level,
        concern_title=_concern_title(concern),
        concise_summary=_concise_summary(summary),
        suggested_follow_up=_suggested_follow_up(item.risk_level),
        generated_summary=summary,
        source_answer_id=item.source_answer_id,
        created_at=item.created_at,
    )


def _concern_title(concern: str) -> str:
    first_sentence = concern.split(".")[0].strip()
    if not first_sentence:
        return "Saved concern"
    return first_sentence[:80]


def _concise_summary(summary: str) -> str:
    cleaned = " ".join(summary.split())
    return cleaned[:180] if cleaned else "No summary available."


def _suggested_follow_up(risk_level: str) -> str:
    if risk_level == "red":
        return "Use urgent care guidance now, then update this Timeline item after contact."
    if risk_level == "orange":
        return "Mention this to your doctor or midwife if it persists, worsens, or concerns you."
    return "Bring this up at a routine care conversation if it remains useful."


@router.get("/items", response_model=TimelineItemsResponse)
def list_timeline_items(
    stage: str | None = None,
    context: CurrentUserContext = Depends(get_current_user_context),
    session: Session = Depends(get_session),
) -> TimelineItemsResponse:
    statement = select(TimelineItem).where(TimelineItem.user_id == context.user_id)
    if stage:
        statement = statement.where(TimelineItem.stage == stage)
    statement = statement.order_by(TimelineItem.created_at.desc())
    return TimelineItemsResponse(items=[_response_from_item(item) for item in session.exec(statement).all()])


@router.post("/items", response_model=TimelineItemResponse)
def save_timeline_item(
    payload: TimelineItemCreate,
    session: Session = Depends(get_session),
) -> TimelineItemResponse:
    item = TimelineItem(
        user_id=payload.user_id,
        stage=payload.stage,
        pregnancy_week=payload.pregnancy_week,
        baby_age=payload.baby_age,
        country=payload.country,
        concern_redacted=redact_sensitive_text(payload.concern) or "",
        risk_level=payload.risk_level,
        generated_summary_redacted=redact_sensitive_text(payload.generated_summary) or "",
        source_answer_id=payload.source_answer_id,
    )
    session.add(item)
    session.commit()
    session.refresh(item)
    return _response_from_item(item)


@router.patch("/items/{item_id}", response_model=TimelineItemResponse)
def update_timeline_item(
    item_id: int,
    payload: TimelineItemUpdate,
    session: Session = Depends(get_session),
) -> TimelineItemResponse:
    item = session.get(TimelineItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Timeline item not found")
    require_owned_resource(payload.user_id, item.user_id)

    if payload.stage is not None:
        item.stage = payload.stage
    if payload.country is not None:
        item.country = payload.country
    if "pregnancy_week" in payload.model_fields_set:
        item.pregnancy_week = payload.pregnancy_week
    if "baby_age" in payload.model_fields_set:
        item.baby_age = payload.baby_age
    if payload.concern is not None:
        item.concern_redacted = redact_sensitive_text(payload.concern) or ""
    if payload.generated_summary is not None:
        item.generated_summary_redacted = redact_sensitive_text(payload.generated_summary) or ""

    audit_context = CurrentUserContext(prototype_user_id=payload.user_id)
    changed_fields = sorted(field for field in payload.model_fields_set if field != "user_id")
    AuditLogService(session).record_timeline_event(
        event_type="timeline_edit",
        context=audit_context,
        item_id=item_id,
        changed_fields=changed_fields,
    )
    session.add(item)
    session.commit()
    session.refresh(item)
    return _response_from_item(item)


@router.delete("/items/{item_id}", response_model=TimelineDeleteResponse)
def delete_timeline_item(
    item_id: int,
    context: CurrentUserContext = Depends(get_current_user_context),
    session: Session = Depends(get_session),
) -> TimelineDeleteResponse:
    item = session.get(TimelineItem, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Timeline item not found")
    require_owned_resource(context.user_id, item.user_id)
    AuditLogService(session).record_timeline_event(
        event_type="timeline_delete",
        context=context,
        item_id=item_id,
        changed_fields=[],
    )
    session.delete(item)
    session.commit()
    return TimelineDeleteResponse(deleted=True, id=item_id)
