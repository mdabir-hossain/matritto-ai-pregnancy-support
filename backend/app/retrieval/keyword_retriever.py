import re

from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext


TOKEN_PATTERN = re.compile(r"[a-zA-Z]{3,}")


def tokenize(text: str) -> list[str]:
    return TOKEN_PATTERN.findall(text.lower())


def chunk_search_text(chunk: RetrievedChunk) -> str:
    metadata = chunk.metadata
    return (
        f"{chunk.chunk_id} {metadata.source_id} {metadata.title} {metadata.topic} "
        f"{metadata.journey_stage} {metadata.urgency} {metadata.region} {chunk.text}"
    )


class KeywordRetriever:
    def __init__(self, chunks: list[RetrievedChunk]) -> None:
        self.chunks = chunks

    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        query_terms = set(tokenize(query))
        if not query_terms:
            return []

        candidates: list[RetrievedChunk] = []
        for chunk in self.chunks:
            haystack = chunk_search_text(chunk).lower()
            matches = sum(1 for term in query_terms if term in haystack)
            if matches:
                score = min(1.0, matches / max(1, len(query_terms)))
                candidates.append(
                    RetrievedChunk(
                        chunk_id=chunk.chunk_id,
                        text=chunk.text,
                        metadata=chunk.metadata,
                        semantic_score=round(score, 4),
                    )
                )
        return sorted(candidates, key=lambda item: item.semantic_score, reverse=True)[:limit]
