from app.rag.source_registry import (
    get_source_by_id,
    list_sources_by_evidence_level,
    list_sources_by_region,
    list_sources_by_topic,
    load_source_registry,
    validate_source_registry_entry,
)


def test_valid_registry_loads() -> None:
    sources = load_source_registry()
    assert len(sources) >= 8
    assert get_source_by_id("seed-appointment-prep", sources) is not None


def test_invalid_url_fails() -> None:
    source = load_source_registry()[0].__dict__.copy()
    source["citation_url"] = "not-a-url"
    assert "citation_url must start with http:// or https://" in validate_source_registry_entry(source)


def test_missing_required_field_fails() -> None:
    source = load_source_registry()[0].__dict__.copy()
    source["title"] = ""
    assert "title cannot be empty" in validate_source_registry_entry(source)


def test_list_by_topic_works() -> None:
    sources = list_sources_by_topic("appointment_prep")
    assert any(source.source_id == "seed-appointment-prep" for source in sources)


def test_list_by_region_works() -> None:
    sources = list_sources_by_region("UK")
    assert any(source.publisher == "NHS" for source in sources)


def test_list_by_evidence_level_works() -> None:
    sources = list_sources_by_evidence_level("clinical_guideline")
    assert any(source.publisher == "NICE" for source in sources)


def test_retired_source_can_load_and_is_flagged() -> None:
    source = get_source_by_id("retired-seed-week-guidance-v0")
    assert source is not None
    assert source.is_retired is True
    assert source.governance_status == "retired"


def test_registry_derives_development_governance_status() -> None:
    source = get_source_by_id("seed-appointment-prep")
    assert source is not None
    assert source.governance_status == "development_summary"


def test_invalid_governance_status_fails_when_present() -> None:
    source = load_source_registry()[0].__dict__.copy()
    source["governance_status"] = "clinically_approved"
    assert "governance_status is invalid" in validate_source_registry_entry(source)
