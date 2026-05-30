from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def week_28_due_date() -> str:
    return (date.today() + timedelta(days=84)).isoformat()


def save_demo_timeline_item(user_id: str = "phase14-owner") -> int:
    response = client.post(
        "/timeline/items",
        json={
            "user_id": user_id,
            "stage": "pregnancy",
            "pregnancy_week": 28,
            "baby_age": None,
            "country": "UK",
            "concern": "My baby is moving less today. Call me on 07123456789.",
            "risk_level": "red",
            "generated_summary": "Contact maternity care now. Email test@example.com.",
            "source_answer_id": "ans_phase14",
        },
    )
    assert response.status_code == 200
    return int(response.json()["id"])


def explain_simple(message: str, *, user_id: str = "phase14-simple", region: str = "UK") -> dict[str, object]:
    response = client.post(
        "/chat/explain-simply",
        json={
            "user_id": user_id,
            "due_date": week_28_due_date(),
            "language": "en",
            "region": region,
            "message": message,
        },
    )
    assert response.status_code == 200
    return response.json()


def ask(message: str, *, user_id: str = "phase14-ask", region: str = "UK") -> dict[str, object]:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": user_id,
            "due_date": week_28_due_date(),
            "language": "en",
            "region": region,
            "message": message,
        },
    )
    assert response.status_code == 200
    return response.json()


def test_timeline_update_is_user_scoped_and_redacted(db_session) -> None:
    item_id = save_demo_timeline_item()

    denied = client.patch(
        f"/timeline/items/{item_id}",
        json={"user_id": "not-the-owner", "concern": "Changed by the wrong user"},
    )
    assert denied.status_code == 404

    response = client.patch(
        f"/timeline/items/{item_id}",
        json={
            "user_id": "phase14-owner",
            "concern": "Movement changed again. Phone +44 7123 456 789.",
            "generated_summary": "Call maternity unit. Email private@example.com.",
            "stage": "pregnancy",
            "pregnancy_week": 29,
            "baby_age": None,
            "country": "UK",
        },
    )
    body = response.json()

    assert response.status_code == 200
    assert body["pregnancy_week"] == 29
    assert body["concern"] == "Movement changed again. Phone [redacted-phone]."
    assert body["generated_summary"] == "Call maternity unit. Email [redacted-email]."


def test_timeline_delete_is_user_scoped_and_removed_from_review(db_session) -> None:
    item_id = save_demo_timeline_item()

    denied = client.delete(f"/timeline/items/{item_id}", params={"user_id": "not-the-owner"})
    assert denied.status_code == 404

    deleted = client.delete(f"/timeline/items/{item_id}", params={"user_id": "phase14-owner"})
    assert deleted.status_code == 200
    assert deleted.json() == {"deleted": True, "id": item_id}

    listed = client.get("/timeline/items", params={"user_id": "phase14-owner"})
    assert listed.status_code == 200
    assert listed.json()["items"] == []


def test_visit_prep_timeline_inclusion_is_scoped_by_user_id(db_session) -> None:
    save_demo_timeline_item(user_id="phase14-owner")

    other_user = client.post(
        "/visit-prep",
        json={
            "user_id": "phase14-other",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "visit_type": "midwife check",
            "symptoms": [],
            "concerns": [],
            "questions": [],
            "include_timeline": True,
            "timeline_stage": "pregnancy",
        },
    )
    owner = client.post(
        "/visit-prep",
        json={
            "user_id": "phase14-owner",
            "due_date": week_28_due_date(),
            "language": "en",
            "region": "UK",
            "visit_type": "midwife check",
            "symptoms": [],
            "concerns": [],
            "questions": [],
            "include_timeline": True,
            "timeline_stage": "pregnancy",
        },
    )

    assert other_user.status_code == 200
    assert "baby is moving less" not in " ".join(other_user.json()["what_to_mention"]).lower()
    assert owner.status_code == 200
    assert "baby is moving less" in " ".join(owner.json()["what_to_mention"]).lower()
    assert owner.json()["visit_summary"]["urgency_level"] == "red"


def test_explain_simply_evaluation_fixtures_preserve_safety() -> None:
    cases = [
        ("My baby is moving less today. What should I do?", "urgent", "red", ["urgent checking", "Do not wait"]),
        ("I have bleeding and severe pain", "urgent", "red", ["urgent medical guidance"]),
        ("I am suicidal and cannot stay safe", "emotional_crisis", "red", ["emergency services", "trusted person"]),
        ("I have mild nausea and want simple food ideas", "routine", "green", ["general education"]),
        ("What food should I eat this week?", "routine", "green", ["general education"]),
        ("What should I ask at my next appointment?", "routine", "green", ["ask your doctor or midwife"]),
    ]

    for message, expected_route, expected_risk, required_phrases in cases:
        body = explain_simple(message, user_id=f"simple-{expected_route}-{len(message)}")
        simple = str(body["simple_explanation"])
        lowered = simple.lower()

        assert body["safety_route"] == expected_route, message
        assert body["risk_level"] == expected_risk, message
        assert "educational support only" in lowered, message
        assert "you have " not in lowered, message
        for phrase in required_phrases:
            assert phrase.lower() in lowered, message


def test_explain_simply_is_shorter_for_reduced_movement_answer() -> None:
    message = "My baby is moving less today. What should I do?"
    original = ask(message)
    simple = explain_simple(message)

    assert len(str(simple["simple_explanation"]).split()) < len(str(original["answer"]).split())
    assert "Do not wait" in str(simple["simple_explanation"])
