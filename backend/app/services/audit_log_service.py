import json

from sqlmodel import Session

from app.api.dependencies.user_context import CurrentUserContext
from app.db.models.audit_event import AuditEvent


class AuditLogService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def record_timeline_event(
        self,
        *,
        event_type: str,
        context: CurrentUserContext,
        item_id: int,
        changed_fields: list[str] | None = None,
    ) -> AuditEvent:
        event = AuditEvent(
            event_type=event_type,
            actor_user_id=context.user_id,
            subject_id=context.verified_subject_id,
            item_id=item_id,
            changed_fields_json=json.dumps(sorted(changed_fields or [])),
            redaction_status="metadata_only_no_raw_health_text",
            request_source=context.request_source,
        )
        self.session.add(event)
        return event
