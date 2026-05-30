from dataclasses import dataclass
from typing import Protocol

from app.rag.metadata import RetrievedChunk


@dataclass(frozen=True)
class RetrievalContext:
    pregnancy_week: int | None = None
    topic: str | None = None
    urgency: str = "routine"
    language: str = "en"
    journey_stage: str | None = None
    region: str | None = None
    content_status: str | None = None
    reviewed_status: str | None = None


class RetrievalStrategy(Protocol):
    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        """Return candidate chunks with deterministic local scores."""
