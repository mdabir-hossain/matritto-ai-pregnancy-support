import json

import pytest
from sqlmodel import Session, select

from app.db.models.analytics_event import AnalyticsEvent
from app.services.analytics_service import AnalyticsService


def test_safe_event_accepted(db_session: Session) -> None:
    record = AnalyticsService(db_session).record_event(
        analytics_id="analytics-1",
        event_name="daily_brief_opened",
        properties={"source": "api", "screen": "daily_brief"},
    )
    assert record.id is not None
    assert json.loads(record.event_properties_json)["screen"] == "daily_brief"


def test_blocked_health_like_key_rejected(db_session: Session) -> None:
    with pytest.raises(ValueError):
        AnalyticsService(db_session).record_event(
            analytics_id="analytics-1",
            event_name="unsafe_event",
            properties={"symptom": "headache"},
        )


def test_nested_blocked_health_like_key_rejected(db_session: Session) -> None:
    with pytest.raises(ValueError):
        AnalyticsService(db_session).record_event(
            analytics_id="analytics-1",
            event_name="daily_brief_opened",
            properties={"context": {"symptom_detail": "headache"}},
        )


def test_unsupported_event_name_rejected(db_session: Session) -> None:
    with pytest.raises(ValueError):
        AnalyticsService(db_session).record_event(
            analytics_id="analytics-1",
            event_name="typed_raw_message",
            properties={"source": "api"},
        )


def test_analytics_event_stored_separately(db_session: Session) -> None:
    AnalyticsService(db_session).record_event(
        analytics_id="analytics-1",
        event_name="recommendation_viewed",
        properties={"recommendation_count": 1},
    )
    events = db_session.exec(select(AnalyticsEvent)).all()
    assert len(events) == 1
    assert events[0].analytics_id == "analytics-1"
