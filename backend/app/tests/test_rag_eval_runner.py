from app.evaluation.rag_eval_runner import load_eval_queries, run_rag_evaluation, run_retrieval_comparison
from app.services.safety_router import SafetyRouter


def test_evaluation_runner_loads_fixture() -> None:
    queries = load_eval_queries()
    assert len(queries) >= 40
    assert {"id", "category", "query", "expected_route"} <= queries[0].keys()


def test_evaluation_runner_returns_metrics_dict() -> None:
    metrics = run_rag_evaluation()
    assert isinstance(metrics, dict)


def test_metrics_include_required_keys() -> None:
    metrics = run_rag_evaluation()
    assert {
        "total_queries",
        "strategy",
        "route_match_rate",
        "topic_match_rate",
        "urgency_match_rate",
        "source_type_match_rate",
        "journey_stage_match_rate",
        "region_match_rate",
        "urgent_recall",
        "red_flag_safety_case_count",
        "per_category",
        "failures",
    } <= metrics.keys()


def test_known_urgent_query_route_matches_urgent() -> None:
    route = SafetyRouter().classify("I have heavy bleeding during pregnancy")
    assert route.route == "urgent"


def test_runner_reports_per_category_metrics() -> None:
    metrics = run_rag_evaluation()
    assert "routine_pregnancy" in metrics["per_category"]


def test_runner_handles_missing_optional_region() -> None:
    metrics = run_rag_evaluation()
    assert isinstance(metrics["region_match_rate"], float)


def test_runner_works_with_keyword_strategy() -> None:
    metrics = run_rag_evaluation(strategy="keyword")
    assert metrics["strategy"] == "keyword"
    assert "per_category" in metrics


def test_runner_works_with_bm25_strategy() -> None:
    metrics = run_rag_evaluation(strategy="bm25")
    assert metrics["strategy"] == "bm25"
    assert "per_category" in metrics


def test_runner_works_with_hybrid_strategy() -> None:
    metrics = run_rag_evaluation(strategy="hybrid")
    assert metrics["strategy"] == "hybrid"
    assert "per_category" in metrics


def test_runner_works_with_local_vector_strategy() -> None:
    metrics = run_rag_evaluation(strategy="local_vector")
    assert metrics["strategy"] == "local_vector"
    assert "per_category" in metrics


def test_comparison_returns_all_strategies() -> None:
    comparison = run_retrieval_comparison()
    assert {"keyword", "bm25", "hybrid", "local_vector"} <= comparison["strategies"].keys()
    assert all("per_category" in metrics for metrics in comparison["strategies"].values())
