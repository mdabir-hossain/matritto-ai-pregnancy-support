from datetime import datetime

from sqlmodel import Field, SQLModel


class AuditEvent(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    event_type: str = Field(index=True)
    actor_user_id: str = Field(index=True)
    subject_id: str | None = Field(default=None, index=True)
    item_id: int = Field(index=True)
    changed_fields_json: str = "[]"
    redaction_status: str = "metadata_only_no_raw_health_text"
    request_source: str = "api"
    created_at: datetime = Field(default_factory=datetime.utcnow)
