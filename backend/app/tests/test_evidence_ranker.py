from app.rag.metadata import RAGMetadata, RetrievedChunk
from app.services.evidence_ranker import EvidenceRanker


def test_evidence_ranking_prefers_relevant_high_evidence_chunk() -> None:
    high = RetrievedChunk(
        chunk_id="high",
        text="Appointment preparation",
        semantic_score=0.5,
        metadata=RAGMetadata(
            source_id="s1",
            title="Appointment",
            source_type="guideline",
            evidence_level="clinical_guideline",
            journey_stage="pregnancy",
            week_start=1,
            week_end=42,
            trimester=None,
            topic="appointment_prep",
            urgency="routine",
            language="en",
            region="global",
            citation="test",
            reviewed_status="reviewed",
        ),
    )
    low = RetrievedChunk(
        chunk_id="low",
        text="Other",
        semantic_score=0.5,
        metadata=RAGMetadata(
            source_id="s2",
            title="Other",
            source_type="summary",
            evidence_level="placeholder",
            journey_stage="pregnancy",
            week_start=None,
            week_end=None,
            trimester=None,
            topic="nutrition",
            urgency="routine",
            language="en",
            region="global",
            citation="test",
            reviewed_status="placeholder",
        ),
    )
    ranked = EvidenceRanker().rank(
        [low, high],
        pregnancy_week=20,
        topic="appointment_prep",
        urgency="routine",
        language="en",
    )
    assert ranked[0].chunk_id == "high"
