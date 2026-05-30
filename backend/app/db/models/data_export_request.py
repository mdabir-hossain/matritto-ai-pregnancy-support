from datetime import datetime

from sqlmodel import Field, SQLModel


class DataExportRequest(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    status: str = "requested"
    requested_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: datetime | None = None
    export_path: str | None = None
