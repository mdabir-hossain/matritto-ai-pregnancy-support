import json
from typing import Any

from sqlmodel import Session

from app.db.models.analytics_event import AnalyticsEvent


BLOCKED_ANALYTICS_KEYS = {
    "symptom",
    "symptoms",
    "notes",
    "message",
    "free_text",
    "diagnosis",
    "medication",
    "condition",
    "conditions",
    "medical_condition",
    "health_note",
    "raw_text",
    "prompt",
    "response",
}

ALLOWED_EVENT_NAMES = {
    "daily_brief_opened",
    "recommendation_viewed",
    "visit_prep_opened",
    "weekly_summary_opened",
    "consent_updated",
    "export_requested",
    "delete_requested",
}


class AnalyticsService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def record_event(self, *, analytics_id: str, event_name: str, properties: dict[str, Any]) -> AnalyticsEvent:
        if event_name not in ALLOWED_EVENT_NAMES:
            raise ValueError(f"Unsupported analytics event name: {event_name}")
        blocked = self._blocked_property_paths(properties)
        if blocked:
            blocked_list = ", ".join(sorted(blocked))
            raise ValueError(f"Analytics properties contain blocked health-like keys: {blocked_list}")
        record = AnalyticsEvent(
            analytics_id=analytics_id,
            event_name=event_name,
            event_properties_json=json.dumps(properties, sort_keys=True),
        )
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def _blocked_property_paths(self, properties: dict[str, Any]) -> set[str]:
        blocked: set[str] = set()

        def visit(value: Any, path: str) -> None:
            if isinstance(value, dict):
                for key, nested in value.items():
                    key_text = str(key).lower()
                    current_path = f"{path}.{key}" if path else str(key)
                    if key_text in BLOCKED_ANALYTICS_KEYS or any(part in BLOCKED_ANALYTICS_KEYS for part in key_text.split("_")):
                        blocked.add(current_path)
                    visit(nested, current_path)
            elif isinstance(value, list):
                for index, item in enumerate(value):
                    visit(item, f"{path}[{index}]")

        visit(properties, "")
        return blocked
