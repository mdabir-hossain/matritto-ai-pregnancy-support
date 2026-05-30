from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext


class VectorReadyRetriever:
    def __init__(self, chunks: list[RetrievedChunk]) -> None:
        self.chunks = chunks

    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        raise NotImplementedError(
            "Vector retrieval is intentionally unavailable in Phase 6. "
            "Use keyword, bm25, or hybrid until corpus quality and evaluation are stable."
        )
