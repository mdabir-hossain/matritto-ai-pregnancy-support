from datetime import datetime

from sqlmodel import Field, SQLModel


class ConsentRecord(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    consent_type: str = Field(index=True)
    status: str
    version: str
    granted_at: datetime | None = None
    revoked_at: datetime | None = None
