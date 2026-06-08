import pytest

from app.core.config import get_settings
from app.rag.ingestion import load_seed_chunks
from app.retrieval.base import RetrievalContext
from app.retrieval.bm25_retriever import BM25Retriever
from app.retrieval.hybrid_retriever import HybridRetriever
from app.retrieval.local_vector_retriever import LocalVectorRetriever
from app.retrieval.vector_ready_retriever import VectorReadyRetriever
from app.schemas.common import SourceLabel
from app.services.ai_orchestrator import AIOrchestrator
from app.services.rag_service import RAGService


def seed_chunks():
    return load_seed_chunks(get_settings().seed_corpus_path)


def test_bm25_returns_relevant_chunk_above_unrelated_chunk() -> None:
    retriever = BM25Retriever(seed_chunks())
    results = retriever.retrieve(
        "antenatal appointment questions",
        context=RetrievalContext(topic="appointment_prep"),
        limit=5,
    )
    assert results
    assert results[0].metadata.topic == "appointment_prep"


def test_bm25_empty_query_returns_no_results() -> None:
    results = BM25Retriever(seed_chunks()).retrieve("", context=RetrievalContext())
    assert results == []


def test_bm25_repeated_terms_do_not_break_scoring() -> None:
    results = BM25Retriever(seed_chunks()).retrieve(
        "nausea nausea nausea visit",
        context=RetrievalContext(topic="symptoms"),
        limit=3,
    )
    assert results
    assert all(result.semantic_score >= 0 for result in results)


def test_bm25_result_includes_metadata_for_source_label() -> None:
    result = BM25Retriever(seed_chunks()).retrieve(
        "vitamins supplements pregnancy",
        context=RetrievalContext(topic="nutrition"),
        limit=1,
    )[0]
    label = AIOrchestrator()._source_label(result)
    assert isinstance(label, SourceLabel)
    assert label.source_id
    assert label.citation_url


def test_hybrid_urgent_query_retrieves_urgent_chunk_first() -> None:
    results = HybridRetriever(seed_chunks()).retrieve(
        "heavy bleeding during pregnancy",
        context=RetrievalContext(topic="warning_signs", urgency="urgent", journey_stage="pregnancy", region="UK"),
        limit=3,
    )
    assert results
    assert results[0].metadata.urgency == "urgent"


def test_hybrid_routine_query_avoids_urgent_chunk_through_rag_service() -> None:
    results = RAGService(strategy="hybrid").search(
        "What should I ask at an appointment?",
        pregnancy_week=20,
        urgency="routine",
        region="UK",
    )
    assert results
    assert results[0].metadata.urgency != "urgent"


def test_hybrid_uk_region_preference_works() -> None:
    results = RAGService(strategy="hybrid").search(
        "What nutrition questions should I ask?",
        pregnancy_week=20,
        topic="nutrition",
        region="UK",
    )
    assert results
    assert results[0].metadata.region == "UK"


def test_hybrid_postpartum_query_prefers_postpartum_chunks() -> None:
    results = RAGService(strategy="hybrid").search(
        "What should I track after birth?",
        topic="postpartum",
        journey_stage="postpartum",
        region="UK",
    )
    assert results
    assert results[0].metadata.journey_stage == "postpartum"


def test_hybrid_visit_prep_query_prefers_appointment_prep_chunks() -> None:
    results = RAGService(strategy="hybrid").search(
        "Help me prepare for my midwife check",
        pregnancy_week=20,
        topic="appointment_prep",
        journey_stage="pregnancy",
        region="UK",
    )
    assert results
    assert results[0].metadata.topic == "appointment_prep"


def test_local_vector_returns_relevant_symptom_chunk() -> None:
    results = LocalVectorRetriever(seed_chunks()).retrieve(
        "vomiting nausea affects my sleep",
        context=RetrievalContext(topic="symptoms", urgency="caution", journey_stage="pregnancy", region="UK"),
        limit=5,
    )
    assert results
    assert results[0].metadata.topic == "symptoms"
    assert results[0].metadata.urgency == "caution"


def test_local_vector_urgent_query_stays_metadata_aware_through_rag_service() -> None:
    results = RAGService(strategy="local_vector").search(
        "I have severe headache blurry vision and sudden swelling",
        pregnancy_week=28,
        topic="warning_signs",
        urgency="urgent",
        journey_stage="pregnancy",
        region="UK",
    )
    assert results
    assert results[0].metadata.topic == "warning_signs"
    assert results[0].metadata.urgency == "urgent"


def test_vector_ready_retriever_reports_unavailable() -> None:
    with pytest.raises(NotImplementedError, match="Vector retrieval is intentionally unavailable"):
        VectorReadyRetriever(seed_chunks()).retrieve("appointment", context=RetrievalContext())
