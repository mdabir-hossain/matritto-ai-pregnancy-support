import json
from datetime import date, timedelta

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.db.models.daily_brief_record import DailyBriefRecord
from app.db.models.visit_prep import VisitPrep
from app.db.models.weekly_summary import WeeklySummary
from app.main import app

client = TestClient(app)


def due_date() -> str:
    return (date.today() + timedelta(days=140)).isoformat()


def base_payload(user_id: str = "phase8-user") -> dict[str, object]:
    return {"user_id": user_id, "due_date": due_date(), "language": "en", "region": "global"}


def test_consent_grant_revoke_list_and_active_check(db_session: Session) -> None:
    grant = client.post(
        "/privacy/consent/grant",
        json={"user_id": "consent-user", "consent_type": "analytics", "version": "v1"},
    )
    assert grant.status_code == 200
    assert grant.json()["status"] == "granted"

    active = client.get("/privacy/consent/consent-user/analytics")
    assert active.status_code == 200
    assert active.json()["active"] is True

    revoke = client.post(
        "/privacy/consent/revoke",
        json={"user_id": "consent-user", "consent_type": "analytics"},
    )
    assert revoke.status_code == 200
    assert revoke.json()["status"] == "revoked"

    inactive = client.get("/privacy/consent/consent-user/analytics")
    assert inactive.status_code == 200
    assert inactive.json()["active"] is False

    listed = client.get("/privacy/consent/consent-user")
    assert listed.status_code == 200
    assert listed.json()["active_consents"] == []


def test_daily_brief_persists_redacted_record_and_shape(db_session: Session) -> None:
    response = client.post(
        "/daily-brief",
        json={
            **base_payload("brief-user"),
            "symptoms": ["fatigue 555-123-4567"],
            "mood": "okay",
            "energy_level": 3,
            "sleep_quality": 3,
        },
    )
    assert response.status_code == 200
    assert {"stage_summary", "next_step", "suggested_question", "disclaimer"} <= response.json()["brief"].keys()

    records = db_session.exec(select(DailyBriefRecord).where(DailyBriefRecord.user_id == "brief-user")).all()
    assert len(records) == 1
    assert "[redacted-phone]" in records[0].stage_summary_redacted
    assert "555-123-4567" not in records[0].stage_summary_redacted


def test_visit_prep_persists_redacted_json_and_shape(db_session: Session) -> None:
    response = client.post(
        "/visit-prep",
        json={
            **base_payload("visit-user"),
            "visit_type": "midwife check",
            "symptoms": ["nausea"],
            "concerns": ["call me at 555-123-4567"],
        },
    )
    assert response.status_code == 200
    assert {"what_to_mention", "questions_to_ask", "preparation_reminders"} <= response.json().keys()

    records = db_session.exec(select(VisitPrep).where(VisitPrep.user_id == "visit-user")).all()
    assert len(records) == 1
    stored_mentions = json.loads(records[0].what_to_mention_json)
    assert any("[redacted-phone]" in item for item in stored_mentions)
    assert "555-123-4567" not in records[0].what_to_mention_json


def test_weekly_summary_persists_redacted_record_and_shape(db_session: Session) -> None:
    response = client.post(
        "/weekly-summary",
        json={
            **base_payload("weekly-user"),
            "week_start_date": "2026-05-18",
            "symptoms": ["headache 123456789"],
            "moods": ["okay"],
            "energy_levels": [3],
            "completed_actions": ["emailed ava@example.com"],
        },
    )
    assert response.status_code == 200
    assert {"symptom_summary", "mood_energy_pattern", "completed_actions_summary", "suggested_focus"} <= response.json().keys()

    records = db_session.exec(select(WeeklySummary).where(WeeklySummary.user_id == "weekly-user")).all()
    assert len(records) == 1
    assert records[0].week_start_date.isoformat() == "2026-05-18"
    assert "[redacted-id]" in records[0].symptoms_json
    assert "[redacted-email]" in records[0].completed_actions_json
