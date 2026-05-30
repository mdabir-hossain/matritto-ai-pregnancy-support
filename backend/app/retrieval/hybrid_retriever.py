from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.keyword_retriever import KeywordRetriever


class HybridRetriever:
    def __init__(self, chunks: list[RetrievedChunk]) -> None:
        self.chunks = chunks
        self.keyword = KeywordRetriever(chunks)
        self.bm25 = BM25Retriever(chunks)

    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        keyword_results = {chunk.chunk_id: chunk for chunk in self.keyword.retrieve(query, context=context, limit=len(self.chunks))}
        bm25_results = {chunk.chunk_id: chunk for chunk in self.bm25.retrieve(query, context=context, limit=len(self.chunks))}
        candidate_ids = set(keyword_results) | set(bm25_results)
        if not candidate_ids:
            return []

        chunk_by_id = {chunk.chunk_id: chunk for chunk in self.chunks}
        scored: list[RetrievedChunk] = []
        for chunk_id in candidate_ids:
            chunk = chunk_by_id[chunk_id]
            keyword_score = keyword_results.get(chunk_id).semantic_score if chunk_id in keyword_results else 0.0
            bm25_score = bm25_results.get(chunk_id).semantic_score if chunk_id in bm25_results else 0.0
            score = (
                0.45 * bm25_score
                + 0.20 * keyword_score
                + 0.15 * self._topic_match(chunk, context)
                + 0.10 * self._urgency_match(chunk, context)
                + 0.05 * self._journey_stage_match(chunk, context)
                + 0.05 * self._region_week_status_boost(chunk, context)
            )
            scored.append(
                RetrievedChunk(
                    chunk_id=chunk.chunk_id,
                    text=chunk.text,
                    metadata=chunk.metadata,
                    semantic_score=round(score, 4),
                )
            )
        return sorted(scored, key=lambda item: item.semantic_score, reverse=True)[:limit]

    def _topic_match(self, chunk: RetrievedChunk, context: RetrievalContext) -> float:
        return 1.0 if context.topic and chunk.metadata.topic == context.topic else 0.0

    def _urgency_match(self, chunk: RetrievedChunk, context: RetrievalContext) -> float:
        if chunk.metadata.urgency == context.urgency:
            return 1.0
        if context.urgency in {"urgent", "crisis"} and chunk.metadata.urgency in {"urgent", "crisis"}:
            return 0.7
        return 0.0

    def _journey_stage_match(self, chunk: RetrievedChunk, context: RetrievalContext) -> float:
        return 1.0 if context.journey_stage and chunk.metadata.journey_stage == context.journey_stage else 0.0

    def _region_week_status_boost(self, chunk: RetrievedChunk, context: RetrievalContext) -> float:
        boost = 0.0
        if context.region and chunk.metadata.region.lower() == context.region.lower():
            boost += 0.35
        elif context.region and chunk.metadata.region.lower() == "global":
            boost += 0.15
        if context.pregnancy_week and chunk.metadata.week_start and chunk.metadata.week_end:
            if chunk.metadata.week_start <= context.pregnancy_week <= chunk.metadata.week_end:
                boost += 0.30
        if chunk.metadata.content_status == "reviewed_summary":
            boost += 0.20
        elif chunk.metadata.content_status == "placeholder_summary":
            boost += 0.10
        if chunk.metadata.reviewed_status == "reviewed":
            boost += 0.15
        elif chunk.metadata.reviewed_status == "needs_review":
            boost += 0.05
        return min(1.0, boost)
