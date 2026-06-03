from pathlib import Path
from typing import Any

from app.rag.metadata import RAGMetadata, RetrievedChunk
from app.rag.source_registry import SourceRegistryEntry, get_source_by_id


REQUIRED_CHUNK_FIELDS = {
    "chunk_id",
    "source_id",
    "title",
    "topic",
    "journey_stage",
    "urgency",
    "trimester",
    "language",
    "region",
    "reviewed_status",
    "content_status",
    "summary_type",
}


def load_seed_chunks(seed_path: Path) -> list[RetrievedChunk]:
    chunks: list[RetrievedChunk] = []
    for path in sorted(seed_path.glob("*.md")):
        for frontmatter, text in parse_frontmatter_chunks(path.read_text(encoding="utf-8")):
            metadata = build_chunk_metadata(frontmatter)
            metadata.validate()
            chunks.append(
                RetrievedChunk(
                    chunk_id=str(frontmatter["chunk_id"]),
                    text=text,
                    metadata=metadata,
                    semantic_score=0.0,
                )
            )
    return chunks


def parse_frontmatter_chunks(text: str) -> list[tuple[dict[str, Any], str]]:
    chunks: list[tuple[dict[str, Any], str]] = []
    parts = text.split("---")
    for index in range(1, len(parts), 2):
        raw_frontmatter = parts[index]
        body = parts[index + 1] if index + 1 < len(parts) else ""
        frontmatter = _parse_frontmatter(raw_frontmatter)
        summary = body.strip()
        if frontmatter and summary:
            chunks.append((frontmatter, summary))
    return chunks


def build_chunk_metadata(frontmatter: dict[str, Any]) -> RAGMetadata:
    issues = validate_chunk_frontmatter(frontmatter)
    if issues:
        raise ValueError("; ".join(issues))
    source = get_source_by_id(str(frontmatter["source_id"]))
    if source is None:
        raise ValueError(f"source_id does not exist in registry: {frontmatter['source_id']}")
    _validate_registry_link(frontmatter, source)
    return RAGMetadata(
        chunk_id=str(frontmatter["chunk_id"]),
        source_id=str(frontmatter["source_id"]),
        title=str(frontmatter["title"]),
        source_type=source.source_type,
        evidence_level=source.evidence_level,
        journey_stage=str(frontmatter["journey_stage"]),
        week_start=_optional_int(frontmatter.get("week_start")),
        week_end=_optional_int(frontmatter.get("week_end")),
        trimester=_parse_trimester(frontmatter.get("trimester")),
        topic=str(frontmatter["topic"]),
        urgency=str(frontmatter["urgency"]),
        language=str(frontmatter["language"]),
        region=str(frontmatter["region"]),
        citation=source.citation_label,
        reviewed_status=str(frontmatter["reviewed_status"]),
        citation_label=source.citation_label,
        citation_url=source.citation_url,
        content_status=str(frontmatter["content_status"]),
        governance_status=source.governance_status,
        summary_type=str(frontmatter["summary_type"]),
        source_citation_label=source.citation_label,
        source_citation_url=source.citation_url,
        source_evidence_level=source.evidence_level,
        source_publisher=source.publisher,
    )


def validate_chunk_frontmatter(frontmatter: dict[str, Any]) -> list[str]:
    issues: list[str] = []
    for field in sorted(REQUIRED_CHUNK_FIELDS):
        if field not in frontmatter or frontmatter[field] in {None, ""}:
            issues.append(f"{field} cannot be empty")
    chunk_id = str(frontmatter.get("chunk_id", ""))
    if not chunk_id.strip():
        issues.append("chunk_id cannot be empty")
    return issues


def _validate_registry_link(frontmatter: dict[str, Any], source: SourceRegistryEntry) -> None:
    if source.is_retired:
        raise ValueError(f"retired source must not be used for active chunks: {source.source_id}")
    content_status = str(frontmatter["content_status"])
    reviewed_status = str(frontmatter["reviewed_status"])
    if content_status == "full_text_allowed" and source.content_status != "full_text_allowed":
        raise ValueError("content_status cannot be full_text_allowed unless allowed by registry")
    if reviewed_status == "reviewed" and content_status != "reviewed_summary":
        raise ValueError("reviewed_status cannot be reviewed unless content_status is reviewed_summary")


def _parse_frontmatter(raw_frontmatter: str) -> dict[str, Any]:
    data: dict[str, Any] = {}
    for raw_line in raw_frontmatter.splitlines():
        line = raw_line.strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        data[key.strip()] = value if value else None
    return data


def _optional_int(value: Any) -> int | None:
    if value in {None, "", "all"}:
        return None
    return int(value)


def _parse_trimester(value: Any) -> int | None:
    if value in {None, "", "all"}:
        return None
    return int(value)
