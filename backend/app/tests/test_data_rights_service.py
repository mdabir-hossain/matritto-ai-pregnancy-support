import json
from datetime import date
from pathlib import Path

import pytest
from sqlmodel import Session, select

from app.db.models.analytics_event import AnalyticsEvent
from app.db.models.chat_log import ChatLog
from app.db.models.daily_brief_record import DailyBriefRecord
from app.db.models.daily_checkin import DailyCheckIn
from app.db.models.pregnancy_profile import PregnancyProfile
from app.db.models.symptom_log import SymptomLog
from app.db.models.user_profile import UserProfile
from app.db.models.visit_prep import VisitPrep
from app.db.models.weekly_summary import WeeklySummary
from app.services.data_rights_service import DataRightsService


def test_export_request_can_be_completed_with_redacted_snapshot(db_session: Session) -> None:
    db_session.add(ChatLog(user_id="user-1", message_redacted="email [redacted-email]", response_redacted="safe", safety_route="routine"))
    db_session.add(DailyBriefRecord(user_id="user-1", pregnancy_week=18, trimester=2, stage_summary_redacted="call [redacted-phone]", next_step_redacted="safe", suggested_question_redacted="safe", disclaimer="Educational support only."))
    db_session.commit()

    exports_dir = Path("test_exports")
    service = DataRightsService(db_session, exports_dir=exports_dir)
    record = service.request_data_export("user-1")
    completed = service.complete_data_export(record.id)

    assert completed.status == "completed"
    assert completed.export_path is not None
    export_file = exports_dir / f"matritto_export_user-1_{record.id}.json"
    assert export_file.exists()
    export_data = json.loads(export_file.read_text(encoding="utf-8"))
    assert {
        "user_profile",
        "pregnancy_profile",
        "daily_checkins",
        "symptoms",
        "chat_logs",
        "recommendations",
        "visit_prep",
        "weekly_summaries",
        "consent_records",
    } <= export_data.keys()
    assert export_data["daily_briefs"][0]["stage_summary_redacted"] == "call [redacted-phone]"
    assert "[redacted-email]" in export_data["chat_logs"][0]["message_redacted"]


def test_chat_history_only_deletes_chat_logs_only(db_session: Session) -> None:
    db_session.add(ChatLog(user_id="user-1", message_redacted="safe", response_redacted="safe", safety_route="routine"))
    db_session.add(DailyCheckIn(user_id="user-1", energy_level=3, sleep_quality=3))
    db_session.commit()

    service = DataRightsService(db_session)
    record = service.request_data_deletion("user-1", "chat_history_only")
    completed = service.complete_data_deletion(record.id)

    assert completed.status == "completed"
    assert completed.completed_at is not None
    assert db_session.exec(select(ChatLog).where(ChatLog.user_id == "user-1")).all() == []
    assert len(db_session.exec(select(DailyCheckIn).where(DailyCheckIn.user_id == "user-1")).all()) == 1


def test_analytics_only_deletes_matching_analytics_id(db_session: Session) -> None:
    db_session.add(AnalyticsEvent(analytics_id="user-1", event_name="daily_brief_opened", event_properties_json="{}"))
    db_session.add(AnalyticsEvent(analytics_id="other-user", event_name="daily_brief_opened", event_properties_json="{}"))
    db_session.commit()

    service = DataRightsService(db_session)
    record = service.request_data_deletion("user-1", "analytics_only")
    service.complete_data_deletion(record.id)

    remaining = db_session.exec(select(AnalyticsEvent)).all()
    assert len(remaining) == 1
    assert remaining[0].analytics_id == "other-user"


def test_health_records_only_deletes_health_records(db_session: Session) -> None:
    db_session.add(PregnancyProfile(user_id="user-1", due_date=date(2026, 10, 20), pregnancy_week=18, trimester=2))
    db_session.add(DailyCheckIn(user_id="user-1", energy_level=3, sleep_quality=3))
    db_session.add(SymptomLog(user_id="user-1", symptom="nausea", safety_route="routine"))
    db_session.add(VisitPrep(user_id="user-1", visit_type="midwife"))
    db_session.add(WeeklySummary(user_id="user-1", week_start_date=date(2026, 5, 18), mood_energy_pattern="safe", suggested_focus="safe"))
    db_session.add(ChatLog(user_id="user-1", message_redacted="safe", response_redacted="safe", safety_route="routine"))
    db_session.commit()

    service = DataRightsService(db_session)
    record = service.request_data_deletion("user-1", "health_records_only")
    service.complete_data_deletion(record.id)

    assert db_session.exec(select(PregnancyProfile).where(PregnancyProfile.user_id == "user-1")).all() == []
    assert db_session.exec(select(DailyCheckIn).where(DailyCheckIn.user_id == "user-1")).all() == []
    assert db_session.exec(select(SymptomLog).where(SymptomLog.user_id == "user-1")).all() == []
    assert db_session.exec(select(VisitPrep).where(VisitPrep.user_id == "user-1")).all() == []
    assert db_session.exec(select(WeeklySummary).where(WeeklySummary.user_id == "user-1")).all() == []
    assert len(db_session.exec(select(ChatLog).where(ChatLog.user_id == "user-1")).all()) == 1


def test_full_account_deletes_user_owned_records_except_deletion_lineage(db_session: Session) -> None:
    db_session.add(UserProfile(user_id="user-1", language="en", region="global"))
    db_session.add(ChatLog(user_id="user-1", message_redacted="safe", response_redacted="safe", safety_route="routine"))
    db_session.add(ChatLog(user_id="other-user", message_redacted="safe", response_redacted="safe", safety_route="routine"))
    db_session.commit()

    service = DataRightsService(db_session)
    record = service.request_data_deletion("user-1", "full_account")
    service.complete_data_deletion(record.id)

    assert db_session.exec(select(UserProfile).where(UserProfile.user_id == "user-1")).all() == []
    assert db_session.exec(select(ChatLog).where(ChatLog.user_id == "user-1")).all() == []
    assert len(db_session.exec(select(ChatLog).where(ChatLog.user_id == "other-user")).all()) == 1
    assert service.get_deletion_status(record.id).status == "completed"


def test_invalid_deletion_scope_rejected(db_session: Session) -> None:
    with pytest.raises(ValueError):
        DataRightsService(db_session).request_data_deletion("user-1", "symptom_logs")
