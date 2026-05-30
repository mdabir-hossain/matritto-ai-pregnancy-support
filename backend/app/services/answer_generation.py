from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol
from uuid import uuid4

from app.core.config import get_settings
from app.rag.metadata import RetrievedChunk
from app.schemas.chat import StructuredAnswerSections, SuggestedActions
from app.schemas.common import SourceLabel
from app.services.country_care_pack import CountryCarePack, CountryCarePackService


@dataclass(frozen=True)
class AnswerGenerationInput:
    message: str
    pregnancy_week: int | None
    safety_route: str
    recommended_action: str
    intent: list[str]
    country_pack: CountryCarePack
    sources: list[SourceLabel]
    chunks: list[RetrievedChunk]


class AnswerGenerator(Protocol):
    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        ...


class SafeStructuredAnswerGenerator:
    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        if "baby_movement" in request.intent and request.safety_route == "urgent":
            return self._reduced_movement_answer(request)
        return self._general_answer(request)

    def _reduced_movement_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        disclaimer = get_settings().educational_disclaimer
        week_label = f"{request.pregnancy_week} weeks pregnant" if request.pregnancy_week else "pregnancy"
        what_to_do = [
            f"Contact {request.country_pack.urgent_contact_label} now.",
            "Say clearly that your baby is moving less today or that the pattern feels different.",
            "If you cannot reach maternity care promptly, use emergency services or your local urgent care pathway.",
        ]
        sections = StructuredAnswerSections(
            what_this_may_mean=[
                "A clear change in baby movement can need prompt professional assessment.",
                "Matritto cannot check your baby or tell you whether this is safe.",
            ],
            what_to_do_now=what_to_do,
            when_to_get_help=[
                "Get urgent medical guidance now for reduced or clearly changed movement.",
                "Do not wait for a routine appointment or rely on an app answer for this concern.",
            ],
            questions_for_doctor=[
                "I am 28 weeks pregnant and my baby is moving less today. Where should I come for assessment?",
                "What changes in movement should I contact you about in future?",
                "What should I monitor after I have been checked?",
            ],
            self_care_if_safe=[
                "Keep your phone nearby and arrange transport or support if you need to attend care.",
                "Write down when you first noticed the change and what feels different.",
            ],
        )
        key_message = (
            f"{request.country_pack.reduced_movement_guidance} "
            "This is not something to wait and watch at home."
        )
        answer = (
            f"{disclaimer} {key_message} "
            f"What to do now: {' '.join(what_to_do)}"
        )
        return {
            "answer_id": f"ans_{uuid4().hex}",
            "user_stage": week_label,
            "country": request.country_pack.country,
            "intent": request.intent,
            "risk_level": "red",
            "title": "Reduced baby movement needs urgent guidance",
            "short_answer": "Please contact maternity care or urgent care now.",
            "key_message": key_message,
            "sections": sections,
            "suggested_actions": SuggestedActions(),
            "safety_note": disclaimer,
            "memory_suggestion": "Save this concern to your timeline so it can be included in visit prep.",
            "created_at": datetime.utcnow(),
            "answer": answer,
            "suggested_next_step": request.recommended_action,
            "disclaimer": disclaimer,
        }

    def _general_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        disclaimer = get_settings().educational_disclaimer
        review_note = (
            "The current source registry is for development and has not been production-reviewed. "
            if any(
                chunk.metadata.reviewed_status != "reviewed"
                or chunk.metadata.content_status in {"metadata_only", "placeholder_summary", None}
                for chunk in request.chunks
            )
            else ""
        )
        if request.chunks:
            evidence_lines = " ".join(chunk.text.splitlines()[-1] for chunk in request.chunks[:2])
            key_message = f"{review_note}Based on the local educational corpus, {evidence_lines}"
        else:
            key_message = (
                "I do not have enough reviewed evidence in the local corpus for this question yet. "
                "Use this as preparation for a care conversation."
            )
        if request.safety_route == "urgent":
            key_message = request.recommended_action
        elif request.safety_route == "emotional_crisis":
            key_message = request.recommended_action
        sections = StructuredAnswerSections(
            what_this_may_mean=[
                "This answer is educational and cannot diagnose what is happening.",
                key_message,
            ],
            what_to_do_now=[request.recommended_action],
            when_to_get_help=[
                request.recommended_action
                if request.safety_route in {"urgent", "emotional_crisis"}
                else "Contact your doctor or midwife if symptoms persist, worsen, or concern you."
            ],
            questions_for_doctor=[
                "What should I watch for before my next appointment?",
                "When should I contact maternity care urgently?",
            ],
            self_care_if_safe=[
                "Write down timing, symptoms, and what has changed so you can explain it clearly.",
            ],
        )
        risk_level = {"routine": "green", "caution": "orange", "urgent": "red", "emotional_crisis": "red"}.get(
            request.safety_route,
            "yellow",
        )
        suggested_actions = SuggestedActions(
            save_to_timeline=request.safety_route != "emotional_crisis",
            add_to_visit_prep=request.safety_route != "emotional_crisis",
            explain_simply=True,
            view_sources=bool(request.sources),
        )
        answer = f"{disclaimer} {key_message} Suggested next step: {request.recommended_action}"
        return {
            "answer_id": f"ans_{uuid4().hex}",
            "user_stage": f"{request.pregnancy_week} weeks pregnant" if request.pregnancy_week else "pregnancy",
            "country": request.country_pack.country,
            "intent": request.intent,
            "risk_level": risk_level,
            "title": "Matritto guidance",
            "short_answer": request.recommended_action,
            "key_message": key_message,
            "sections": sections,
            "suggested_actions": suggested_actions,
            "safety_note": disclaimer,
            "memory_suggestion": "Save useful concerns to your timeline before a visit.",
            "created_at": datetime.utcnow(),
            "answer": answer,
            "suggested_next_step": request.recommended_action,
            "disclaimer": disclaimer,
        }


class FutureOpenAIAnswerGenerator:
    """Placeholder interface only; no external LLM dependency is used in this phase."""

    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        raise NotImplementedError("External LLM generation is intentionally not enabled.")


def default_country_pack(region: str | None) -> CountryCarePack:
    return CountryCarePackService().get_pack(region)
