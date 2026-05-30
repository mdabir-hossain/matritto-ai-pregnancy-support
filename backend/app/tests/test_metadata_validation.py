import pytest

from app.rag.metadata import RAGMetadata, validate_metadata


def valid_metadata() -> RAGMetadata:
    return RAGMetadata(
        source_id="source-1",
        title="Reviewed Pregnancy Guidance",
        source_type="public_health",
        evidence_level="public_health",
        journey_stage="pregnancy",
        week_start=1,
        week_end=42,
        trimester=None,
        topic="week_guidance",
        urgency="routine",
        language="en",
        region="global",
        citation="Example citation",
        reviewed_status="reviewed",
        content_status="reviewed_summary",
        chunk_id="chunk-1",
    )


def test_valid_metadata_has_no_issues() -> None:
    assert validate_metadata(valid_metadata()) == []


def test_empty_source_id_is_invalid() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "source_id": ""})
    assert "source_id cannot be empty" in validate_metadata(invalid)


def test_invalid_metadata_category_is_rejected() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "evidence_level": "blog"})
    assert "evidence_level is invalid" in validate_metadata(invalid)


def test_week_start_cannot_exceed_week_end() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "week_start": 20, "week_end": 10})
    assert "week_start cannot be greater than week_end" in validate_metadata(invalid)


def test_validate_method_raises_for_invalid_metadata() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "language": ""})
    with pytest.raises(ValueError):
        invalid.validate()


def test_empty_chunk_id_is_invalid() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "chunk_id": ""})
    assert "chunk_id cannot be empty" in validate_metadata(invalid)


def test_reviewed_status_requires_reviewed_summary_content() -> None:
    metadata = valid_metadata()
    invalid = RAGMetadata(**{**metadata.__dict__, "content_status": "placeholder_summary"})
    assert "reviewed_status cannot be reviewed unless content_status is reviewed_summary" in validate_metadata(invalid)
