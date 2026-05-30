from datetime import datetime
from typing import Literal

from pydantic import BaseModel

from app.schemas.common import SafetyRouteName, SourceLabel

RiskLevel = Literal["green", "yellow", "orange", "red"]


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
    what_to_do_now: list[str] = []
    when_to_get_help: list[str] = []
    questions_for_doctor: list[str] = []
    self_care_if_safe: list[str] = []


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
    intent: list[str]
    risk_level: RiskLevel
    title: str
    short_answer: str
    key_message: str
    sections: StructuredAnswerSections
    suggested_actions: SuggestedActions
    safety_note: str
    memory_suggestion: str | None = None
    created_at: datetime


class ChatResponse(ChatAnswer):
    pass


class ExplainSimplyResponse(ChatResponse):
    simple_explanation: str
