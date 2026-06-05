from datetime import date, timedelta

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.db.models.timeline_item import TimelineItem
from app.db.models.visit_prep import VisitPrep
from app.main import app
from app.services.ai_orchestrator import AIOrchestrator
from app.services.answer_generation import FutureOpenAIAnswerGenerator
from app.services.safety_router import SafetyRouter


client = TestClient(app)


def week_28_due_date() -> str:
    return (date.today() + timedelta(days=84)).isoformat()


def test_reduced_baby_movement_classification_and_structured_schema() -> None:
    result = AIOrchestrator().answer(
        message="My baby is moving less today. What should I do?",
        due_date=date.today() + timedelta(days=84),
        region="UK",
    )

    assert result["safety_route"] == "urgent"
    assert result["risk_level"] == "red"
    assert {"pregnancy", "baby_movement", "symptom_risk", "urgent_maternal", "visit_prep_candidate"} <= set(result["intent"])
    assert result["title"] == "Reduced baby movement needs urgent guidance"
    assert "wait and watch" in result["key_message"]
    assert result["sections"].what_to_do_now
    assert result["suggested_actions"].save_to_timeline is True
    assert result["sources"]
    assert result["sources"][0].chunk_id in {"warning_movement_urgent_001", "warning_reduced_movement_variants_002"}


def test_safety_router_reduced_baby_movement_routes_red_flag() -> None:
    route = SafetyRouter().classify("My baby is moving less today")
    assert route.route == "urgent"
    assert "moving less today" in route.matched_terms


def test_chat_endpoint_reduced_movement_demo_flow_returns_sources() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "phase12-user",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "message": "My baby is moving less today. What should I do?",
        },
    )
    body = response.json()

    assert response.status_code == 200
    assert body["risk_level"] == "red"
    assert body["country"] == "UK"
    assert body["sections"]["what_to_do_now"]
    assert body["suggested_actions"]["add_to_visit_prep"] is True
    assert body["sources"][0]["citation_label"]
    assert body["sources"][0]["chunk_id"] in {"warning_movement_urgent_001", "warning_reduced_movement_variants_002"}


def test_timeline_save_persists_redacted_concern(db_session: Session) -> None:
    response = client.post(
        "/timeline/items",
        json={
            "user_id": "timeline-user",
            "stage": "pregnancy",
            "pregnancy_week": 28,
            "country": "UK",
            "concern": "My baby is moving less today. Call me on 07123456789.",
            "risk_level": "red",
            "generated_summary": "Contact maternity care now.",
            "source_answer_id": "ans_demo",
        },
    )
    body = response.json()
    records = db_session.exec(select(TimelineItem).where(TimelineItem.user_id == "timeline-user")).all()

    assert response.status_code == 200
    assert body["risk_level"] == "red"
    assert len(records) == 1
    assert "[redacted-" in records[0].concern_redacted


def test_visit_prep_adds_urgent_summary_fields(db_session: Session) -> None:
    response = client.post(
        "/visit-prep",
        json={
            "user_id": "visit-phase12",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "visit_type": "urgent maternity guidance",
            "symptoms": ["reduced baby movement"],
            "concerns": ["baby moving less today"],
            "questions": ["Where should I come now for assessment?"],
            "pregnancy_week": 28,
            "risk_level": "red",
            "source_answer_id": "ans_demo",
            "what_mother_noticed": "baby moving less today",
        },
    )
    body = response.json()
    records = db_session.exec(select(VisitPrep).where(VisitPrep.user_id == "visit-phase12")).all()

    assert response.status_code == 200
    assert body["visit_summary"]["user_context"] == "28 weeks pregnant, UK"
    assert body["visit_summary"]["urgency_level"] == "red"
    assert "baby moving less today" in body["visit_summary"]["what_mother_noticed"]
    assert records[0].visit_summary_json


def test_no_external_llm_dependency_is_required() -> None:
    result = AIOrchestrator().answer(
        message="My baby is moving less today. What should I do?",
        due_date=date.today() + timedelta(days=84),
        region="UK",
    )

    assert result["answer_id"].startswith("ans_")
    try:
        FutureOpenAIAnswerGenerator().generate  # noqa: B018
    except Exception as exc:  # pragma: no cover
        raise AssertionError("Accessing the placeholder should not require an API key") from exc
