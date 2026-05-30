from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.db.session import get_session
from app.schemas.consent import (
    ConsentChangeRequest,
    ConsentListResponse,
    ConsentRecordResponse,
    ConsentStatusResponse,
    ConsentType,
)
from app.services.consent_service import ConsentService

router = APIRouter(prefix="/privacy/consent", tags=["privacy"])


def _to_response(record) -> ConsentRecordResponse:
    return ConsentRecordResponse(**record.model_dump())


@router.post("/grant", response_model=ConsentRecordResponse)
def grant_consent(payload: ConsentChangeRequest, session: Session = Depends(get_session)) -> ConsentRecordResponse:
    try:
        record = ConsentService(session).grant_consent(
            user_id=payload.user_id,
            consent_type=payload.consent_type,
            version=payload.version,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _to_response(record)


@router.post("/revoke", response_model=ConsentRecordResponse)
def revoke_consent(payload: ConsentChangeRequest, session: Session = Depends(get_session)) -> ConsentRecordResponse:
    try:
        record = ConsentService(session).revoke_consent(user_id=payload.user_id, consent_type=payload.consent_type)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return _to_response(record)


@router.get("/{user_id}", response_model=ConsentListResponse)
def list_active_consents(user_id: str, session: Session = Depends(get_session)) -> ConsentListResponse:
    records = [
        _to_response(record)
        for record in ConsentService(session).list_consents(user_id=user_id)
        if record.status == "granted" and record.revoked_at is None
    ]
    return ConsentListResponse(user_id=user_id, active_consents=records)


@router.get("/{user_id}/{consent_type}", response_model=ConsentStatusResponse)
def active_consent(
    user_id: str,
    consent_type: ConsentType,
    session: Session = Depends(get_session),
) -> ConsentStatusResponse:
    service = ConsentService(session)
    active = service.has_active_consent(user_id=user_id, consent_type=consent_type)
    record = next(
        (item for item in service.list_consents(user_id=user_id) if item.consent_type == consent_type),
        None,
    )
    return ConsentStatusResponse(
        user_id=user_id,
        consent_type=consent_type,
        active=active,
        record=_to_response(record) if record else None,
    )
