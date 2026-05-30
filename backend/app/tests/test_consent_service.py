from sqlmodel import Session

from app.services.consent_service import ConsentService


def test_grant_consent(db_session: Session) -> None:
    record = ConsentService(db_session).grant_consent(
        user_id="user-1",
        consent_type="health_data_storage",
        version="v1",
    )
    assert record.id is not None
    assert record.status == "granted"


def test_revoke_consent(db_session: Session) -> None:
    service = ConsentService(db_session)
    service.grant_consent(user_id="user-1", consent_type="analytics")
    record = service.revoke_consent(user_id="user-1", consent_type="analytics")
    assert record.status == "revoked"
    assert record.revoked_at is not None


def test_active_consent_check(db_session: Session) -> None:
    service = ConsentService(db_session)
    assert service.has_active_consent(user_id="user-1", consent_type="ai_processing") is False
    service.grant_consent(user_id="user-1", consent_type="ai_processing")
    assert service.has_active_consent(user_id="user-1", consent_type="ai_processing") is True


def test_multiple_consent_types(db_session: Session) -> None:
    service = ConsentService(db_session)
    service.grant_consent(user_id="user-1", consent_type="product_guidance")
    service.grant_consent(user_id="user-1", consent_type="research_opt_in")
    consents = service.list_consents(user_id="user-1")
    assert {consent.consent_type for consent in consents} == {"product_guidance", "research_opt_in"}
