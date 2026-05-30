from app.schemas.common import PregnancyContext


class VisitPrepRequest(PregnancyContext):
    visit_type: str = "pregnancy appointment"
    symptoms: list[str] = []
    concerns: list[str] = []
    questions: list[str] = []
    pregnancy_week: int | None = None
    risk_level: str | None = None
    source_answer_id: str | None = None
    what_mother_noticed: str | None = None
    include_timeline: bool = False
    timeline_stage: str | None = None


class VisitPrepResponse(PregnancyContext):
    visit_type: str
    what_to_mention: list[str]
    questions_to_ask: list[str]
    preparation_reminders: list[str]
    visit_summary: dict[str, str]
    generated_at: str
    disclaimer: str
