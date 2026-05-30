from app.core.redaction import redact_sensitive_text


def test_email_redaction() -> None:
    assert redact_sensitive_text("Reach me at ava@example.com") == "Reach me at [redacted-email]"


def test_phone_redaction() -> None:
    assert redact_sensitive_text("Call +44 7700 900123 today") == "Call [redacted-phone] today"


def test_long_numeric_id_redaction() -> None:
    assert redact_sensitive_text("My ID is 123456789012") == "My ID is [redacted-id]"


def test_none_handling() -> None:
    assert redact_sensitive_text(None) is None


def test_long_text_truncation() -> None:
    result = redact_sensitive_text("a" * 20, max_length=10)
    assert result == "aaaaaaaaaa...[truncated]"
