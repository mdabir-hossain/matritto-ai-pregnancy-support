from app.rag.metadata import RetrievedChunk


EVIDENCE_WEIGHTS = {
    "public_health": 5,
    "clinical_guideline": 5,
    "systematic_review": 4,
    "peer_reviewed_study": 3,
    "matritto_summary": 2,
    "placeholder": 1,
}


class EvidenceRanker:
    def score(
        self,
        chunk: RetrievedChunk,
        *,
        semantic_score: float,
        pregnancy_week: int | None,
        topic: str | None,
        urgency: str,
        language: str,
        journey_stage: str | None = None,
        region: str | None = None,
        content_status: str | None = None,
        reviewed_status: str | None = None,
    ) -> float:
        metadata = chunk.metadata
        score = semantic_score
        score += EVIDENCE_WEIGHTS[metadata.evidence_level] * 0.25
        if pregnancy_week and metadata.week_start and metadata.week_end:
            if metadata.week_start <= pregnancy_week <= metadata.week_end:
                score += 0.35
        if topic and topic.lower() in metadata.topic.lower():
            score += 0.30
        if metadata.urgency == urgency:
            score += 0.25
        if metadata.language == language:
            score += 0.15
        if journey_stage and metadata.journey_stage == journey_stage:
            score += 0.20
        if region and metadata.region.lower() == region.lower():
            score += 0.15
        elif region and metadata.region.lower() == "global":
            score += 0.05
        if content_status and metadata.content_status == content_status:
            score += 0.10
        if metadata.reviewed_status == "reviewed":
            score += 0.20
        elif reviewed_status and metadata.reviewed_status == reviewed_status:
            score += 0.10
        elif metadata.reviewed_status == "needs_review":
            score += 0.05
        if metadata.content_status == "reviewed_summary":
            score += 0.15
        elif metadata.content_status == "placeholder_summary":
            score += 0.03
        return round(score, 4)

    def rank(
        self,
        chunks: list[RetrievedChunk],
        *,
        pregnancy_week: int | None,
        topic: str | None,
        urgency: str,
        language: str,
        journey_stage: str | None = None,
        region: str | None = None,
        content_status: str | None = None,
        reviewed_status: str | None = None,
        limit: int = 3,
    ) -> list[RetrievedChunk]:
        ranked: list[RetrievedChunk] = []
        for chunk in chunks:
            ranked.append(
                RetrievedChunk(
                    chunk_id=chunk.chunk_id,
                    text=chunk.text,
                    metadata=chunk.metadata,
                    semantic_score=chunk.semantic_score,
                    score=self.score(
                        chunk,
                        semantic_score=chunk.semantic_score,
                        pregnancy_week=pregnancy_week,
                        topic=topic,
                        urgency=urgency,
                        language=language,
                        journey_stage=journey_stage,
                        region=region,
                        content_status=content_status,
                        reviewed_status=reviewed_status,
                    ),
                )
            )
        return sorted(ranked, key=lambda item: item.score, reverse=True)[:limit]
