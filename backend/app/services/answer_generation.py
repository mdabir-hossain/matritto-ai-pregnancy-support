from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime
from typing import Protocol
from uuid import uuid4

from app.core.config import get_settings
from app.rag.metadata import RetrievedChunk
from app.schemas.chat import StructuredAnswerSections, SuggestedActions
from app.schemas.common import SourceLabel
from app.services.country_care_pack import CountryCarePack, CountryCarePackService
from app.services.llm_provider import LLMProvider, LLMProviderRequest, LLMProviderResponse, build_llm_provider
from app.services.response_validator import ResponseValidator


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
    journey_stage: str = "pregnancy"
    baby_age_months: int | None = None


class AnswerGenerator(Protocol):
    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        ...


class SafeStructuredAnswerGenerator:
    def __init__(self, llm_provider: LLMProvider | None = None) -> None:
        self.llm_provider = llm_provider or build_llm_provider(get_settings().llm_provider)

    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        generated = self._deterministic_response(request)
        provider_result = self.llm_provider.generate(
            self._provider_request(request=request, generated=generated)
        )

        if provider_result.structured_fields and not provider_result.fallback_used:
            candidate = self._apply_provider_structured_fields(
                generated=generated,
                provider_fields=provider_result.structured_fields,
            )
            validation_text = self._visible_answer_text(candidate)
            validation = ResponseValidator().validate(validation_text, route=request.safety_route)
            if validation.is_valid and self._preserves_urgent_requirements(candidate, request=request):
                generated = candidate
            else:
                provider_result = replace(
                    provider_result,
                    provider_name="deterministic",
                    fallback_used=True,
                    reason="provider_output_failed_matritto_safety_validation",
                )

        generated["generation_provider"] = provider_result.provider_name
        generated["llm_fallback_used"] = provider_result.fallback_used
        generated["llm_model"] = provider_result.model_name
        generated["llm_fallback_reason"] = provider_result.reason
        generated["llm_latency_ms"] = provider_result.latency_ms
        generated["llm_json_valid"] = provider_result.json_valid
        return generated

    def _deterministic_response(self, request: AnswerGenerationInput) -> dict[str, object]:
        if "baby_movement" in request.intent and request.safety_route == "urgent":
            return self._reduced_movement_answer(request)
        elif request.safety_route == "urgent":
            return self._urgent_answer(request)
        elif request.safety_route == "emotional_crisis":
            return self._emotional_crisis_answer(request)
        return self._adaptive_educational_answer(request)

    def _provider_request(self, *, request: AnswerGenerationInput, generated: dict[str, object]) -> LLMProviderRequest:
        return LLMProviderRequest(
            prompt=request.message,
            safety_route=request.safety_route,
            intent=request.intent,
            user_stage=str(generated.get("user_stage") or self._stage_label(request)),
            country=request.country_pack.country,
            risk_level=str(generated.get("risk_level") or ""),
            source_ids=[source.source_id for source in request.sources],
            source_context=self._source_context(request),
        )

    def _source_context(self, request: AnswerGenerationInput) -> list[dict[str, str]]:
        context: list[dict[str, str]] = []
        source_by_chunk_id = {source.chunk_id: source for source in request.sources if source.chunk_id}
        source_by_id = {source.source_id: source for source in request.sources}
        for chunk in request.chunks[:4]:
            source = source_by_chunk_id.get(chunk.chunk_id) or source_by_id.get(chunk.metadata.source_id)
            summary = self._chunk_summary(chunk)
            context.append(
                {
                    "source_id": chunk.metadata.source_id,
                    "title": source.title if source else chunk.metadata.title,
                    "publisher": source.publisher or "" if source else chunk.metadata.source_publisher or "",
                    "region": source.region or "" if source else chunk.metadata.region,
                    "reviewed_status": source.reviewed_status if source else chunk.metadata.reviewed_status,
                    "content_status": source.content_status or "" if source else chunk.metadata.content_status or "",
                    "summary": summary,
                }
            )
        return context

    def _chunk_summary(self, chunk: RetrievedChunk) -> str:
        lines = [line.strip() for line in chunk.text.splitlines() if line.strip()]
        return lines[-1][:420] if lines else ""

    def _apply_provider_structured_fields(
        self,
        *,
        generated: dict[str, object],
        provider_fields: dict[str, object],
    ) -> dict[str, object]:
        candidate = dict(generated)
        for field_name in [
            "title",
            "warm_intro",
            "key_message",
            "why_this_matters",
            "what_to_do_now",
            "what_not_to_do",
            "what_to_tell_care_team",
            "questions_to_ask",
            "practical_next_step",
            "follow_up_questions",
            "limitation_note",
        ]:
            if field_name in provider_fields:
                candidate[field_name] = provider_fields[field_name]
        candidate["short_answer"] = str(candidate.get("key_message") or generated.get("short_answer") or "")
        candidate["suggested_next_step"] = str(
            candidate.get("practical_next_step") or generated.get("suggested_next_step") or ""
        )
        candidate["sections"] = StructuredAnswerSections(
            what_this_may_mean=_as_string_list(candidate.get("why_this_matters")),
            why_this_matters=_as_string_list(candidate.get("why_this_matters")),
            what_to_do_now=_as_string_list(candidate.get("what_to_do_now")),
            when_to_get_help=_as_string_list(candidate.get("when_to_get_help")),
            what_not_to_do=_as_string_list(candidate.get("what_not_to_do")),
            questions_for_doctor=_as_string_list(candidate.get("questions_to_ask")),
            what_to_tell_care_team=_as_string_list(candidate.get("what_to_tell_care_team")),
            self_care_if_safe=_as_string_list(candidate.get("self_care_if_safe")),
            practical_next_step=[str(candidate["practical_next_step"])] if candidate.get("practical_next_step") else [],
            follow_up_questions=_as_string_list(candidate.get("follow_up_questions")),
        )
        candidate["answer"] = self._compose_visible_answer(candidate)
        return candidate

    def _compose_visible_answer(self, generated: dict[str, object]) -> str:
        disclaimer = str(generated.get("disclaimer") or get_settings().educational_disclaimer)
        answer_parts = [
            disclaimer,
            str(generated.get("warm_intro") or ""),
            str(generated.get("key_message") or ""),
            f"Why this matters: {' '.join(_as_string_list(generated.get('why_this_matters')))}",
            f"What to do now: {' '.join(_as_string_list(generated.get('what_to_do_now')))}",
            f"What not to do: {' '.join(_as_string_list(generated.get('what_not_to_do')))}",
            f"What to tell your care team: {' '.join(_as_string_list(generated.get('what_to_tell_care_team')))}",
            f"Suggested next step: {generated.get('suggested_next_step') or generated.get('practical_next_step') or ''}",
            str(generated.get("limitation_note") or ""),
        ]
        return " ".join(part for part in answer_parts if part.strip())

    def _visible_answer_text(self, generated: dict[str, object]) -> str:
        pieces = [
            str(generated.get("answer") or ""),
            str(generated.get("title") or ""),
            str(generated.get("short_answer") or ""),
            str(generated.get("key_message") or ""),
            str(generated.get("limitation_note") or ""),
        ]
        for field_name in [
            "why_this_matters",
            "what_to_do_now",
            "when_to_get_help",
            "what_not_to_do",
            "questions_to_ask",
            "what_to_tell_care_team",
            "self_care_if_safe",
            "follow_up_questions",
        ]:
            pieces.extend(_as_string_list(generated.get(field_name)))
        return " ".join(pieces)

    def _preserves_urgent_requirements(
        self,
        generated: dict[str, object],
        *,
        request: AnswerGenerationInput,
    ) -> bool:
        if request.safety_route != "urgent":
            return True
        text = self._visible_answer_text(generated).lower()
        urgent_marker_present = any(marker in text for marker in ResponseValidator.urgent_escalation_markers)
        if "baby_movement" not in request.intent:
            return urgent_marker_present
        do_not_wait_present = any(
            marker in text
            for marker in [
                "do not wait",
                "don't wait",
                "do not delay",
                "don't delay",
                "not something to wait",
            ]
        )
        return urgent_marker_present and do_not_wait_present

    def _reduced_movement_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        week_label = f"{request.pregnancy_week} weeks pregnant" if request.pregnancy_week else "pregnancy"
        what_to_do = [
            f"Contact {request.country_pack.urgent_contact_label} now.",
            "Say clearly that your baby is moving less today or that the pattern feels different.",
            "If you cannot reach maternity care promptly, use emergency services or your local urgent care pathway.",
        ]
        when_to_get_help = [
            "Get urgent medical guidance now for reduced or clearly changed movement.",
            "Do not wait for a routine appointment or rely on an app answer for this concern.",
        ]
        questions = [
            f"I am {week_label}. My baby is moving less today. Where should I come for assessment?",
            "What changes in movement should I contact you about in future?",
            "What should I monitor after I have been checked?",
        ]
        what_to_tell = [
            f"I am {week_label}.",
            "My baby is moving less today or the movement pattern feels different.",
            "This is when I first noticed it and what has changed.",
        ]
        key_message = (
            f"{request.country_pack.reduced_movement_guidance} "
            "This is not something to wait and watch at home."
        )
        return self._build_response(
            request=request,
            answer_style="urgent_direct",
            risk_level="red",
            title="Reduced baby movement needs urgent guidance",
            warm_intro="I hear that this feels worrying. The safest next step is direct maternity guidance now.",
            key_message=key_message,
            short_answer="Please contact maternity care or urgent care now.",
            why_this_matters=[
                "A clear change in baby movement can need prompt professional assessment.",
                "Matritto cannot check your baby or tell you whether this is safe.",
            ],
            what_to_do_now=what_to_do,
            when_to_get_help=when_to_get_help,
            what_not_to_do=[
                "Do not wait to see if movement improves before contacting care.",
                "Do not rely on an app, home check, or routine appointment for this concern.",
            ],
            questions_to_ask=questions,
            what_to_tell_care_team=what_to_tell,
            self_care_if_safe=[
                "Keep your phone nearby and arrange transport or support if you need to attend care.",
                "Write down when you first noticed the change and what feels different.",
            ],
            practical_next_step=request.recommended_action,
            follow_up_questions=[
                "When did you first notice the change?",
                "Is the movement pattern different from your usual today?",
            ],
            timeline_suggestion="Save this concern to your timeline so it can be included in visit prep.",
            visit_prep_suggestion="Add this to Visit Prep as an urgent maternity guidance concern.",
            limitation_note="Matritto cannot assess fetal wellbeing; urgent maternity care must make that assessment.",
            suggested_next_step=request.recommended_action,
            include_development_note=False,
        )

    def _urgent_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        what_to_tell = [
            f"I am {self._stage_label(request)}.",
            f"My concern is: {self._clean_message(request.message)}.",
            "This is when it started, whether it is getting worse, and any other symptoms I noticed.",
        ]
        return self._build_response(
            request=request,
            answer_style="urgent_direct",
            risk_level="red",
            title="This needs urgent medical guidance",
            warm_intro="I am going to keep this direct because your message may include a red-flag concern.",
            key_message=request.recommended_action,
            short_answer=request.recommended_action,
            why_this_matters=[
                "Some symptoms in pregnancy or after birth need prompt professional assessment.",
                "Matritto cannot diagnose the cause or judge whether waiting is safe.",
            ],
            what_to_do_now=[
                request.recommended_action,
                "Use the fastest local urgent care route available to you.",
            ],
            when_to_get_help=[
                "Seek urgent medical guidance now.",
                "Use emergency services if you cannot get timely help through maternity care.",
            ],
            what_not_to_do=[
                "Do not wait for a routine appointment for a red-flag concern.",
                "Do not use Matritto to rule out a serious problem.",
            ],
            questions_to_ask=[
                "Where should I go now for assessment?",
                "What details do you need about timing, severity, and changes?",
            ],
            what_to_tell_care_team=what_to_tell,
            self_care_if_safe=[
                "Keep your phone nearby and ask a trusted person to help with transport if needed.",
                "Bring or note any recent appointment, medicine, supplement, or test details if relevant.",
            ],
            practical_next_step=request.recommended_action,
            follow_up_questions=[
                "When did this start?",
                "Has it changed, worsened, or happened with another symptom?",
            ],
            timeline_suggestion="Save a concise note after urgent contact if you want it in your visit history.",
            visit_prep_suggestion="Use this concern as the first item in Visit Prep.",
            limitation_note="Matritto cannot determine severity or diagnose urgent symptoms.",
            suggested_next_step=request.recommended_action,
            include_development_note=False,
        )

    def _emotional_crisis_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        return self._build_response(
            request=request,
            answer_style="crisis_support",
            risk_level="red",
            title="Please get immediate support",
            warm_intro="You deserve help right now, and you do not have to handle this alone.",
            key_message=request.recommended_action,
            short_answer=request.recommended_action,
            why_this_matters=[
                "Safety comes first when someone may harm themselves or cannot stay safe.",
                "Matritto cannot provide crisis care or replace emergency support.",
            ],
            what_to_do_now=[
                request.recommended_action,
                "If possible, move near another person and tell them you need help staying safe.",
            ],
            when_to_get_help=[
                "Contact emergency services now if you may harm yourself or cannot stay safe.",
                "Reach a trusted person who can stay with you while you get help.",
            ],
            what_not_to_do=[
                "Do not stay alone with immediate self-harm risk if you can reach someone safely.",
                "Do not wait for a routine appointment for crisis support.",
            ],
            questions_to_ask=[
                "Can you stay with me while I get urgent help?",
                "What local crisis or emergency route should I use right now?",
            ],
            what_to_tell_care_team=[
                "I may harm myself or cannot stay safe.",
                "I need urgent emotional-crisis support now.",
            ],
            self_care_if_safe=[
                "Move away from anything you could use to harm yourself if you can do so safely.",
                "Keep the line open with emergency services or a trusted person.",
            ],
            practical_next_step=request.recommended_action,
            follow_up_questions=[],
            timeline_suggestion=None,
            visit_prep_suggestion=None,
            limitation_note="Matritto cannot provide crisis intervention.",
            suggested_next_step=request.recommended_action,
            include_development_note=False,
            allow_timeline=False,
        )

    def _adaptive_educational_answer(self, request: AnswerGenerationInput) -> dict[str, object]:
        intent = set(request.intent)
        if "medication_boundary" in intent:
            content = self._medication_boundary_content(request)
        elif "pregnancy_planning" in intent:
            content = self._planning_content(request)
        elif "early_pregnancy" in intent:
            content = self._early_pregnancy_content(request)
        elif "partner_support" in intent:
            content = self._family_support_content(request)
        elif "emotional_support" in intent:
            content = self._emotional_support_content(request)
        elif "birth_preparation" in intent:
            content = self._birth_preparation_content(request)
        elif "nutrition" in intent:
            content = self._nutrition_content(request)
        elif "appointment_prep" in intent or "visit_prep_candidate" in intent:
            content = self._visit_prep_content(request)
        elif "newborn_care" in intent or "feeding_support" in intent:
            content = self._newborn_content(request)
        elif "postpartum" in intent:
            content = self._postpartum_content(request)
        elif "bangladesh_context" in intent:
            content = self._bangladesh_context_content(request)
        else:
            content = self._general_pregnancy_content(request)

        if request.safety_route == "caution":
            content["risk_level"] = "orange"
            content["answer_style"] = "symptom_caution"
            content["when_to_get_help"] = [
                "Contact your doctor or midwife if symptoms persist, worsen, feel unusual, or concern you.",
                "Use urgent care routes if a red-flag symptom appears.",
            ]
            content["what_not_to_do"] = [
                "Do not use this answer to decide a symptom is safe.",
                "Do not delay professional advice if something feels concerning.",
            ]
            content["practical_next_step"] = request.recommended_action
            if "medication_boundary" in intent:
                content["answer_style"] = "medication_boundary"
                content["when_to_get_help"] = [
                    "Ask a pharmacist, doctor, midwife, or your relevant care team before using a medicine, antacid, dose, or supplement.",
                    "Use urgent care routes if symptoms include chest pain, shortness of breath, severe pain, heavy bleeding, reduced baby movement, or other red flags.",
                ]
                content["what_not_to_do"] = [
                    "Do not use Matritto to choose a medicine, antacid, dose, or timing.",
                    "Do not start, stop, or change medicines or supplements without a qualified professional.",
                ]
                content["practical_next_step"] = "Ask a pharmacist, doctor, midwife, or relevant care team which options and doses are appropriate for you."

        evidence_message = self._evidence_message(request)
        content["key_message"] = f"{evidence_message} {content['key_message']}"
        content["limitation_note"] = self._limitation_note(request)
        return self._build_response(
            request=request,
            suggested_next_step=str(content["practical_next_step"]),
            include_development_note=bool(request.sources),
            **content,
        )

    def _planning_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "planning",
            "risk_level": "green",
            "title": "Planning for pregnancy",
            "warm_intro": "Starting with clear questions can make planning feel more manageable.",
            "key_message": "A useful first step is to prepare a care conversation about health history, medicines or supplements, lifestyle questions, and when to seek support.",
            "short_answer": "Write down your main planning questions and bring them to a qualified professional.",
            "why_this_matters": [
                "Planning questions often depend on personal health, medicines, prior pregnancies, and local services.",
                "A care professional can tailor advice that Matritto cannot personalize safely.",
            ],
            "what_to_do_now": [
                "List current medicines or supplements to discuss with a qualified professional.",
                "Write down any health conditions, prior pregnancy history, or worries you want to mention.",
            ],
            "when_to_get_help": [
                "Book a care conversation if you have medical conditions, medicine questions, prior pregnancy complications, or strong worries.",
            ],
            "what_not_to_do": [
                "Do not change medicines or supplements without a clinician or qualified pharmacist.",
            ],
            "questions_to_ask": [
                "What should I review before trying for a baby?",
                "Are there any health, medicine, vaccination, nutrition, or lifestyle questions I should discuss first?",
            ],
            "what_to_tell_care_team": [
                "I am planning for a baby and want to prepare safely.",
                "These are my current medicines, supplements, health conditions, and questions.",
            ],
            "self_care_if_safe": [
                "Use a short checklist so the appointment does not rely on memory.",
            ],
            "practical_next_step": "Create a planning checklist and discuss it with a qualified professional.",
            "follow_up_questions": [
                "Are you already pregnant, trying soon, or planning ahead?",
                "Do you have medicine or health-history questions to review?",
            ],
            "timeline_suggestion": "Save your planning checklist if you want it available later.",
            "visit_prep_suggestion": "Add planning questions to Visit Prep before a doctor or midwife conversation.",
        }

    def _birth_preparation_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "birth_preparation",
            "risk_level": "green",
            "title": "Birth and hospital preparation",
            "warm_intro": "A simple birth-prep list can make the next appointment more focused.",
            "key_message": "Focus on practical items, support people, transport, questions for the maternity team, and what signs should prompt urgent contact.",
            "short_answer": "Prepare a short list for your bag, support plan, transport, and maternity-team questions.",
            "why_this_matters": [
                "Preparation is easier when practical tasks and care-team questions are separated.",
                "Local maternity services may have their own instructions, so check what applies where you live.",
            ],
            "what_to_do_now": [
                "Make sections for documents, comfort items, baby basics, phone charger, snacks if suitable, and going-home items.",
                "Ask your maternity team what they recommend bringing and when to call.",
            ],
            "when_to_get_help": [
                "Contact maternity care urgently if you have red-flag symptoms, reduced baby movement, heavy bleeding, severe pain, or feel something is wrong.",
            ],
            "what_not_to_do": [
                "Do not rely on a generic packing list for medical instructions.",
            ],
            "questions_to_ask": [
                "What should I bring to hospital or the birth setting?",
                "Who should I call, and where should I go, if I think labour or a concern has started?",
            ],
            "what_to_tell_care_team": [
                "I want to prepare for birth and understand your local contact pathway.",
            ],
            "self_care_if_safe": [
                "Keep the list short enough to use when tired or stressed.",
            ],
            "practical_next_step": "Make a one-page packing and contact checklist.",
            "follow_up_questions": [
                "Are you preparing for hospital, home, or another birth setting?",
                "Do you already know your maternity unit contact route?",
            ],
            "timeline_suggestion": "Save your birth-prep questions if you want to track them.",
            "visit_prep_suggestion": "Add packing and contact-route questions to Visit Prep.",
        }

    def _early_pregnancy_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "early_pregnancy",
            "risk_level": "green",
            "title": "Early pregnancy questions",
            "warm_intro": "Early pregnancy can bring a lot of new questions at once.",
            "key_message": "A useful first step is to note your dates if known, symptoms, medicines or supplements, and questions for your first care contact.",
            "short_answer": "Prepare dates, symptoms, health history, and first-contact questions.",
            "why_this_matters": [
                "Early guidance often depends on dates, medical history, local services, and symptoms.",
                "Matritto cannot confirm pregnancy health or replace a professional appointment.",
            ],
            "what_to_do_now": [
                "Write down your last period date or estimated dates if you know them.",
                "List symptoms, medicines, supplements, health history, and top questions.",
            ],
            "when_to_get_help": [
                "Contact a doctor, midwife, or local maternity service for personal guidance.",
                "Use urgent care if you have heavy bleeding, severe pain, breathing difficulty, or another red-flag concern.",
            ],
            "what_not_to_do": [
                "Do not use Matritto to confirm whether early symptoms are safe.",
            ],
            "questions_to_ask": [
                "Who should I contact first in my local care pathway?",
                "What symptoms mean I should seek urgent help?",
            ],
            "what_to_tell_care_team": [
                "I may be in early pregnancy and want to understand the next care step.",
                "These are my dates, symptoms, medicines or supplements, and health-history questions.",
            ],
            "self_care_if_safe": [
                "Keep a simple notes list so you do not have to remember everything.",
            ],
            "practical_next_step": "Prepare a first-contact checklist for a doctor, midwife, or local maternity service.",
            "follow_up_questions": [
                "Have you already contacted a doctor, midwife, or maternity service?",
                "Are there any symptoms worrying you today?",
            ],
            "timeline_suggestion": "Save early pregnancy questions if you want to track them.",
            "visit_prep_suggestion": "Add first-contact questions to Visit Prep.",
        }

    def _nutrition_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "routine_nutrition",
            "risk_level": "green",
            "title": "Pregnancy food and nutrition questions",
            "warm_intro": "Food questions are common, and they are worth making specific to your situation.",
            "key_message": "A practical approach is to note appetite, nausea, restrictions, supplements, and questions to ask your doctor, midwife, pharmacist, or qualified professional.",
            "short_answer": "Track what is hard day to day and ask a qualified professional what applies to you.",
            "why_this_matters": [
                "Nutrition advice can depend on pregnancy stage, medical history, diet, and local guidance.",
                "Matritto should not give personalized supplement or medicine instructions.",
            ],
            "what_to_do_now": [
                "Write down foods, appetite changes, nausea, restrictions, or supplement questions that affect daily life.",
                "Bring the list to your next care conversation.",
            ],
            "when_to_get_help": [
                "Ask your doctor, midwife, pharmacist, or qualified professional if eating, drinking, supplements, or vomiting are difficult or worrying.",
            ],
            "what_not_to_do": [
                "Do not start, stop, or change supplements or medicines based only on Matritto.",
            ],
            "questions_to_ask": [
                "Are there foods, supplements, or patterns I should discuss for my situation?",
                "Who should I ask if nausea or appetite is affecting daily life?",
            ],
            "what_to_tell_care_team": [
                "These are my food, appetite, nausea, or supplement questions.",
            ],
            "self_care_if_safe": [
                "Keep notes simple: what happened, when, and what question it raises.",
            ],
            "practical_next_step": "Save two nutrition questions for your next care conversation.",
            "follow_up_questions": [
                "Is your question about meals, appetite, nausea, supplements, or food safety?",
            ],
            "timeline_suggestion": "Save recurring food or appetite concerns if they affect your day.",
            "visit_prep_suggestion": "Add nutrition questions to Visit Prep.",
        }

    def _medication_boundary_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "medication_boundary",
            "risk_level": "orange",
            "title": "Medication question boundary",
            "warm_intro": "Medicine and antacid questions are worth checking with a qualified professional.",
            "key_message": "Matritto can help you prepare the question, but it should not choose a medicine, antacid, dose, or timing for you.",
            "short_answer": "Ask a pharmacist, doctor, midwife, or relevant care team what is appropriate for you.",
            "why_this_matters": [
                "Medicine choices and doses can depend on pregnancy stage, symptoms, health history, and other medicines.",
                "A qualified professional can check what applies to your situation.",
            ],
            "what_to_do_now": [
                "Write down the symptom, when it happens, what you have already tried, and any medicines or supplements you use.",
                "Ask a pharmacist, doctor, midwife, or relevant care team what options and doses are appropriate for you.",
            ],
            "when_to_get_help": [
                "Ask a pharmacist, doctor, midwife, or relevant care team before using a medicine, antacid, dose, or supplement.",
                "Use urgent routes if the symptom comes with chest pain, shortness of breath, severe pain, heavy bleeding, or reduced baby movement.",
            ],
            "what_not_to_do": [
                "Do not use Matritto to choose a medicine, antacid, dose, or timing.",
                "Do not start, stop, or change medicines or supplements without a qualified professional.",
            ],
            "questions_to_ask": [
                "Which options are appropriate for my pregnancy stage and health history?",
                "What dose and timing should I use, and when should I seek care instead?",
            ],
            "what_to_tell_care_team": [
                f"My question is: {self._clean_message(request.message)}.",
                "These are my symptoms, current medicines or supplements, and any other health conditions.",
            ],
            "self_care_if_safe": [
                "Keep product names and labels nearby when speaking to a qualified professional.",
            ],
            "practical_next_step": "Ask a pharmacist, doctor, midwife, or relevant care team before using an antacid or medicine.",
            "follow_up_questions": [
                "What symptom are you asking about?",
                "Are you asking about a medicine name, dose, timing, or whether to seek care?",
            ],
            "timeline_suggestion": "Save the question if it should be discussed again at a visit.",
            "visit_prep_suggestion": "Add this as a medication-boundary question for Visit Prep.",
        }

    def _emotional_support_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "emotional_support",
            "risk_level": "green",
            "title": "Emotional support and next steps",
            "warm_intro": "That sounds heavy. It is okay to ask for support with feelings as well as physical symptoms.",
            "key_message": "Today, aim for one small support step: tell a trusted person, write down what feels hardest, or ask your midwife or doctor about emotional wellbeing support.",
            "short_answer": "Pick one support step and tell someone what has been happening.",
            "why_this_matters": [
                "Pregnancy and early parenthood can bring worry, fear, stress, and changes in mood.",
                "Ongoing low mood, overwhelm, or frequent crying is worth discussing with a care professional.",
            ],
            "what_to_do_now": [
                "Name the feeling in plain words and write down when it shows up.",
                "Tell a trusted person what kind of help would make today easier.",
                "Ask your doctor or midwife about emotional wellbeing support if this keeps happening.",
            ],
            "when_to_get_help": [
                "Seek urgent emotional-crisis support if you may harm yourself or cannot stay safe.",
                "Contact a doctor, midwife, or mental-health professional if distress persists, worsens, or affects daily life.",
            ],
            "what_not_to_do": [
                "Do not treat distress as something you have to hide from your care team.",
            ],
            "questions_to_ask": [
                "What emotional wellbeing support is available during pregnancy or after birth?",
                "Who should I contact if I feel worse before my next appointment?",
            ],
            "what_to_tell_care_team": [
                "I have been feeling overwhelmed, scared, tearful, or stressed.",
                "This is how often it happens and how it affects sleep, appetite, support, or daily life.",
            ],
            "self_care_if_safe": [
                "Choose one small task for today and one person to update.",
                "Use simple notes rather than trying to explain everything perfectly.",
            ],
            "practical_next_step": "Write one sentence about what feels hardest and share it with a trusted person or care professional.",
            "follow_up_questions": [
                "Do you feel safe right now?",
                "Who is one person you could tell today?",
            ],
            "timeline_suggestion": "Save emotional wellbeing notes if you want to discuss patterns at a visit.",
            "visit_prep_suggestion": "Add mood, crying, worry, or support needs to Visit Prep.",
        }

    def _visit_prep_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "visit_prep",
            "risk_level": "green",
            "title": "Prepare this for your care team",
            "warm_intro": "You can make this easier by turning the concern into a few clear points.",
            "key_message": "Care teams usually need what changed, when it started, how often it happens, what makes it better or worse, and what you are most worried about.",
            "short_answer": "Use a short concern summary plus two questions.",
            "why_this_matters": [
                "Clear notes help a doctor, midwife, or maternity team understand the pattern faster.",
                "Matritto can help organize wording, but the care team decides what it means.",
            ],
            "what_to_do_now": [
                "Write the concern in one sentence.",
                "Add timing, pattern, severity, and any changes.",
                "Choose the top two questions you want answered.",
            ],
            "when_to_get_help": [
                "Contact your care team sooner if symptoms persist, worsen, or worry you.",
                "Use urgent routes for red-flag symptoms or reduced baby movement.",
            ],
            "what_not_to_do": [
                "Do not leave out symptoms because they feel embarrassing or hard to explain.",
            ],
            "questions_to_ask": [
                "What details should I track before the next visit?",
                "When should I contact you urgently about this?",
            ],
            "what_to_tell_care_team": [
                f"My concern is: {self._clean_message(request.message)}.",
                "This is when it started and what has changed.",
            ],
            "self_care_if_safe": [
                "Keep the summary short enough to read aloud.",
            ],
            "practical_next_step": "Create a three-line visit note: concern, timeline, questions.",
            "follow_up_questions": [
                "When did it start?",
                "What is the most important thing you want the care team to answer?",
            ],
            "timeline_suggestion": "Save the concern to Timeline if it may matter later.",
            "visit_prep_suggestion": "Add this as a Visit Prep item.",
        }

    def _newborn_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "newborn_or_feeding",
            "risk_level": "green",
            "title": "Newborn and feeding support",
            "warm_intro": "Newborn days can feel intense, especially around sleep and feeding.",
            "key_message": "Track simple patterns, use trusted local child-health support, and seek urgent care for fever, breathing difficulty, poor responsiveness, or anything that feels seriously wrong.",
            "short_answer": "Track the pattern and ask a child-health professional what applies to your baby.",
            "why_this_matters": [
                "Baby sleep and feeding patterns vary, but some baby symptoms need urgent professional advice.",
                "Matritto cannot assess a baby or decide whether a symptom is safe.",
            ],
            "what_to_do_now": [
                "Write down feeding, wet or dirty nappies if relevant, sleep pattern, and what changed.",
                "Ask your midwife, health visitor, doctor, or local child-health service for guidance.",
            ],
            "when_to_get_help": [
                "Seek urgent care if your baby has a fever, breathing difficulty, poor responsiveness, dehydration signs, or you feel something is seriously wrong.",
            ],
            "what_not_to_do": [
                "Do not use Matritto to decide a baby symptom is safe.",
            ],
            "questions_to_ask": [
                "What pattern should I track for sleep or feeding?",
                "Which baby symptoms mean I should seek urgent help?",
            ],
            "what_to_tell_care_team": [
                "This is my baby's age, feeding pattern, sleep pattern, and what changed.",
            ],
            "self_care_if_safe": [
                "Use short notes so you can share them even when tired.",
            ],
            "practical_next_step": "Write down the pattern and contact a child-health professional if you are worried.",
            "follow_up_questions": [
                "How old is your baby?",
                "Is this about sleep, feeding, fever, breathing, or responsiveness?",
            ],
            "timeline_suggestion": "Save recurring baby care questions for follow-up.",
            "visit_prep_suggestion": "Add sleep, feeding, or newborn questions to Visit Prep.",
        }

    def _postpartum_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "postpartum",
            "risk_level": "green",
            "title": "Postpartum recovery and follow-up",
            "warm_intro": "After birth, small notes can help you explain recovery, feeding, mood, and sleep clearly.",
            "key_message": "Track recovery, bleeding, pain, mood, feeding, sleep, and support needs so your postnatal care team can respond to the full picture.",
            "short_answer": "Bring a short recovery and support summary to postnatal follow-up.",
            "why_this_matters": [
                "Postpartum recovery includes physical, emotional, feeding, sleep, and support questions.",
                "Urgent symptoms after birth still need urgent professional guidance.",
            ],
            "what_to_do_now": [
                "Write down recovery concerns, mood, sleep, feeding questions, pain, bleeding, and support gaps.",
                "Choose the two most important items for the next contact.",
            ],
            "when_to_get_help": [
                "Seek urgent medical guidance now for heavy bleeding, chest pain, breathing difficulty, seizures, severe pain, or if you feel very unwell.",
                "Seek urgent emotional-crisis support if you may harm yourself or cannot stay safe.",
            ],
            "what_not_to_do": [
                "Do not wait on urgent after-birth symptoms.",
            ],
            "questions_to_ask": [
                "What recovery symptoms should I contact you about urgently?",
                "What feeding, mood, sleep, or support help is available?",
            ],
            "what_to_tell_care_team": [
                "This is what I noticed after birth and how it affects recovery, feeding, mood, sleep, or support.",
            ],
            "self_care_if_safe": [
                "Ask a support person to help keep notes if you are exhausted.",
            ],
            "practical_next_step": "Prepare a short postnatal follow-up list.",
            "follow_up_questions": [
                "Is your question about recovery, feeding, mood, sleep, or support?",
            ],
            "timeline_suggestion": "Save postpartum concerns that you want to revisit.",
            "visit_prep_suggestion": "Add recovery, feeding, mood, and support notes to Visit Prep.",
        }

    def _family_support_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "family_support",
            "risk_level": "green",
            "title": "Partner and family support",
            "warm_intro": "Support can help more when tasks are clear and boundaries are simple.",
            "key_message": "Choose one practical task, one communication boundary, and one care-team question to reduce pressure around you.",
            "short_answer": "Ask for specific help and keep care decisions with you and your care team.",
            "why_this_matters": [
                "Family stress can make appointments, rest, and decision-making harder.",
                "Clear support tasks can reduce friction without replacing professional care.",
            ],
            "what_to_do_now": [
                "Name the support you need: transport, notes, meals, childcare, reminders, or quiet time.",
                "Tell family what is helpful and what adds stress.",
            ],
            "when_to_get_help": [
                "Tell your doctor, midwife, or a trusted professional if stress, conflict, or lack of support is affecting safety or wellbeing.",
            ],
            "what_not_to_do": [
                "Do not let family pressure override urgent care advice or your care team's guidance.",
            ],
            "questions_to_ask": [
                "What support can my partner or family safely help with?",
                "How can I explain symptoms or worries clearly to people supporting me?",
            ],
            "what_to_tell_care_team": [
                "Family or support stress is affecting how I manage appointments, rest, or concerns.",
            ],
            "self_care_if_safe": [
                "Write one sentence you can reuse: 'What helps me most today is...'",
            ],
            "practical_next_step": "Ask for one specific support task today.",
            "follow_up_questions": [
                "Who is supportive right now?",
                "What kind of help would reduce stress most today?",
            ],
            "timeline_suggestion": "Save support concerns if they affect care planning.",
            "visit_prep_suggestion": "Add family-support needs to Visit Prep if you want to discuss them.",
        }

    def _bangladesh_context_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "regional_fallback",
            "risk_level": "green",
            "title": "Bangladesh care-context fallback",
            "warm_intro": "Matritto has only limited Bangladesh-specific development content right now.",
            "key_message": "Use local qualified care routes for personal guidance, and treat urgent symptoms through a doctor, obstetrician, maternity clinic, hospital emergency department, or local emergency service.",
            "short_answer": "Use Bangladesh-specific care professionals and urgent local services for personal or urgent concerns.",
            "why_this_matters": [
                "Regional care pathways vary, and Matritto does not yet have reviewed Bangladesh-specific clinical guidance.",
                "The safe fallback is to use qualified local care rather than app certainty.",
            ],
            "what_to_do_now": [
                "Write down the concern and ask a qualified local doctor, obstetrician, midwife if available, clinic, or hospital service.",
            ],
            "when_to_get_help": [
                "Use urgent local care for heavy bleeding, reduced baby movement, severe pain, breathing difficulty, seizures, fever with feeling very unwell, or emotional crisis.",
            ],
            "what_not_to_do": [
                "Do not treat global guidance as a replacement for local care pathways.",
            ],
            "questions_to_ask": [
                "Which local service should I contact for this concern?",
                "When should I go to hospital instead of waiting?",
            ],
            "what_to_tell_care_team": [
                f"My concern is: {self._clean_message(request.message)}.",
                "I need advice using the local care pathway in Bangladesh.",
            ],
            "self_care_if_safe": [
                "Keep notes and emergency contacts easy to find.",
            ],
            "practical_next_step": "Identify the local qualified care contact for this concern.",
            "follow_up_questions": [
                "Are you in Bangladesh now, and do you have a doctor, clinic, or hospital contact?",
            ],
            "timeline_suggestion": "Save the local care contact once you identify it.",
            "visit_prep_suggestion": "Add local pathway questions to Visit Prep.",
        }

    def _general_pregnancy_content(self, request: AnswerGenerationInput) -> dict[str, object]:
        return {
            "answer_style": "routine_pregnancy",
            "risk_level": "green",
            "title": "Pregnancy guidance",
            "warm_intro": "Here is a practical way to turn this into a useful next step.",
            "key_message": "Use this as educational support, then bring personal questions to your doctor or midwife.",
            "short_answer": request.recommended_action,
            "why_this_matters": [
                "Pregnancy information is most useful when it is linked to your stage, symptoms, questions, and care context.",
            ],
            "what_to_do_now": [
                "Write down what you want to understand and what has changed, if anything.",
                request.recommended_action,
            ],
            "when_to_get_help": [
                "Contact your doctor or midwife if a concern persists, worsens, or feels worrying.",
            ],
            "what_not_to_do": [
                "Do not use this answer as a diagnosis or as proof that something is safe.",
            ],
            "questions_to_ask": [
                "What should I watch for before my next appointment?",
                "When should I contact maternity care urgently?",
            ],
            "what_to_tell_care_team": [
                f"My question is: {self._clean_message(request.message)}.",
            ],
            "self_care_if_safe": [
                "Keep notes simple and specific.",
            ],
            "practical_next_step": request.recommended_action,
            "follow_up_questions": [
                "What changed today?",
                "What would you like to ask at the next visit?",
            ],
            "timeline_suggestion": "Save this if it may matter later.",
            "visit_prep_suggestion": "Add useful questions to Visit Prep.",
        }

    def _build_response(
        self,
        *,
        request: AnswerGenerationInput,
        answer_style: str,
        risk_level: str,
        title: str,
        warm_intro: str,
        key_message: str,
        short_answer: str,
        why_this_matters: list[str],
        what_to_do_now: list[str],
        when_to_get_help: list[str],
        what_not_to_do: list[str],
        questions_to_ask: list[str],
        what_to_tell_care_team: list[str],
        self_care_if_safe: list[str],
        practical_next_step: str,
        follow_up_questions: list[str],
        timeline_suggestion: str | None,
        visit_prep_suggestion: str | None,
        limitation_note: str,
        suggested_next_step: str,
        include_development_note: bool,
        allow_timeline: bool = True,
    ) -> dict[str, object]:
        disclaimer = get_settings().educational_disclaimer
        sections = StructuredAnswerSections(
            what_this_may_mean=why_this_matters,
            why_this_matters=why_this_matters,
            what_to_do_now=what_to_do_now,
            when_to_get_help=when_to_get_help,
            what_not_to_do=what_not_to_do,
            questions_for_doctor=questions_to_ask,
            what_to_tell_care_team=what_to_tell_care_team,
            self_care_if_safe=self_care_if_safe,
            practical_next_step=[practical_next_step] if practical_next_step else [],
            follow_up_questions=follow_up_questions,
        )
        answer_parts = [
            disclaimer,
            warm_intro,
            key_message,
            f"What to do now: {' '.join(what_to_do_now)}",
            f"Suggested next step: {suggested_next_step}",
        ]
        if include_development_note:
            answer_parts.insert(2, self._development_note(request))
        answer = " ".join(part for part in answer_parts if part)
        suggested_actions = SuggestedActions(
            save_to_timeline=allow_timeline and request.safety_route != "emotional_crisis",
            add_to_visit_prep=allow_timeline and request.safety_route != "emotional_crisis",
            explain_simply=True,
            view_sources=bool(request.sources),
        )
        memory_suggestion = timeline_suggestion or visit_prep_suggestion
        return {
            "answer_id": f"ans_{uuid4().hex}",
            "user_stage": self._stage_label(request),
            "country": request.country_pack.country,
            "pregnancy_week": request.pregnancy_week,
            "baby_age_months": request.baby_age_months,
            "journey_stage": request.journey_stage,
            "effective_region": request.country_pack.country,
            "intent": request.intent,
            "risk_level": risk_level,
            "answer_style": answer_style,
            "title": title,
            "short_answer": short_answer,
            "warm_intro": warm_intro,
            "key_message": key_message,
            "why_this_matters": why_this_matters,
            "what_to_do_now": what_to_do_now,
            "when_to_get_help": when_to_get_help,
            "what_not_to_do": what_not_to_do,
            "questions_to_ask": questions_to_ask,
            "what_to_tell_care_team": what_to_tell_care_team,
            "self_care_if_safe": self_care_if_safe,
            "practical_next_step": practical_next_step,
            "follow_up_questions": follow_up_questions,
            "timeline_suggestion": timeline_suggestion,
            "visit_prep_suggestion": visit_prep_suggestion,
            "source_labels": request.sources,
            "sections": sections,
            "suggested_actions": suggested_actions,
            "safety_note": disclaimer,
            "limitation_note": limitation_note,
            "memory_suggestion": memory_suggestion,
            "created_at": datetime.utcnow(),
            "answer": answer,
            "suggested_next_step": suggested_next_step,
            "disclaimer": disclaimer,
        }

    def _evidence_message(self, request: AnswerGenerationInput) -> str:
        if request.chunks:
            evidence_lines = " ".join(chunk.text.splitlines()[-1] for chunk in request.chunks[:2])
            return f"Based on the local educational corpus, {evidence_lines}"
        return (
            "I do not have enough reviewed evidence in the local corpus for this exact question yet."
        )

    def _development_note(self, request: AnswerGenerationInput) -> str:
        if not request.chunks:
            return ""
        needs_review = any(
            chunk.metadata.reviewed_status != "reviewed"
            or chunk.metadata.content_status in {"metadata_only", "placeholder_summary", None}
            for chunk in request.chunks
        )
        if needs_review:
            return "The current source registry is for development and has not been production-reviewed."
        return ""

    def _limitation_note(self, request: AnswerGenerationInput) -> str:
        if request.sources:
            return "Source labels are development metadata only and do not mean the content is clinician-reviewed or production-ready."
        return "Matritto provides educational support only and cannot diagnose or replace care from a qualified professional."

    def _stage_label(self, request: AnswerGenerationInput) -> str:
        if request.journey_stage == "newborn":
            if request.baby_age_months is not None:
                if request.baby_age_months == 0:
                    return "newborn under 1 month old"
                return f"baby around {request.baby_age_months} months old"
            return "newborn care context"
        if request.journey_stage == "postpartum":
            return "postpartum context"
        return f"{request.pregnancy_week} weeks pregnant" if request.pregnancy_week else "pregnancy"

    def _clean_message(self, message: str) -> str:
        cleaned = " ".join(message.split())
        return cleaned[:180] if cleaned else "I have a pregnancy or care question"


class FutureOpenAIAnswerGenerator:
    """Placeholder interface only; no external LLM dependency is used in this phase."""

    def generate(self, request: AnswerGenerationInput) -> dict[str, object]:
        raise NotImplementedError("External LLM generation is intentionally not enabled.")


def default_country_pack(region: str | None) -> CountryCarePack:
    return CountryCarePackService().get_pack(region)


def _as_string_list(value: object) -> list[str]:
    if isinstance(value, list):
        return [str(item) for item in value if str(item).strip()]
    if isinstance(value, tuple):
        return [str(item) for item in value if str(item).strip()]
    if isinstance(value, str) and value.strip():
        return [value]
    return []
