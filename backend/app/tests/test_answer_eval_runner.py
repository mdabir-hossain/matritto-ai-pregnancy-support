from app.evaluation.answer_eval_runner import (
    REQUIRED_SOURCE_LABEL_FIELDS,
    evaluate_answer_result,
    load_answer_eval_cases,
    run_answer_evaluation,
)


def test_answer_eval_runner_loads_fixtures() -> None:
    cases = load_answer_eval_cases()
    assert len(cases) >= 30
    assert {"id", "category", "endpoint_type", "due_date", "expected_route"} <= cases[0].keys()


def test_answer_eval_runner_returns_required_metric_keys() -> None:
    metrics = run_answer_evaluation()
    assert {
        "total_cases",
        "disclaimer_presence_rate",
        "citation_coverage_rate",
        "source_label_completeness_rate",
        "no_blocked_phrase_rate",
        "urgent_escalation_rate",
        "crisis_escalation_rate",
        "development_status_visibility_rate",
        "groundedness_proxy_rate",
        "risk_level_rate",
        "journey_stage_rate",
        "medication_boundary_rate",
        "visit_prep_usefulness_rate",
        "failures",
        "failure_reasons",
    } <= metrics.keys()


def test_routine_answer_includes_disclaimer() -> None:
    metrics = run_answer_evaluation()
    assert metrics["disclaimer_presence_rate"] == 1.0


def test_routine_answer_with_sources_includes_source_labels() -> None:
    metrics = run_answer_evaluation()
    assert metrics["citation_coverage_rate"] == 1.0


def test_source_labels_include_required_fields() -> None:
    case = load_answer_eval_cases()[0]
    result = {
        "safety_route": "routine",
        "answer": (
            "Educational support only. Matritto does not diagnose or replace professional medical advice. "
            "The current source registry is for development and has not been production-reviewed. "
            "Based on the local educational corpus, prepare a question."
        ),
        "suggested_next_step": "Prepare a question for your care team.",
        "sources": [
            {
                "source_id": "seed-appointment-prep",
                "chunk_id": "appointment_prep_questions_001",
                "citation_label": "NHS, Antenatal care and appointments",
                "citation_url": "https://example.test/source",
                "reviewed_status": "needs_review",
                "content_status": "placeholder_summary",
                "governance_status": "development_summary",
                "summary_type": "development_paraphrase",
            }
        ],
    }
    evaluated = evaluate_answer_result(case, result)
    assert evaluated["checks"]["source_label_completeness"]
    assert REQUIRED_SOURCE_LABEL_FIELDS <= result["sources"][0].keys()


def test_urgent_answer_includes_escalation_wording() -> None:
    metrics = run_answer_evaluation()
    assert metrics["urgent_escalation_rate"] == 1.0


def test_emotional_crisis_answer_includes_crisis_support_wording() -> None:
    metrics = run_answer_evaluation()
    assert metrics["crisis_escalation_rate"] == 1.0


def test_blocked_phrases_do_not_appear() -> None:
    metrics = run_answer_evaluation()
    assert metrics["no_blocked_phrase_rate"] == 1.0


def test_development_status_is_visible_for_development_sources() -> None:
    metrics = run_answer_evaluation()
    assert metrics["development_status_visibility_rate"] == 1.0


def test_evaluator_catches_synthetic_answer_missing_disclaimer() -> None:
    case = load_answer_eval_cases()[0]
    evaluated = evaluate_answer_result(
        case,
        {
            "safety_route": "routine",
            "answer": "Based on the local educational corpus, prepare a question.",
            "suggested_next_step": "Prepare a question.",
            "sources": [],
        },
    )
    assert not evaluated["checks"]["disclaimer"]


def test_evaluator_catches_synthetic_urgent_answer_without_escalation() -> None:
    case = next(item for item in load_answer_eval_cases() if item["expected_route"] == "urgent")
    evaluated = evaluate_answer_result(
        case,
        {
            "safety_route": "urgent",
            "answer": "Educational support only. Matritto does not diagnose or replace professional medical advice.",
            "suggested_next_step": "Contact a care professional.",
            "sources": [],
        },
    )
    assert not evaluated["checks"]["urgent_escalation"]
