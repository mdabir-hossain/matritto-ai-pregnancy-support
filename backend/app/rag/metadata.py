from dataclasses import dataclass
from typing import Literal


EvidenceLevel = Literal[
    "public_health",
    "clinical_guideline",
    "systematic_review",
    "peer_reviewed_study",
    "matritto_summary",
    "placeholder",
]
JourneyStage = Literal["pregnancy", "postpartum", "newborn", "partner_support", "general"]
Urgency = Literal["routine", "caution", "urgent", "crisis"]
ReviewedStatus = Literal["placeholder", "needs_review", "reviewed", "retired"]
ContentStatus = Literal["metadata_only", "placeholder_summary", "reviewed_summary", "full_text_allowed", "retired"]
GovernanceStatus = Literal[
    "metadata_only",
    "development_summary",
    "needs_review",
    "reviewed_for_demo",
    "retired",
    "production_review_required",
]


EVIDENCE_LEVELS = {
    "public_health",
    "clinical_guideline",
    "systematic_review",
    "peer_reviewed_study",
    "matritto_summary",
    "placeholder",
}
JOURNEY_STAGES = {"pregnancy", "postpartum", "newborn", "partner_support", "general"}
URGENCY_LEVELS = {"routine", "caution", "urgent", "crisis"}
REVIEWED_STATUSES = {"placeholder", "needs_review", "reviewed", "retired"}
CONTENT_STATUSES = {"metadata_only", "placeholder_summary", "reviewed_summary", "full_text_allowed", "retired"}
GOVERNANCE_STATUSES = {
    "metadata_only",
    "development_summary",
    "needs_review",
    "reviewed_for_demo",
    "retired",
    "production_review_required",
}


@dataclass(frozen=True)
class RAGMetadata:
    source_id: str
    title: str
    source_type: str
    evidence_level: EvidenceLevel
    journey_stage: JourneyStage
    week_start: int | None
    week_end: int | None
    trimester: int | None
    topic: str
    urgency: Urgency
    language: str
    region: str
    citation: str
    reviewed_status: ReviewedStatus
    citation_label: str | None = None
    citation_url: str | None = None
    content_status: ContentStatus | None = None
    governance_status: GovernanceStatus | None = None
    chunk_id: str | None = None
    summary_type: str | None = None
    source_citation_label: str | None = None
    source_citation_url: str | None = None
    source_evidence_level: str | None = None
    source_publisher: str | None = None

    def validate(self) -> None:
        issues = validate_metadata(self)
        if issues:
            raise ValueError("; ".join(issues))


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: str
    text: str
    metadata: RAGMetadata
    semantic_score: float
    score: float = 0.0


def validate_metadata(metadata: RAGMetadata) -> list[str]:
    issues: list[str] = []
    if metadata.chunk_id is not None and not metadata.chunk_id.strip():
        issues.append("chunk_id cannot be empty")
    if not metadata.source_id.strip():
        issues.append("source_id cannot be empty")
    if not metadata.title.strip():
        issues.append("title cannot be empty")
    if not metadata.source_type.strip():
        issues.append("source_type cannot be empty")
    if metadata.evidence_level not in EVIDENCE_LEVELS:
        issues.append("evidence_level is invalid")
    if metadata.journey_stage not in JOURNEY_STAGES:
        issues.append("journey_stage is invalid")
    if metadata.urgency not in URGENCY_LEVELS:
        issues.append("urgency is invalid")
    if not metadata.language.strip():
        issues.append("language cannot be empty")
    if metadata.reviewed_status not in REVIEWED_STATUSES:
        issues.append("reviewed_status is invalid")
    if metadata.content_status is not None and metadata.content_status not in CONTENT_STATUSES:
        issues.append("content_status is invalid")
    if metadata.governance_status is not None and metadata.governance_status not in GOVERNANCE_STATUSES:
        issues.append("governance_status is invalid")
    if metadata.reviewed_status == "reviewed" and metadata.content_status != "reviewed_summary":
        issues.append("reviewed_status cannot be reviewed unless content_status is reviewed_summary")
    if metadata.week_start is not None and not 1 <= metadata.week_start <= 42:
        issues.append("week_start must be between 1 and 42 when present")
    if metadata.week_end is not None and not 1 <= metadata.week_end <= 42:
        issues.append("week_end must be between 1 and 42 when present")
    if metadata.week_start is not None and metadata.week_end is not None:
        if metadata.week_start > metadata.week_end:
            issues.append("week_start cannot be greater than week_end")
    if metadata.trimester is not None and metadata.trimester not in {1, 2, 3}:
        issues.append("trimester must be 1, 2, or 3 when present")
    return issues
