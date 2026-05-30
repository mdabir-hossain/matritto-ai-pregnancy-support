import pytest

from app.rag.ingestion import build_chunk_metadata, load_seed_chunks
from app.rag.metadata import RetrievedChunk
from app.core.config import get_settings


def valid_frontmatter() -> dict[str, object]:
    return {
        "chunk_id": "test_chunk_001",
        "source_id": "seed-symptom-guidance",
        "title": "Test symptom summary",
        "topic": "symptoms",
        "journey_stage": "pregnancy",
        "urgency": "caution",
        "trimester": "all",
        "week_start": "1",
        "week_end": "42",
        "language": "en",
        "region": "UK",
        "reviewed_status": "needs_review",
        "content_status": "placeholder_summary",
        "summary_type": "development_paraphrase",
    }


def test_seed_corpus_loads_successfully() -> None:
    chunks = load_seed_chunks(get_settings().seed_corpus_path)
    assert chunks
    assert all(isinstance(chunk, RetrievedChunk) for chunk in chunks)


def test_missing_source_id_fails() -> None:
    frontmatter = valid_frontmatter()
    frontmatter["source_id"] = "missing-source"
    with pytest.raises(ValueError, match="source_id does not exist"):
        build_chunk_metadata(frontmatter)


def test_retired_source_fails_active_ingestion() -> None:
    frontmatter = valid_frontmatter()
    frontmatter["source_id"] = "retired-seed-week-guidance-v0"
    with pytest.raises(ValueError, match="retired source"):
        build_chunk_metadata(frontmatter)


def test_citation_metadata_is_attached() -> None:
    metadata = build_chunk_metadata(valid_frontmatter())
    assert metadata.source_citation_label
    assert metadata.source_citation_url
    assert metadata.source_citation_url.startswith("https://")


def test_placeholder_summary_status_is_preserved() -> None:
    metadata = build_chunk_metadata(valid_frontmatter())
    assert metadata.content_status == "placeholder_summary"
    assert metadata.reviewed_status == "needs_review"
