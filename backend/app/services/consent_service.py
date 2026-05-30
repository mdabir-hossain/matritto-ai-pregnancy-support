from datetime import datetime

from sqlmodel import Session, select

from app.db.models.consent_record import ConsentRecord
from app.schemas.consent import ConsentType


VALID_CONSENT_TYPES = {
    "product_guidance",
    "health_data_storage",
    "analytics",
    "ai_processing",
    "research_opt_in",
}


class ConsentService:
    def __init__(self, session: Session) -> None:
        self.session = session

    def grant_consent(self, *, user_id: str, consent_type: ConsentType, version: str = "v1") -> ConsentRecord:
        self._validate_type(consent_type)
        existing = self._latest(user_id=user_id, consent_type=consent_type)
        now = datetime.utcnow()
        if existing:
            existing.status = "granted"
            existing.version = version
            existing.granted_at = now
            existing.revoked_at = None
            self.session.add(existing)
            self.session.commit()
            self.session.refresh(existing)
            return existing
        record = ConsentRecord(
            user_id=user_id,
            consent_type=consent_type,
            status="granted",
            version=version,
            granted_at=now,
        )
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def revoke_consent(self, *, user_id: str, consent_type: ConsentType) -> ConsentRecord:
        self._validate_type(consent_type)
        record = self._latest(user_id=user_id, consent_type=consent_type)
        now = datetime.utcnow()
        if record is None:
            record = ConsentRecord(
                user_id=user_id,
                consent_type=consent_type,
                status="revoked",
                version="v1",
                revoked_at=now,
            )
        else:
            record.status = "revoked"
            record.revoked_at = now
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)
        return record

    def has_active_consent(self, *, user_id: str, consent_type: ConsentType) -> bool:
        self._validate_type(consent_type)
        record = self._latest(user_id=user_id, consent_type=consent_type)
        return bool(record and record.status == "granted" and record.revoked_at is None)

    def list_consents(self, *, user_id: str) -> list[ConsentRecord]:
        statement = select(ConsentRecord).where(ConsentRecord.user_id == user_id).order_by(ConsentRecord.id.desc())
        return list(self.session.exec(statement).all())

    def _latest(self, *, user_id: str, consent_type: str) -> ConsentRecord | None:
        statement = (
            select(ConsentRecord)
            .where(ConsentRecord.user_id == user_id, ConsentRecord.consent_type == consent_type)
            .order_by(ConsentRecord.id.desc())
        )
        return self.session.exec(statement).first()

    def _validate_type(self, consent_type: str) -> None:
        if consent_type not in VALID_CONSENT_TYPES:
            raise ValueError(f"Unsupported consent type: {consent_type}")
