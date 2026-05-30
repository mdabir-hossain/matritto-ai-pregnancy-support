import re


EMAIL_PATTERN = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")
LONG_ID_PATTERN = re.compile(r"\b\d{9,}\b")


def redact_sensitive_text(text: str | None, *, max_length: int = 500) -> str | None:
    if text is None:
        return None
    if text == "":
        return ""
    redacted = EMAIL_PATTERN.sub("[redacted-email]", text)
    redacted = LONG_ID_PATTERN.sub("[redacted-id]", redacted)
    redacted = PHONE_PATTERN.sub("[redacted-phone]", redacted)
    if len(redacted) > max_length:
        return f"{redacted[:max_length]}...[truncated]"
    return redacted
