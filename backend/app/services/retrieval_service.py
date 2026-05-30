from pathlib import Path

from app.rag.ingestion import load_seed_chunks
from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext
from app.retrieval.keyword_retriever import KeywordRetriever


class RetrievalService:
    def __init__(self, seed_path: Path) -> None:
        self.seed_path = seed_path
        self._chunks: list[RetrievedChunk] | None = None

    @property
    def chunks(self) -> list[RetrievedChunk]:
        if self._chunks is None:
            self._chunks = load_seed_chunks(self.seed_path)
        return self._chunks

    def retrieve(self, query: str, limit: int = 8) -> list[RetrievedChunk]:
        return KeywordRetriever(self.chunks).retrieve(query, context=RetrievalContext(), limit=limit)
