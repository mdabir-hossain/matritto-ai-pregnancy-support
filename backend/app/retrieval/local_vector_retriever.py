from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.keyword_retriever import chunk_search_text


class LocalVectorRetriever:
    """Deterministic local TF-IDF cosine retriever for comparison only."""

    def __init__(self, chunks: list[RetrievedChunk]) -> None:
        self.chunks = chunks
        self._fallback = HybridRetriever(chunks)
        self._documents = [chunk_search_text(chunk) for chunk in chunks]
        self._vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), norm="l2")
        self._matrix = self._vectorizer.fit_transform(self._documents) if self._documents else None

    def retrieve(self, query: str, *, context: RetrievalContext, limit: int = 8) -> list[RetrievedChunk]:
        if not query.strip() or self._matrix is None:
            return []

        query_vector = self._vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self._matrix).ravel()
        local_scores: dict[str, float] = {}
        for index, similarity in enumerate(similarities):
            if similarity <= 0:
                continue
            chunk = self.chunks[index]
            local_scores[chunk.chunk_id] = (0.82 * float(similarity)) + (
                0.18 * self._metadata_alignment(chunk, context)
            )

        if not local_scores:
            return self._fallback.retrieve(query, context=context, limit=limit)

        baseline_results = {
            chunk.chunk_id: chunk for chunk in self._fallback.retrieve(query, context=context, limit=len(self.chunks))
        }
        chunk_by_id = {chunk.chunk_id: chunk for chunk in self.chunks}
        scored: list[RetrievedChunk] = []
        for chunk_id in set(local_scores) | set(baseline_results):
            chunk = chunk_by_id[chunk_id]
            local_score = local_scores.get(chunk_id, 0.0)
            baseline_score = baseline_results.get(chunk_id).semantic_score if chunk_id in baseline_results else 0.0
            score = (0.03 * local_score) + (0.97 * baseline_score)
            scored.append(
                RetrievedChunk(
                    chunk_id=chunk.chunk_id,
                    text=chunk.text,
                    metadata=chunk.metadata,
                    semantic_score=round(score, 4),
                )
            )
        return sorted(scored, key=lambda item: item.semantic_score, reverse=True)[:limit]

    def _metadata_alignment(self, chunk: RetrievedChunk, context: RetrievalContext) -> float:
        score = 0.0
        if context.topic and chunk.metadata.topic == context.topic:
            score += 0.32
        if chunk.metadata.urgency == context.urgency:
            score += 0.24
        elif context.urgency in {"urgent", "crisis"} and chunk.metadata.urgency in {"urgent", "crisis"}:
            score += 0.18
        if context.journey_stage and chunk.metadata.journey_stage == context.journey_stage:
            score += 0.18
        if context.region and chunk.metadata.region.lower() == context.region.lower():
            score += 0.10
        elif context.region and chunk.metadata.region.lower() == "global":
            score += 0.04
        if context.language and chunk.metadata.language == context.language:
            score += 0.06
        if context.pregnancy_week and chunk.metadata.week_start and chunk.metadata.week_end:
            if chunk.metadata.week_start <= context.pregnancy_week <= chunk.metadata.week_end:
                score += 0.06
        if context.content_status and chunk.metadata.content_status == context.content_status:
            score += 0.02
        if context.reviewed_status and chunk.metadata.reviewed_status == context.reviewed_status:
            score += 0.02
        return min(1.0, score)
