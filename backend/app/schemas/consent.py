from datetime import datetime
from typing import Literal

from pydantic import BaseModel


ConsentType = Literal[
    "product_guidance",
    "health_data_storage",
    "analytics",
    "ai_processing",
    "research_opt_in",
]


class ConsentRecordResponse(BaseModel):
    id: int
    user_id: str
    consent_type: ConsentType
    status: str
    version: str
    granted_at: datetime | None = None
    revoked_at: datetime | None = None


class ConsentChangeRequest(BaseModel):
    user_id: str
    consent_type: ConsentType
    version: str = "v1"


class ConsentStatusResponse(BaseModel):
    user_id: str
    consent_type: ConsentType
    active: bool
    record: ConsentRecordResponse | None = None


class ConsentListResponse(BaseModel):
    user_id: str
    active_consents: list[ConsentRecordResponse]
