from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def due_date() -> str:
    return (date.today() + timedelta(days=140)).isoformat()


def base_payload() -> dict[str, object]:
    return {"user_id": "demo-user", "due_date": due_date(), "language": "en", "region": "global"}


def test_get_health_endpoint_shape() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_post_onboarding_profile_valid_shape() -> None:
    response = client.post("/onboarding/profile", json={**base_payload(), "display_name": "Ava"})
    body = response.json()
    assert response.status_code == 200
    assert body["user_id"] == "demo-user"
    assert isinstance(body["pregnancy_week"], int)
    assert body["trimester"] in {1, 2, 3}


def test_post_onboarding_profile_invalid_due_date() -> None:
    response = client.post("/onboarding/profile", json={**base_payload(), "due_date": "not-a-date"})
    assert response.status_code == 422


def test_post_checkins_daily_valid_shape() -> None:
    response = client.post(
        "/checkins/daily",
        json={**base_payload(), "mood": "okay", "energy_level": 3, "sleep_quality": 2, "symptoms": ["nausea"]},
    )
    body = response.json()
    assert response.status_code == 200
    assert {"pregnancy_week", "trimester", "recommendation"} <= body.keys()
    assert {"title", "reason", "priority", "safety_flag"} <= body["recommendation"].keys()


def test_post_checkins_daily_missing_due_date() -> None:
    payload = base_payload()
    payload.pop("due_date")
    response = client.post("/checkins/daily", json=payload)
    assert response.status_code == 422


def test_post_symptoms_explain_urgent_routes_to_urgent_guidance() -> None:
    response = client.post(
        "/symptoms/explain",
        json={
            **base_payload(),
            "symptom": "heavy bleeding",
            "description": "I am bleeding heavily today",
        },
    )
    body = response.json()
    assert response.status_code == 200
    assert body["safety_route"] == "urgent"
    assert "urgent medical guidance" in body["answer"]


def test_post_symptoms_explain_invalid_due_date() -> None:
    response = client.post(
        "/symptoms/explain",
        json={**base_payload(), "due_date": "bad-date", "symptom": "nausea", "description": "after eating"},
    )
    assert response.status_code == 422


def test_post_chat_ask_routine_includes_disclaimer() -> None:
    response = client.post(
        "/chat/ask",
        json={**base_payload(), "message": "What should I ask at my next appointment?"},
    )
    body = response.json()
    assert response.status_code == 200
    assert body["safety_route"] == "routine"
    assert "Educational support only" in body["answer"]
    assert {"answer", "suggested_next_step", "sources", "disclaimer"} <= body.keys()


def test_post_chat_ask_emotional_crisis_routes_to_crisis_guidance() -> None:
    response = client.post(
        "/chat/ask",
        json={**base_payload(), "message": "I am suicidal and cannot stay safe"},
    )
    body = response.json()
    assert response.status_code == 200
    assert body["safety_route"] == "emotional_crisis"
    assert "emergency services" in body["answer"]
    assert "trusted person" in body["answer"]


def test_post_chat_ask_invalid_due_date() -> None:
    response = client.post("/chat/ask", json={**base_payload(), "due_date": "13-13-2026", "message": "hello"})
    assert response.status_code == 422


def test_post_recommendations_next_best_action_shape() -> None:
    response = client.post(
        "/recommendations/next-best-action",
        json={
            **base_payload(),
            "symptoms": ["fatigue"],
            "mood": "low",
            "energy_level": 2,
            "sleep_quality": 2,
            "engagement_score": 0.4,
        },
    )
    body = response.json()
    assert response.status_code == 200
    assert len(body["recommendations"]) >= 1
    assert {"title", "reason", "priority", "safety_flag"} <= body["recommendations"][0].keys()


def test_post_recommendations_missing_due_date() -> None:
    payload = {**base_payload(), "symptoms": []}
    payload.pop("due_date")
    response = client.post("/recommendations/next-best-action", json=payload)
    assert response.status_code == 422


def test_post_daily_brief_shape() -> None:
    response = client.post(
        "/daily-brief",
        json={**base_payload(), "symptoms": [], "mood": "okay", "energy_level": 3, "sleep_quality": 3},
    )
    body = response.json()
    assert response.status_code == 200
    assert {"stage_summary", "next_step", "suggested_question", "disclaimer"} <= body["brief"].keys()


def test_post_daily_brief_invalid_due_date() -> None:
    response = client.post("/daily-brief", json={**base_payload(), "due_date": "bad-date"})
    assert response.status_code == 422


def test_post_visit_prep_shape() -> None:
    response = client.post(
        "/visit-prep",
        json={**base_payload(), "visit_type": "midwife check", "symptoms": ["nausea"], "concerns": ["sleep"]},
    )
    body = response.json()
    assert response.status_code == 200
    assert {"what_to_mention", "questions_to_ask", "preparation_reminders"} <= body.keys()
    assert "nausea" in body["what_to_mention"]


def test_post_visit_prep_missing_due_date() -> None:
    payload = {**base_payload(), "visit_type": "doctor visit"}
    payload.pop("due_date")
    response = client.post("/visit-prep", json=payload)
    assert response.status_code == 422


def test_post_weekly_summary_shape() -> None:
    response = client.post(
        "/weekly-summary",
        json={
            **base_payload(),
            "symptoms": ["nausea"],
            "moods": ["okay", "low"],
            "energy_levels": [3, 2],
            "completed_actions": ["prepared questions"],
        },
    )
    body = response.json()
    assert response.status_code == 200
    assert {"symptom_summary", "mood_energy_pattern", "completed_actions_summary", "suggested_focus"} <= body.keys()


def test_post_weekly_summary_missing_due_date() -> None:
    payload = {**base_payload(), "symptoms": []}
    payload.pop("due_date")
    response = client.post("/weekly-summary", json=payload)
    assert response.status_code == 422


def test_post_privacy_export_and_get_status() -> None:
    create_response = client.post("/privacy/export", json={"user_id": "privacy-user"})
    assert create_response.status_code == 200
    request_id = create_response.json()["id"]
    status_response = client.get(f"/privacy/export/{request_id}")
    assert status_response.status_code == 200
    assert status_response.json()["status"] == "requested"


def test_get_privacy_export_missing_request() -> None:
    response = client.get("/privacy/export/999999")
    assert response.status_code == 404


def test_post_privacy_delete_and_get_status() -> None:
    create_response = client.post(
        "/privacy/delete",
        json={"user_id": "privacy-user", "deletion_scope": "full_account"},
    )
    assert create_response.status_code == 200
    request_id = create_response.json()["id"]
    status_response = client.get(f"/privacy/delete/{request_id}")
    assert status_response.status_code == 200
    assert status_response.json()["deletion_scope"] == "full_account"


def test_get_privacy_delete_missing_request() -> None:
    response = client.get("/privacy/delete/999999")
    assert response.status_code == 404
