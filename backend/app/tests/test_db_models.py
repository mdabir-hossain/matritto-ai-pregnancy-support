from datetime import date

from sqlmodel import Session, SQLModel

from app.db.models.analytics_event import AnalyticsEvent
from app.db.models.chat_log import ChatLog
from app.db.models.consent_record import ConsentRecord
from app.db.models.daily_checkin import DailyCheckIn
from app.db.models.data_deletion_request import DataDeletionRequest
from app.db.models.data_export_request import DataExportRequest
from app.db.models.pregnancy_profile import PregnancyProfile
from app.db.models.rag_source import RAGSource
from app.db.models.recommendation_event import RecommendationEvent
from app.db.models.retrieved_chunk import RetrievedChunkRecord
from app.db.models.safety_route import SafetyRouteRecord
from app.db.models.symptom_log import SymptomLog
from app.db.models.timeline_item import TimelineItem
from app.db.models.user_profile import UserProfile
from app.db.models.visit_prep import VisitPrep
from app.db.models.weekly_summary import WeeklySummary


def test_all_phase3_models_are_registered() -> None:
    table_names = set(SQLModel.metadata.tables)
    assert {
        "userprofile",
        "pregnancyprofile",
        "dailycheckin",
        "symptomlog",
        "chatlog",
        "recommendationevent",
        "ragsource",
        "retrievedchunkrecord",
        "safetyrouterecord",
        "timelineitem",
        "visitprep",
        "weeklysummary",
        "consentrecord",
        "dataexportrequest",
        "datadeletionrequest",
        "analyticsevent",
    } <= table_names


def test_model_records_can_be_created(db_session: Session) -> None:
    records = [
        UserProfile(user_id="user-1"),
        PregnancyProfile(user_id="user-1", due_date=date.today(), pregnancy_week=20, trimester=2),
        DailyCheckIn(user_id="user-1", energy_level=3, sleep_quality=3),
        SymptomLog(user_id="user-1", symptom="nausea", safety_route="routine"),
        ChatLog(user_id="user-1", message_redacted="hello", response_redacted="response", safety_route="routine"),
        RecommendationEvent(user_id="user-1", recommendation_id="rec-1", title="Title", reason="Reason", priority="low"),
        RAGSource(
            source_id="source-1",
            title="Title",
            source_type="matritto_summary",
            evidence_level="placeholder",
            journey_stage="pregnancy",
            topic="topic",
            urgency="routine",
            language="en",
            region="global",
            citation="citation",
            reviewed_status="placeholder",
        ),
        RetrievedChunkRecord(chunk_id="chunk-1", source_id="source-1", text_preview="preview", score=0.5),
        SafetyRouteRecord(user_id="user-1", route="routine", reason="reason", recommended_action="action"),
        TimelineItem(
            user_id="user-1",
            stage="pregnancy",
            country="UK",
            concern_redacted="concern",
            risk_level="red",
            generated_summary_redacted="summary",
            source_answer_id="ans_demo",
        ),
        VisitPrep(user_id="user-1", visit_type="doctor visit"),
        WeeklySummary(user_id="user-1", week_start_date=date.today(), mood_energy_pattern="shared", suggested_focus="focus"),
        ConsentRecord(user_id="user-1", consent_type="analytics", status="granted", version="v1"),
        DataExportRequest(user_id="user-1"),
        DataDeletionRequest(user_id="user-1", deletion_scope="full_account"),
        AnalyticsEvent(analytics_id="analytics-1", event_name="event"),
    ]
    db_session.add_all(records)
    db_session.commit()
    assert all(record.id is not None for record in records)
