from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def due_date() -> str:
    return (date.today() + timedelta(days=90)).isoformat()


def test_journey_profile_can_be_saved_and_loaded() -> None:
    payload = {
        "user_id": "phase27-profile",
        "display_name": "Ava",
        "due_date": due_date(),
        "journey_stage": "pregnancy",
        "baby_age_months": None,
        "baby_age_weeks": None,
        "language": "en",
        "region": "UK",
        "low_literacy_preference": True,
        "simple_answer_preference": True,
    }
    save_response = client.post("/onboarding/profile", json=payload)
    assert save_response.status_code == 200
    saved = save_response.json()
    assert saved["journey_stage"] == "pregnancy"
    assert saved["region"] == "UK"
    assert saved["low_literacy_preference"] is True
    assert "not real authentication" in saved["prototype_scope_note"]

    load_response = client.get("/onboarding/profile/phase27-profile")
    assert load_response.status_code == 200
    loaded = load_response.json()
    assert loaded["user_id"] == "phase27-profile"
    assert loaded["display_name"] == "Ava"
    assert loaded["simple_answer_preference"] is True
    assert isinstance(loaded["pregnancy_week"], int)


def test_missing_journey_profile_returns_404() -> None:
    response = client.get("/onboarding/profile/missing-phase27-profile")
    assert response.status_code == 404


def test_visit_prep_accepts_answer_and_follow_up_context() -> None:
    response = client.post(
        "/visit-prep",
        json={
            "user_id": "phase27-visit",
            "due_date": due_date(),
            "language": "en",
            "region": "UK",
            "visit_type": "care-team conversation",
            "symptoms": ["reduced baby movement"],
            "concerns": ["My baby is moving less today"],
            "questions": ["Where should I go now?"],
            "journey_stage": "pregnancy",
            "symptom_categories": ["baby_movement"],
            "follow_up_context": "Follow-up answer: movements changed this morning; severity severe.",
            "context_summary": "Context from guided follow-up, metadata only.",
            "practical_next_step": "Call the maternity unit now.",
            "what_to_tell_care_team": "I am 28 weeks pregnant and movements changed this morning.",
            "pregnancy_week": 28,
            "risk_level": "red",
            "source_answer_id": "ans_phase27",
        },
    )
    assert response.status_code == 200
    summary = response.json()["visit_summary"]
    assert summary["urgency_level"] == "red"
    assert summary["source_answer_id"] == "ans_phase27"
    assert "Follow-up answer" in summary["follow_up_context"]
    assert summary["symptom_categories"] == "baby movement"
    assert summary["practical_next_step"] == "Call the maternity unit now."
    assert "urgent/red" in summary["what_to_tell_care_team"]
