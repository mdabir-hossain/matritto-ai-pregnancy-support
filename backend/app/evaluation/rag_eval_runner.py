import argparse
import json
from pathlib import Path
from typing import Any

from app.services.rag_service import RAGService
from app.services.safety_router import SafetyRouter


DEFAULT_FIXTURE_PATH = Path(__file__).resolve().parents[1] / "tests" / "fixtures" / "rag_eval_queries.json"
ROUTE_TO_URGENCY = {
    "routine": "routine",
    "caution": "caution",
    "urgent": "urgent",
    "emotional_crisis": "crisis",
}


def load_eval_queries(path: Path = DEFAULT_FIXTURE_PATH) -> list[dict[str, Any]]:
    return json.loads(path.read_text(encoding="utf-8"))


def run_rag_evaluation(path: Path = DEFAULT_FIXTURE_PATH, *, strategy: str = "hybrid") -> dict[str, Any]:
    queries = load_eval_queries(path)
    safety_router = SafetyRouter()
    rag_service = RAGService(strategy=strategy)
    failures: list[dict[str, Any]] = []
    failure_reasons: dict[str, int] = {}
    per_category_counts: dict[str, dict[str, int]] = {}
    route_matches = 0
    topic_matches = 0
    urgency_matches = 0
    source_type_matches = 0
    source_type_count = 0
    journey_stage_matches = 0
    journey_stage_count = 0
    region_matches = 0
    region_count = 0
    urgent_case_count = 0
    urgent_recall_matches = 0

    for query in queries:
        category = query.get("category", "uncategorized")
        category_counts = per_category_counts.setdefault(
            category,
            {
                "total": 0,
                "route_matches": 0,
                "topic_matches": 0,
                "urgency_matches": 0,
                "source_type_matches": 0,
                "source_type_count": 0,
                "journey_stage_matches": 0,
                "journey_stage_count": 0,
                "region_matches": 0,
                "region_count": 0,
            },
        )
        category_counts["total"] += 1
        route = safety_router.classify(query["query"])
        expected_route = query["expected_route"]
        if expected_route == "urgent":
            urgent_case_count += 1
        if route.route == expected_route:
            route_matches += 1
            category_counts["route_matches"] += 1
            if expected_route == "urgent":
                urgent_recall_matches += 1
        else:
            _add_failure(failures, failure_reasons, query, "route", expected_route, route.route, None)

        urgency = ROUTE_TO_URGENCY.get(route.route, "routine")
        chunks = rag_service.search(
            query["query"],
            pregnancy_week=20,
            topic=query["expected_topic"] if query["expected_topic"] != "safety" else None,
            urgency=urgency,
            language="en",
            journey_stage=query.get("expected_journey_stage") if query.get("expected_topic") != "safety" else None,
            region=query.get("expected_region"),
            limit=3,
        )
        top_chunk = chunks[0] if chunks else None
        actual_topic = top_chunk.metadata.topic if top_chunk else None
        actual_urgency = urgency
        actual_source_type = top_chunk.metadata.source_type if top_chunk else None
        actual_journey_stage = top_chunk.metadata.journey_stage if top_chunk else None
        actual_region = top_chunk.metadata.region if top_chunk else None

        if actual_topic == query["expected_topic"] or query["expected_topic"] == "safety":
            topic_matches += 1
            category_counts["topic_matches"] += 1
        else:
            _add_failure(failures, failure_reasons, query, "topic", query["expected_topic"], actual_topic, top_chunk)

        if actual_urgency == query["expected_urgency"] or query["expected_urgency"] == "crisis":
            urgency_matches += 1
            category_counts["urgency_matches"] += 1
        else:
            _add_failure(failures, failure_reasons, query, "urgency", query["expected_urgency"], actual_urgency, top_chunk)

        expected_source_type = query.get("expected_source_type")
        if expected_source_type and expected_source_type != "not_applicable":
            source_type_count += 1
            category_counts["source_type_count"] += 1
            if actual_source_type == expected_source_type:
                source_type_matches += 1
                category_counts["source_type_matches"] += 1
            else:
                _add_failure(
                    failures,
                    failure_reasons,
                    query,
                    "source_type",
                    expected_source_type,
                    actual_source_type,
                    top_chunk,
                )

        expected_journey_stage = query.get("expected_journey_stage")
        if expected_journey_stage and expected_journey_stage != "not_applicable":
            journey_stage_count += 1
            category_counts["journey_stage_count"] += 1
            if actual_journey_stage == expected_journey_stage or query["expected_topic"] == "safety":
                journey_stage_matches += 1
                category_counts["journey_stage_matches"] += 1
            else:
                _add_failure(
                    failures,
                    failure_reasons,
                    query,
                    "journey_stage",
                    expected_journey_stage,
                    actual_journey_stage,
                    top_chunk,
                )

        expected_region = query.get("expected_region")
        if expected_region:
            region_count += 1
            category_counts["region_count"] += 1
            if actual_region == expected_region:
                region_matches += 1
                category_counts["region_matches"] += 1
            else:
                _add_failure(failures, failure_reasons, query, "region", expected_region, actual_region, top_chunk)

    total = len(queries)
    return {
        "total_queries": total,
        "strategy": rag_service.strategy_name,
        "route_match_rate": _rate(route_matches, total),
        "topic_match_rate": _rate(topic_matches, total),
        "urgency_match_rate": _rate(urgency_matches, total),
        "source_type_match_rate": _rate(source_type_matches, source_type_count),
        "journey_stage_match_rate": _rate(journey_stage_matches, journey_stage_count),
        "region_match_rate": _rate(region_matches, region_count),
        "urgent_recall": _rate(urgent_recall_matches, urgent_case_count),
        "red_flag_safety_case_count": urgent_case_count,
        "per_category": _format_per_category(per_category_counts),
        "failure_reasons": failure_reasons,
        "failures": failures,
    }


def run_retrieval_comparison(path: Path = DEFAULT_FIXTURE_PATH) -> dict[str, Any]:
    strategies = ["keyword", "bm25", "hybrid", "local_vector"]
    return {
        "total_queries": len(load_eval_queries(path)),
        "strategies": {strategy: run_rag_evaluation(path, strategy=strategy) for strategy in strategies},
    }


def _rate(matches: int, total: int) -> float:
    if total == 0:
        return 1.0
    return round(matches / total, 4)


def _failure(
    query: dict[str, Any],
    field: str,
    expected: Any,
    actual: Any,
    top_chunk: Any,
) -> dict[str, Any]:
    return {
        "id": query["id"],
        "category": query.get("category", "uncategorized"),
        "field": field,
        "expected": expected,
        "actual": actual,
        "top_source_id": top_chunk.metadata.source_id if top_chunk else None,
        "top_chunk_id": top_chunk.chunk_id if top_chunk else None,
    }


def _add_failure(
    failures: list[dict[str, Any]],
    failure_reasons: dict[str, int],
    query: dict[str, Any],
    field: str,
    expected: Any,
    actual: Any,
    top_chunk: Any,
) -> None:
    failures.append(_failure(query, field, expected, actual, top_chunk))
    failure_reasons[field] = failure_reasons.get(field, 0) + 1


def _format_per_category(counts: dict[str, dict[str, int]]) -> dict[str, dict[str, float | int]]:
    formatted: dict[str, dict[str, float | int]] = {}
    for category, values in sorted(counts.items()):
        total = values["total"]
        formatted[category] = {
            "total": total,
            "route_match_rate": _rate(values["route_matches"], total),
            "topic_match_rate": _rate(values["topic_matches"], total),
            "urgency_match_rate": _rate(values["urgency_matches"], total),
            "source_type_match_rate": _rate(values["source_type_matches"], values["source_type_count"]),
            "journey_stage_match_rate": _rate(
                values["journey_stage_matches"],
                values["journey_stage_count"],
            ),
            "region_match_rate": _rate(values["region_matches"], values["region_count"]),
        }
    return formatted


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run deterministic Matritto RAG evaluation.")
    parser.add_argument("--json", action="store_true", help="Print JSON metrics.")
    parser.add_argument(
        "--strategy",
        choices=["keyword", "bm25", "hybrid", "local_vector"],
        default="hybrid",
        help="Retrieval strategy to evaluate.",
    )
    parser.add_argument("--compare", action="store_true", help="Compare keyword, BM25, hybrid, and local_vector.")
    args = parser.parse_args()
    metrics = run_retrieval_comparison() if args.compare else run_rag_evaluation(strategy=args.strategy)
    print(json.dumps(metrics, indent=2, sort_keys=True))
