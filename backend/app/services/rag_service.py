from app.core.config import get_settings
from app.rag.ingestion import load_seed_chunks
from app.rag.metadata import RetrievedChunk
from app.retrieval.base import RetrievalContext, RetrievalStrategy
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.keyword_retriever import KeywordRetriever
from app.retrieval.local_vector_retriever import LocalVectorRetriever
from app.retrieval.vector_ready_retriever import VectorReadyRetriever
from app.services.evidence_ranker import EvidenceRanker


SUPPORTED_RETRIEVAL_STRATEGIES = {"keyword", "bm25", "hybrid", "local_vector", "vector_ready"}


class RAGService:
    def __init__(self, strategy: str | None = None) -> None:
        settings = get_settings()
        self.chunks = load_seed_chunks(settings.seed_corpus_path)
        self.requested_strategy_name = strategy or settings.rag_retrieval_strategy
        self.strategy_name = self._resolve_strategy(self.requested_strategy_name)
        self.strategy_fallback_reason = (
            f"Unsupported RAG retrieval strategy '{self.requested_strategy_name}', using hybrid."
            if self.strategy_name != self.requested_strategy_name.strip().lower()
            else None
        )
        self.retrieval = self._build_retriever(self.strategy_name)
        self.ranker = EvidenceRanker()

    def search(
        self,
        query: str,
        *,
        pregnancy_week: int | None = None,
        topic: str | None = None,
        urgency: str = "routine",
        language: str = "en",
        journey_stage: str | None = None,
        region: str | None = None,
        content_status: str | None = None,
        reviewed_status: str | None = None,
        limit: int = 3,
    ) -> list[RetrievedChunk]:
        context = RetrievalContext(
            pregnancy_week=pregnancy_week,
            topic=topic,
            urgency=urgency,
            language=language,
            journey_stage=journey_stage,
            region=region,
            content_status=content_status,
            reviewed_status=reviewed_status,
        )
        candidates = self.retrieval.retrieve(query=query, context=context, limit=max(limit * 4, 8))
        candidates = self._eligible_chunks(candidates)
        candidates = self._apply_route_filters(candidates, query=query, urgency=urgency)
        if topic:
            topic_candidates = [chunk for chunk in candidates if chunk.metadata.topic == topic]
            if topic_candidates:
                candidates = topic_candidates
        if journey_stage:
            stage_candidates = [chunk for chunk in candidates if chunk.metadata.journey_stage == journey_stage]
            if stage_candidates:
                candidates = stage_candidates
        if language:
            language_candidates = [chunk for chunk in candidates if chunk.metadata.language == language]
            if language_candidates:
                candidates = language_candidates
        if region:
            region_candidates = [
                chunk for chunk in candidates if chunk.metadata.region.lower() == region.lower()
            ]
            if region_candidates:
                candidates = region_candidates
        if content_status:
            status_candidates = [chunk for chunk in candidates if chunk.metadata.content_status == content_status]
            if status_candidates:
                candidates = status_candidates
        if reviewed_status:
            reviewed_candidates = [chunk for chunk in candidates if chunk.metadata.reviewed_status == reviewed_status]
            if reviewed_candidates:
                candidates = reviewed_candidates
        return self.ranker.rank(
            candidates,
            pregnancy_week=pregnancy_week,
            topic=topic,
            urgency=urgency,
            language=language,
            journey_stage=journey_stage,
            region=region,
            content_status=content_status,
            reviewed_status=reviewed_status,
            limit=limit,
        )

    def _eligible_chunks(self, chunks: list[RetrievedChunk]) -> list[RetrievedChunk]:
        return [
            chunk
            for chunk in chunks
            if chunk.metadata.reviewed_status != "retired" and chunk.metadata.content_status != "retired"
        ]

    def _apply_route_filters(
        self,
        chunks: list[RetrievedChunk],
        *,
        query: str,
        urgency: str,
    ) -> list[RetrievedChunk]:
        if urgency in {"urgent", "crisis"}:
            preferred = [chunk for chunk in chunks if chunk.metadata.urgency in {urgency, "urgent", "crisis"}]
            return preferred or chunks
        query_text = query.lower()
        warning_intent = any(term in query_text for term in ["warning", "urgent", "emergency", "red flag"])
        if urgency == "routine" and not warning_intent:
            routine_chunks = [chunk for chunk in chunks if chunk.metadata.urgency != "crisis"]
            non_urgent_chunks = [chunk for chunk in routine_chunks if chunk.metadata.urgency != "urgent"]
            return non_urgent_chunks or routine_chunks or chunks
        return chunks

    def _resolve_strategy(self, strategy: str) -> str:
        normalized = strategy.strip().lower()
        if normalized not in SUPPORTED_RETRIEVAL_STRATEGIES:
            return "hybrid"
        return normalized

    def _build_retriever(self, strategy: str) -> RetrievalStrategy:
        if strategy == "keyword":
            return KeywordRetriever(self.chunks)
        if strategy == "bm25":
            return BM25Retriever(self.chunks)
        if strategy == "hybrid":
            return HybridRetriever(self.chunks)
        if strategy == "local_vector":
            return LocalVectorRetriever(self.chunks)
        return VectorReadyRetriever(self.chunks)
