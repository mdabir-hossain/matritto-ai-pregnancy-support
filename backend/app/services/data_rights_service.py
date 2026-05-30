import json
from datetime import datetime
from pathlib import Path
from typing import Any

from sqlmodel import Session, select

from app.core.config import get_settings
from app.db.models.analytics_event import AnalyticsEvent
from app.db.models.chat_log import ChatLog
from app.db.models.consent_record import ConsentRecord
from app.db.models.daily_brief_record import DailyBriefRecord
from app.db.models.daily_checkin import DailyCheckIn
from app.db.models.data_deletion_request import DataDeletionRequest
from app.db.models.data_export_request import DataExportRequest
from app.db.models.pregnancy_profile import PregnancyProfile
from app.db.models.recommendation_event import RecommendationEvent
from app.db.models.symptom_log import SymptomLog
from app.db.models.timeline_item import TimelineItem
from app.db.models.user_profile import UserProfile
from app.db.models.visit_prep import VisitPrep
from app.db.models.weekly_summary import WeeklySummary


VALID_DELETION_SCOPES = {"full_account", "health_records_only", "chat_history_only", "analytics_only"}


class DataRightsService:
    def __init__(self, session: Session, exports_dir: Path | None = None) -> None:
        self.session = session
        self.exports_dir = exports_dir or get_settings().local_exports_dir

    def request_data_export(self, user_id: str) -> DataExportRequest:
        record = DataExportRequest(user_id=user_id, status="requested")
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def get_export_status(self, request_id: int) -> DataExportRequest | None:
        return self.session.get(DataExportRequest, request_id)

    def complete_data_export(self, request_id: int) -> DataExportRequest:
        record = self.session.get(DataExportRequest, request_id)
        if record is None:
            raise ValueError("Export request not found")
        snapshot = self.generate_export_snapshot(record.user_id)
        self.exports_dir.mkdir(parents=True, exist_ok=True)
        export_path = self.exports_dir / f"matritto_export_{record.user_id}_{record.id}.json"
        export_path.write_text(json.dumps(snapshot, indent=2, sort_keys=True, default=str), encoding="utf-8")
        record.status = "completed"
        record.completed_at = datetime.utcnow()
        record.export_path = str(export_path)
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def generate_export_snapshot(self, user_id: str) -> dict[str, Any]:
        return {
            "user_profile": [self._dump(item) for item in self._all(UserProfile, user_id=user_id)],
            "pregnancy_profile": [self._dump(item) for item in self._all(PregnancyProfile, user_id=user_id)],
            "daily_checkins": [self._dump(item) for item in self._all(DailyCheckIn, user_id=user_id)],
            "symptoms": [self._dump(item) for item in self._all(SymptomLog, user_id=user_id)],
            "timeline_items": [self._dump(item) for item in self._all(TimelineItem, user_id=user_id)],
            "chat_logs": [self._dump(item) for item in self._all(ChatLog, user_id=user_id)],
            "recommendations": [self._dump(item) for item in self._all(RecommendationEvent, user_id=user_id)],
            "daily_briefs": [self._dump(item) for item in self._all(DailyBriefRecord, user_id=user_id)],
            "visit_prep": [self._dump(item) for item in self._all(VisitPrep, user_id=user_id)],
            "weekly_summaries": [self._dump(item) for item in self._all(WeeklySummary, user_id=user_id)],
            "consent_records": [self._dump(item) for item in self._all(ConsentRecord, user_id=user_id)],
        }

    def request_data_deletion(self, user_id: str, deletion_scope: str) -> DataDeletionRequest:
        if deletion_scope not in VALID_DELETION_SCOPES:
            raise ValueError(f"Unsupported deletion scope: {deletion_scope}")
        record = DataDeletionRequest(user_id=user_id, deletion_scope=deletion_scope, status="requested")
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def get_deletion_status(self, request_id: int) -> DataDeletionRequest | None:
        return self.session.get(DataDeletionRequest, request_id)

    def complete_data_deletion(self, request_id: int) -> DataDeletionRequest:
        record = self.session.get(DataDeletionRequest, request_id)
        if record is None:
            raise ValueError("Deletion request not found")
        self._apply_deletion_scope(user_id=record.user_id, scope=record.deletion_scope)
        record.status = "completed"
        record.completed_at = datetime.utcnow()
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def _apply_deletion_scope(self, *, user_id: str, scope: str) -> None:
        if scope == "chat_history_only":
            self._delete_user_rows(ChatLog, user_id)
        elif scope == "analytics_only":
            self._delete_analytics_rows(user_id)
        elif scope == "health_records_only":
            self._delete_health_rows(user_id)
        elif scope == "full_account":
            self._delete_health_rows(user_id)
            self._delete_user_rows(ChatLog, user_id)
            self._delete_user_rows(RecommendationEvent, user_id)
            self._delete_user_rows(ConsentRecord, user_id)
            self._delete_user_rows(UserProfile, user_id)
            self._delete_analytics_rows(user_id)
        else:
            raise ValueError(f"Unsupported deletion scope: {scope}")

    def _delete_health_rows(self, user_id: str) -> None:
        for model in [PregnancyProfile, DailyCheckIn, SymptomLog, TimelineItem, DailyBriefRecord, VisitPrep, WeeklySummary]:
            self._delete_user_rows(model, user_id)

    def _delete_user_rows(self, model: type[Any], user_id: str) -> None:
        for item in self._all(model, user_id=user_id):
            self.session.delete(item)
        self.session.flush()

    def _delete_analytics_rows(self, analytics_id: str) -> None:
        statement = select(AnalyticsEvent).where(AnalyticsEvent.analytics_id == analytics_id)
        for item in self.session.exec(statement).all():
            self.session.delete(item)
        self.session.flush()

    def _all(self, model: type[Any], *, user_id: str) -> list[Any]:
        statement = select(model).where(model.user_id == user_id)
        return list(self.session.exec(statement).all())

    def _dump(self, item: Any) -> dict[str, Any]:
        return item.model_dump()
