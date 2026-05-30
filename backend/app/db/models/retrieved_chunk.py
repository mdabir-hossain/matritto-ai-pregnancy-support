from datetime import datetime

from sqlmodel import Field, SQLModel


class RetrievedChunkRecord(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    chunk_id: str = Field(index=True)
    source_id: str = Field(index=True)
    text_preview: str
    score: float
    metadata_json: str = "{}"
    created_at: datetime = Field(default_factory=datetime.utcnow)
