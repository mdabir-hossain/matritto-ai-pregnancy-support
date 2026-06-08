from app.services.rag_service import RAGService


def test_mock_rag_retrieval_returns_seed_chunks() -> None:
    results = RAGService().search("appointment questions midwife", pregnancy_week=20, topic="appointment_prep")
    assert results
    assert results[0].metadata.source_id == "seed-appointment-prep"


def test_routine_query_does_not_retrieve_urgent_content_first() -> None:
    results = RAGService().search("What should I ask at an appointment?", pregnancy_week=20, urgency="routine")
    assert results
    assert results[0].metadata.urgency != "urgent"


def test_urgent_query_retrieves_urgent_content() -> None:
    results = RAGService().search(
        "I have heavy bleeding",
        pregnancy_week=20,
        topic="warning_signs",
        urgency="urgent",
    )
    assert results
    assert results[0].metadata.urgency == "urgent"


def test_region_preference_uses_matching_region_when_available() -> None:
    results = RAGService().search(
        "What nutrition questions should I ask?",
        pregnancy_week=20,
        topic="nutrition",
        region="UK",
    )
    assert results
    assert results[0].metadata.region == "UK"


def test_week_relevance_affects_ranking() -> None:
    results = RAGService().search(
        "mid pregnancy scans movement awareness",
        pregnancy_week=20,
        topic="week_guidance",
        region="UK",
    )
    assert results
    assert results[0].chunk_id == "week_guidance_second_trimester_001"


def test_retired_content_is_excluded() -> None:
    results = RAGService().search("week guidance", pregnancy_week=20, limit=20)
    assert results
    assert all(chunk.metadata.content_status != "retired" for chunk in results)


def test_config_selects_keyword_strategy(monkeypatch) -> None:
    from app.core.config import get_settings

    monkeypatch.setenv("RAG_RETRIEVAL_STRATEGY", "keyword")
    get_settings.cache_clear()
    service = RAGService()
    assert service.strategy_name == "keyword"
    get_settings.cache_clear()


def test_config_selects_bm25_strategy(monkeypatch) -> None:
    from app.core.config import get_settings

    monkeypatch.setenv("RAG_RETRIEVAL_STRATEGY", "bm25")
    get_settings.cache_clear()
    service = RAGService()
    assert service.strategy_name == "bm25"
    get_settings.cache_clear()


def test_config_selects_hybrid_strategy(monkeypatch) -> None:
    from app.core.config import get_settings

    monkeypatch.setenv("RAG_RETRIEVAL_STRATEGY", "hybrid")
    get_settings.cache_clear()
    service = RAGService()
    assert service.strategy_name == "hybrid"
    get_settings.cache_clear()


def test_config_selects_local_vector_strategy(monkeypatch) -> None:
    from app.core.config import get_settings

    monkeypatch.setenv("RAG_RETRIEVAL_STRATEGY", "local_vector")
    get_settings.cache_clear()
    service = RAGService()
    assert service.strategy_name == "local_vector"
    get_settings.cache_clear()


def test_default_strategy_remains_hybrid(monkeypatch) -> None:
    from app.core.config import get_settings

    monkeypatch.delenv("RAG_RETRIEVAL_STRATEGY", raising=False)
    get_settings.cache_clear()
    service = RAGService()
    assert service.strategy_name == "hybrid"
    get_settings.cache_clear()


def test_invalid_strategy_falls_back_to_hybrid() -> None:
    service = RAGService(strategy="unknown")
    assert service.strategy_name == "hybrid"
    assert service.strategy_fallback_reason == "Unsupported RAG retrieval strategy 'unknown', using hybrid."
