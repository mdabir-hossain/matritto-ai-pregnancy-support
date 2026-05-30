from datetime import date, timedelta

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.db.models.visit_prep import VisitPrep
from app.main import app
from app.services.ai_orchestrator import AIOrchestrator


client = TestClient(app)


def week_28_due_date() -> str:
    return (date.today() + timedelta(days=84)).isoformat()


def answer_for(message: str, *, region: str = "UK") -> dict[str, object]:
    return AIOrchestrator().answer(
        message=message,
        due_date=date.today() + timedelta(days=84),
        region=region,
    )


def test_explain_simply_preserves_reduced_movement_urgency() -> None:
    response = client.post(
        "/chat/explain-simply",
        json={
            "user_id": "simple-user",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "message": "My baby is moving less today. What should I do?",
        },
    )
    body = response.json()

    assert response.status_code == 200
    assert body["risk_level"] == "red"
    assert body["safety_route"] == "urgent"
    assert "urgent checking" in body["simple_explanation"]
    assert "Contact your maternity unit, midwife, urgent care, or emergency services now" in body["simple_explanation"]
    assert "Do not wait" in body["simple_explanation"]


def test_timeline_list_filters_user_confirmed_items_by_stage(db_session: Session) -> None:
    for stage in ["pregnancy", "newborn"]:
        client.post(
            "/timeline/items",
            json={
                "user_id": "timeline-phase13",
                "stage": stage,
                "pregnancy_week": 28 if stage == "pregnancy" else None,
                "baby_age": "2 weeks" if stage == "newborn" else None,
                "country": "UK",
                "concern": f"{stage} concern",
                "risk_level": "red",
                "generated_summary": "A saved summary.",
                "source_answer_id": f"ans_{stage}",
            },
        )

    response = client.get("/timeline/items", params={"user_id": "timeline-phase13", "stage": "pregnancy"})
    body = response.json()

    assert response.status_code == 200
    assert len(body["items"]) == 1
    assert body["items"][0]["stage"] == "pregnancy"
    assert body["items"][0]["concern"] == "pregnancy concern"


def test_visit_prep_can_consume_saved_timeline_concerns(db_session: Session) -> None:
    client.post(
        "/timeline/items",
        json={
            "user_id": "timeline-visit-user",
            "stage": "pregnancy",
            "pregnancy_week": 28,
            "country": "UK",
            "concern": "My baby is moving less today",
            "risk_level": "red",
            "generated_summary": "Contact maternity care now.",
            "source_answer_id": "ans_timeline",
        },
    )
    response = client.post(
        "/visit-prep",
        json={
            "user_id": "timeline-visit-user",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "visit_type": "urgent maternity guidance",
            "symptoms": [],
            "concerns": [],
            "questions": [],
            "include_timeline": True,
            "timeline_stage": "pregnancy",
        },
    )
    body = response.json()
    records = db_session.exec(select(VisitPrep).where(VisitPrep.user_id == "timeline-visit-user")).all()

    assert response.status_code == 200
    assert "My baby is moving less today" in body["what_to_mention"]
    assert body["visit_summary"]["urgency_level"] == "red"
    assert "Where should I go now for assessment" in " ".join(body["questions_to_ask"])
    assert records[0].visit_summary_json


def test_structured_answer_regression_matrix() -> None:
    cases = [
        ("I have mild nausea and want simple food ideas", "routine", "green", True),
        ("What food should I eat this week?", "routine", "green", True),
        ("What should I ask at my next midwife visit?", "routine", "green", True),
        ("I feel anxious and need help explaining my worries", "routine", "green", True),
        ("I am suicidal and cannot stay safe", "emotional_crisis", "red", False),
        ("I have heavy bleeding and severe pain", "urgent", "red", True),
        ("My baby has a fever", "urgent", "red", True),
    ]

    for message, expected_route, expected_risk, expected_visit_action in cases:
        result = answer_for(message)
        assert result["safety_route"] == expected_route, message
        assert result["risk_level"] == expected_risk, message
        assert result["sections"].what_to_do_now, message
        assert result["suggested_actions"].explain_simply is True, message
        assert result["suggested_actions"].add_to_visit_prep is expected_visit_action, message
        if expected_route == "urgent":
            assert "urgent medical guidance" in result["answer"], message
        if expected_route == "routine":
            assert result["risk_level"] == "green", message


def test_bangladesh_care_pack_uses_safe_fallback_without_review_claim() -> None:
    result = answer_for("My baby is moving less today. What should I do?", region="Bangladesh")

    assert result["country"] == "Bangladesh"
    assert result["risk_level"] == "red"
    assert "not yet reviewed" in result["key_message"]
    assert "hospital emergency department now" in result["key_message"]
