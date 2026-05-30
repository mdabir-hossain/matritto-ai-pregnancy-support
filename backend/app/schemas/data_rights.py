from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class DataExportRequestCreate(BaseModel):
    user_id: str = Field(..., min_length=1)


class DataExportStatusResponse(BaseModel):
    id: int
    user_id: str
    status: str
    requested_at: datetime
    completed_at: datetime | None = None
    export_path: str | None = None


class DataDeletionRequestCreate(BaseModel):
    user_id: str = Field(..., min_length=1)
    deletion_scope: Literal["full_account", "health_records_only", "chat_history_only", "analytics_only"] = "full_account"


class DataDeletionStatusResponse(BaseModel):
    id: int
    user_id: str
    status: str
    requested_at: datetime
    completed_at: datetime | None = None
    deletion_scope: str
