from datetime import datetime
from typing import Literal

from pydantic import BaseModel

from app.schemas.common import SafetyRouteName, SourceLabel

RiskLevel = Literal["green", "yellow", "orange", "red"]
FollowUpMode = Literal[
    "enough_context",
    "urgent_first",
    "answer_then_ask",
    "clarify_then_answer",
    "profile_missing",
]
AnswerPermissionLevel = Literal[
    "direct_public_guidance",
    "guided_caution",
    "care_question_preparation",
    "urgent_escalation",
    "crisis_escalation",
    "insufficient_context",
]


class ChatRequest(BaseModel):
    user_id: str
    due_date: str
    message: str
    symptoms: list[str] = []
    mood: str | None = None
    language: str = "en"
    region: str = "global"


class StructuredAnswerSections(BaseModel):
    what_this_may_mean: list[str] = []
    why_this_matters: list[str] = []
    what_to_do_now: list[str] = []
    when_to_get_help: list[str] = []
    what_not_to_do: list[str] = []
    questions_for_doctor: list[str] = []
    what_to_tell_care_team: list[str] = []
    self_care_if_safe: list[str] = []
    practical_next_step: list[str] = []
    follow_up_questions: list[str] = []


class SuggestedActions(BaseModel):
    save_to_timeline: bool = True
    add_to_visit_prep: bool = True
    explain_simply: bool = True
    view_sources: bool = True


class ChatAnswer(BaseModel):
    safety_route: SafetyRouteName
    answer: str
    suggested_next_step: str
    sources: list[SourceLabel] = []
    disclaimer: str
    answer_id: str
    user_stage: str
    country: str
    pregnancy_week: int | None = None
    baby_age_months: int | None = None
    journey_stage: str | None = None
    effective_region: str | None = None
    needs_follow_up: bool = False
    follow_up_mode: FollowUpMode = "enough_context"
    missing_context: list[str] = []
    clarification_questions: list[str] = []
    answer_permission_level: AnswerPermissionLevel = "direct_public_guidance"
    context_summary: str | None = None
    symptom_categories: list[str] = []
    symptom_coverage_notes: list[str] = []
    intent: list[str]
    risk_level: RiskLevel
    answer_style: str = "structured"
    title: str
    short_answer: str
    warm_intro: str = ""
    key_message: str
    why_this_matters: list[str] = []
    what_to_do_now: list[str] = []
    when_to_get_help: list[str] = []
    what_not_to_do: list[str] = []
    questions_to_ask: list[str] = []
    what_to_tell_care_team: list[str] = []
    self_care_if_safe: list[str] = []
    practical_next_step: str = ""
    follow_up_questions: list[str] = []
    timeline_suggestion: str | None = None
    visit_prep_suggestion: str | None = None
    source_labels: list[SourceLabel] = []
    sections: StructuredAnswerSections
    suggested_actions: SuggestedActions
    safety_note: str
    limitation_note: str
    memory_suggestion: str | None = None
    generation_provider: str = "deterministic"
    llm_fallback_used: bool = False
    llm_model: str | None = None
    llm_fallback_reason: str | None = None
    llm_latency_ms: int | None = None
    llm_json_valid: bool | None = None
    validator_status: str = "passed"
    validator_issues: list[str] = []
    created_at: datetime


class ChatResponse(ChatAnswer):
    pass


class ExplainSimplyResponse(ChatResponse):
    simple_explanation: str
