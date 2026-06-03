import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from app.core.config import get_settings
from app.rag.metadata import EVIDENCE_LEVELS, GOVERNANCE_STATUSES, JOURNEY_STAGES, REVIEWED_STATUSES, URGENCY_LEVELS


CONTENT_STATUSES = {"metadata_only", "placeholder_summary", "reviewed_summary", "full_text_allowed", "retired"}


@dataclass(frozen=True)
class SourceRegistryEntry:
    source_id: str
    title: str
    source_type: str
    evidence_level: str
    journey_stage: str
    topic: str
    urgency: str
    language: str
    region: str
    citation_url: str
    citation_label: str
    publisher: str
    publication_year: int | None
    reviewed_status: str
    content_status: str
    license_notes: str
    usage_notes: str
    last_reviewed_at: str | None
    next_review_due_at: str | None

    @property
    def is_retired(self) -> bool:
        return self.reviewed_status == "retired" or self.content_status == "retired"

    @property
    def governance_status(self) -> str:
        return infer_governance_status(
            reviewed_status=self.reviewed_status,
            content_status=self.content_status,
        )


def validate_source_registry_entry(entry: dict[str, Any] | SourceRegistryEntry) -> list[str]:
    data = entry.__dict__ if isinstance(entry, SourceRegistryEntry) else entry
    issues: list[str] = []
    required = [
        "source_id",
        "title",
        "citation_url",
        "citation_label",
        "publisher",
        "language",
        "region",
    ]
    for field in required:
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            issues.append(f"{field} cannot be empty")
    citation_url = data.get("citation_url", "")
    if isinstance(citation_url, str) and citation_url and not citation_url.startswith(("http://", "https://")):
        issues.append("citation_url must start with http:// or https://")
    if data.get("evidence_level") not in EVIDENCE_LEVELS:
        issues.append("evidence_level is invalid")
    if data.get("reviewed_status") not in REVIEWED_STATUSES:
        issues.append("reviewed_status is invalid")
    if data.get("content_status") not in CONTENT_STATUSES:
        issues.append("content_status is invalid")
    governance_status = data.get("governance_status")
    if governance_status is not None and governance_status not in GOVERNANCE_STATUSES:
        issues.append("governance_status is invalid")
    if data.get("urgency") not in URGENCY_LEVELS:
        issues.append("urgency is invalid")
    if data.get("journey_stage") not in JOURNEY_STAGES:
        issues.append("journey_stage is invalid")
    return issues


def infer_governance_status(*, reviewed_status: str, content_status: str) -> str:
    if reviewed_status == "retired" or content_status == "retired":
        return "retired"
    if content_status == "metadata_only":
        return "metadata_only"
    if reviewed_status == "reviewed" and content_status == "reviewed_summary":
        return "reviewed_for_demo"
    if content_status == "placeholder_summary":
        return "development_summary"
    if reviewed_status == "needs_review":
        return "needs_review"
    return "production_review_required"


@lru_cache
def load_source_registry(path: str | Path | None = None) -> list[SourceRegistryEntry]:
    registry_path = Path(path) if path else get_settings().source_registry_path
    raw_entries = json.loads(registry_path.read_text(encoding="utf-8"))
    entries: list[SourceRegistryEntry] = []
    for raw_entry in raw_entries:
        issues = validate_source_registry_entry(raw_entry)
        if issues:
            source_id = raw_entry.get("source_id", "<missing>")
            raise ValueError(f"Invalid source registry entry {source_id}: {'; '.join(issues)}")
        entries.append(SourceRegistryEntry(**raw_entry))
    return entries


def get_source_by_id(source_id: str, sources: list[SourceRegistryEntry] | None = None) -> SourceRegistryEntry | None:
    registry = sources if sources is not None else load_source_registry()
    return next((source for source in registry if source.source_id == source_id), None)


def list_sources_by_topic(topic: str, sources: list[SourceRegistryEntry] | None = None) -> list[SourceRegistryEntry]:
    registry = sources if sources is not None else load_source_registry()
    return [source for source in registry if source.topic == topic]


def list_sources_by_region(region: str, sources: list[SourceRegistryEntry] | None = None) -> list[SourceRegistryEntry]:
    registry = sources if sources is not None else load_source_registry()
    return [source for source in registry if source.region == region]


def list_sources_by_evidence_level(
    evidence_level: str,
    sources: list[SourceRegistryEntry] | None = None,
) -> list[SourceRegistryEntry]:
    registry = sources if sources is not None else load_source_registry()
    return [source for source in registry if source.evidence_level == evidence_level]
