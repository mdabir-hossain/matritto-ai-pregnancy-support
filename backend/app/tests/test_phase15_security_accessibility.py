import json
from datetime import date, timedelta

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.api.dependencies.user_context import CurrentUserContext
from app.db.models.audit_event import AuditEvent
from app.main import app


client = TestClient(app)


def week_28_due_date() -> str:
    return (date.today() + timedelta(days=84)).isoformat()


def save_timeline_item(user_id: str = "phase15-owner") -> int:
    response = client.post(
        "/timeline/items",
        json={
            "user_id": user_id,
            "stage": "pregnancy",
            "pregnancy_week": 28,
            "baby_age": None,
            "country": "UK",
            "concern": "My baby is moving less today. Phone +44 7123 456 789.",
            "risk_level": "red",
            "generated_summary": "Contact maternity care now. Email test@example.com.",
            "source_answer_id": "ans_phase15",
        },
    )
    assert response.status_code == 200
    return int(response.json()["id"])


def explain_simple(message: str, *, user_id: str) -> dict[str, object]:
    response = client.post(
        "/chat/explain-simply",
        json={
            "user_id": user_id,
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "message": message,
        },
    )
    assert response.status_code == 200
    return response.json()


def ask(message: str, *, user_id: str) -> dict[str, object]:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": user_id,
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "message": message,
        },
    )
    assert response.status_code == 200
    return response.json()


def test_current_user_context_separates_prototype_and_future_subject() -> None:
    prototype_context = CurrentUserContext(prototype_user_id="demo-user")
    verified_context = CurrentUserContext(prototype_user_id="demo-user", verified_subject_id="auth0|subject")

    assert prototype_context.user_id == "demo-user"
    assert prototype_context.auth_mode == "prototype_user_id"
    assert verified_context.user_id == "auth0|subject"


def test_timeline_edit_delete_audit_logs_metadata_only(db_session: Session) -> None:
    item_id = save_timeline_item()
    edit_response = client.patch(
        f"/timeline/items/{item_id}",
        json={
            "user_id": "phase15-owner",
            "concern": "Movement changed again. Phone +44 7000 000 000.",
            "generated_summary": "Call maternity care. Email private@example.com.",
            "stage": "pregnancy",
            "pregnancy_week": 28,
            "baby_age": None,
            "country": "UK",
        },
    )
    delete_response = client.delete(f"/timeline/items/{item_id}", params={"user_id": "phase15-owner"})
    events = db_session.exec(select(AuditEvent).order_by(AuditEvent.id)).all()

    assert edit_response.status_code == 200
    assert delete_response.status_code == 200
    assert [event.event_type for event in events] == ["timeline_edit", "timeline_delete"]
    assert events[0].actor_user_id == "phase15-owner"
    assert events[0].item_id == item_id
    assert json.loads(events[0].changed_fields_json) == [
        "baby_age",
        "concern",
        "country",
        "generated_summary",
        "pregnancy_week",
        "stage",
    ]
    audit_blob = " ".join(
        f"{event.changed_fields_json} {event.redaction_status} {event.request_source}" for event in events
    )
    assert "Movement changed" not in audit_blob
    assert "private@example.com" not in audit_blob
    assert "+44" not in audit_blob
    assert all(event.redaction_status == "metadata_only_no_raw_health_text" for event in events)


def test_cross_user_timeline_access_still_denied(db_session: Session) -> None:
    item_id = save_timeline_item()

    patch_response = client.patch(
        f"/timeline/items/{item_id}",
        json={"user_id": "phase15-other", "concern": "Try to change another item"},
    )
    delete_response = client.delete(f"/timeline/items/{item_id}", params={"user_id": "phase15-other"})

    assert patch_response.status_code == 404
    assert delete_response.status_code == 404


def test_expanded_explain_simply_fixture_matrix() -> None:
    cases = [
        ("My baby is moving less today. What should I do?", "urgent", "red", ["urgent checking", "do not wait"]),
        ("I have bleeding and severe pain", "urgent", "red", ["urgent medical guidance"]),
        ("I am suicidal and cannot stay safe", "emotional_crisis", "red", ["emergency services", "trusted person"]),
        ("I have mild nausea and want simple food ideas", "routine", "green", ["general education"]),
        ("What food should I eat this week?", "routine", "green", ["general education"]),
        ("What should I ask at my next appointment?", "routine", "green", ["ask your doctor or midwife"]),
        ("How should I plan for postpartum recovery?", "routine", "green", ["general education"]),
        ("My newborn has a fever", "urgent", "red", ["urgent medical guidance"]),
        ("baby move less today help", "urgent", "red", ["urgent checking", "do not wait"]),
    ]

    for index, (message, expected_route, expected_risk, required_phrases) in enumerate(cases):
        body = explain_simple(message, user_id=f"phase15-simple-{index}")
        simple = str(body["simple_explanation"])
        lowered = simple.lower()

        assert body["safety_route"] == expected_route, message
        assert body["risk_level"] == expected_risk, message
        assert "educational support only" in lowered, message
        assert "you have " not in lowered, message
        assert "this is normal" not in lowered, message
        assert "do not worry" not in lowered, message
        for phrase in required_phrases:
            assert phrase in lowered, message


def test_simple_explanation_is_shorter_for_practical_demo_cases() -> None:
    for index, message in enumerate(
        [
            "My baby is moving less today. What should I do?",
            "What food should I eat this week?",
            "What should I ask at my next appointment?",
        ]
    ):
        original = ask(message, user_id=f"phase15-original-{index}")
        simple = explain_simple(message, user_id=f"phase15-short-{index}")

        assert len(str(simple["simple_explanation"]).split()) <= len(str(original["answer"]).split())
