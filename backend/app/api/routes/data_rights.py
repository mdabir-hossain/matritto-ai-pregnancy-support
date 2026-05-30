from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.db.session import get_session
from app.schemas.data_rights import (
    DataDeletionRequestCreate,
    DataDeletionStatusResponse,
    DataExportRequestCreate,
    DataExportStatusResponse,
)
from app.services.data_rights_service import DataRightsService

router = APIRouter(prefix="/privacy", tags=["privacy"])


@router.post("/export", response_model=DataExportStatusResponse)
def request_export(payload: DataExportRequestCreate, session: Session = Depends(get_session)) -> DataExportStatusResponse:
    record = DataRightsService(session).request_data_export(payload.user_id)
    return DataExportStatusResponse(**record.model_dump())


@router.get("/export/{request_id}", response_model=DataExportStatusResponse)
def get_export(request_id: int, session: Session = Depends(get_session)) -> DataExportStatusResponse:
    record = DataRightsService(session).get_export_status(request_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Export request not found")
    return DataExportStatusResponse(**record.model_dump())


@router.post("/export/{request_id}/complete", response_model=DataExportStatusResponse)
def complete_export(request_id: int, session: Session = Depends(get_session)) -> DataExportStatusResponse:
    try:
        record = DataRightsService(session).complete_data_export(request_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return DataExportStatusResponse(**record.model_dump())


@router.post("/delete", response_model=DataDeletionStatusResponse)
def request_deletion(
    payload: DataDeletionRequestCreate,
    session: Session = Depends(get_session),
) -> DataDeletionStatusResponse:
    try:
        record = DataRightsService(session).request_data_deletion(payload.user_id, payload.deletion_scope)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return DataDeletionStatusResponse(**record.model_dump())


@router.post("/delete/{request_id}/complete", response_model=DataDeletionStatusResponse)
def complete_deletion(request_id: int, session: Session = Depends(get_session)) -> DataDeletionStatusResponse:
    try:
        record = DataRightsService(session).complete_data_deletion(request_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return DataDeletionStatusResponse(**record.model_dump())


@router.get("/delete/{request_id}", response_model=DataDeletionStatusResponse)
def get_deletion(request_id: int, session: Session = Depends(get_session)) -> DataDeletionStatusResponse:
    record = DataRightsService(session).get_deletion_status(request_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Deletion request not found")
    return DataDeletionStatusResponse(**record.model_dump())
