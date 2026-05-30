from datetime import datetime

from sqlmodel import Field, SQLModel


class ChatLog(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    message_redacted: str
    response_redacted: str
    safety_route: str
    retrieved_source_ids_json: str = "[]"
    created_at: datetime = Field(default_factory=datetime.utcnow)
