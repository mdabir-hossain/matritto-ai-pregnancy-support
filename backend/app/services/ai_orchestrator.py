from datetime import date

from app.core.config import get_settings
from app.rag.metadata import RetrievedChunk
from app.ml.intent_classifier.intent_classifier_service import IntentClassifierService
from app.schemas.chat import StructuredAnswerSections
from app.schemas.common import SourceLabel
from app.services.answer_generation import AnswerGenerationInput, SafeStructuredAnswerGenerator, default_country_pack
from app.services.context_completeness_service import (
    ContextCompletenessAssessment,
    ContextCompletenessService,
    has_medication_boundary,
    infer_baby_age_months,
    infer_journey_stage,
)
from app.services.pregnancy_stage_service import PregnancyStageService
from app.services.rag_service import RAGService
from app.services.response_validator import ResponseValidator
from app.services.safety_router import SafetyRouter
from app.services.symptom_library_service import SymptomLibraryService


class AIOrchestrator:
    def __init__(self) -> None:
        self.safety_router = SafetyRouter()
        self.stage_service = PregnancyStageService()
        self.rag_service = RAGService()
        self.response_validator = ResponseValidator()
        self.intent_classifier = IntentClassifierService()
        self.answer_generator = SafeStructuredAnswerGenerator()
        self.context_service = ContextCompletenessService()
        self.symptom_library = SymptomLibraryService()

    def answer(
        self,
        *,
        message: str,
        due_date: date,
        symptoms: list[str] | None = None,
        language: str = "en",
        region: str = "global",
    ) -> dict[str, object]:
        symptoms = symptoms or []
        combined_text = " ".join([message, *symptoms])
        symptom_categories = self.symptom_library.category_keys(combined_text)
        symptom_coverage_notes = self.symptom_library.coverage_notes(combined_text)
        route = self.safety_router.classify(combined_text)
        nlp_result = self.intent_classifier.classify(combined_text)
        if route.route == "routine" and nlp_result.safety_route_prediction in {"urgent", "emotional_crisis"}:
            route = self.safety_router.classify("symptom")
        disclaimer = get_settings().educational_disclaimer
        intent = self._classify_intent(message, symptoms, safety_route=route.route, nlp_intent=nlp_result.intent_label)
        intent = self._apply_symptom_library_intents(intent, symptom_categories=symptom_categories)
        context_assessment = self.context_service.assess(
            message=message,
            symptoms=symptoms,
            safety_route=route.route,
            intent=intent,
            default_region=region,
        )
        intent = self._apply_context_intents(intent, context_assessment=context_assessment)
        country_pack = default_country_pack(context_assessment.region)

        if route.route == "emotional_crisis":
            generated = self.answer_generator.generate(
                AnswerGenerationInput(
                    message=message,
                    pregnancy_week=None,
                    safety_route=route.route,
                    recommended_action=route.recommended_action,
                    intent=intent,
                    country_pack=country_pack,
                    sources=[],
                    chunks=[],
                    journey_stage=context_assessment.journey_stage,
                    baby_age_months=context_assessment.baby_age_months,
                )
            )
            generated = self._apply_context_assessment(generated, context_assessment=context_assessment)
            generated = self._apply_symptom_library_fields(
                generated,
                symptom_categories=symptom_categories,
                symptom_coverage_notes=symptom_coverage_notes,
            )
            return self._validated_result(route_name=route.route, sources=[], **generated)

        try:
            pregnancy_week, _ = self.stage_service.get_stage(due_date)
        except ValueError:
            answer = (
                f"{disclaimer} I could not calculate pregnancy stage from the due date provided. "
                "Please check the date and use this as preparation for a care conversation."
            )
            generated = self.answer_generator.generate(
                AnswerGenerationInput(
                    message=message,
                    pregnancy_week=None,
                    safety_route=route.route,
                    recommended_action="Check the due date and contact your doctor or midwife about concerns.",
                    intent=intent,
                    country_pack=country_pack,
                    sources=[],
                    chunks=[],
                    journey_stage=context_assessment.journey_stage,
                    baby_age_months=context_assessment.baby_age_months,
                )
            )
            generated["answer"] = answer
            generated["key_message"] = answer
            generated = self._apply_context_assessment(generated, context_assessment=context_assessment)
            generated = self._apply_symptom_library_fields(
                generated,
                symptom_categories=symptom_categories,
                symptom_coverage_notes=symptom_coverage_notes,
            )
            return self._validated_result(
                route_name=route.route,
                sources=[],
                **generated,
            )

        topic = self._infer_topic(message, symptoms, nlp_topic=nlp_result.topic)
        if "baby_movement" in intent:
            topic = "warning_signs"
        retrieval_query = message + " " + " ".join(symptoms)
        if symptom_categories:
            retrieval_query = f"{retrieval_query} {' '.join(symptom_categories).replace('_', ' ')}"
        if "baby_movement" in intent:
            retrieval_query = f"{retrieval_query} reduced fetal movement reduced baby movement"
        journey_stage = context_assessment.journey_stage
        display_pregnancy_week = pregnancy_week if journey_stage == "pregnancy" else None
        chunks = self.rag_service.search(
            retrieval_query,
            pregnancy_week=display_pregnancy_week,
            topic=topic,
            urgency=route.route,
            language=language,
            journey_stage=journey_stage,
            region=context_assessment.region,
        )
        sources = [self._source_label(chunk) for chunk in chunks]
        generated = self.answer_generator.generate(
            AnswerGenerationInput(
                message=message,
                pregnancy_week=display_pregnancy_week,
                safety_route=route.route,
                recommended_action=route.recommended_action,
                intent=intent,
                country_pack=country_pack,
                sources=sources,
                chunks=chunks,
                journey_stage=journey_stage,
                baby_age_months=context_assessment.baby_age_months,
            )
        )
        generated = self._apply_context_assessment(generated, context_assessment=context_assessment)
        generated = self._apply_symptom_library_fields(
            generated,
            symptom_categories=symptom_categories,
            symptom_coverage_notes=symptom_coverage_notes,
        )
        return self._validated_result(
            route_name=route.route,
            sources=sources,
            **generated,
        )

    def _apply_context_assessment(
        self,
        generated: dict[str, object],
        *,
        context_assessment: ContextCompletenessAssessment,
    ) -> dict[str, object]:
        generated["journey_stage"] = context_assessment.journey_stage
        generated["baby_age_months"] = context_assessment.baby_age_months
        generated["needs_follow_up"] = context_assessment.needs_follow_up
        generated["follow_up_mode"] = context_assessment.follow_up_mode
        generated["missing_context"] = context_assessment.missing_context
        generated["clarification_questions"] = context_assessment.clarification_questions
        generated["answer_permission_level"] = context_assessment.answer_permission_level
        generated["context_summary"] = context_assessment.context_summary
        if context_assessment.clarification_questions:
            generated["follow_up_questions"] = context_assessment.clarification_questions
            sections = generated.get("sections")
            if isinstance(sections, StructuredAnswerSections):
                sections.follow_up_questions = context_assessment.clarification_questions
        return generated

    def _apply_symptom_library_fields(
        self,
        generated: dict[str, object],
        *,
        symptom_categories: list[str],
        symptom_coverage_notes: list[str],
    ) -> dict[str, object]:
        generated["symptom_categories"] = symptom_categories
        generated["symptom_coverage_notes"] = symptom_coverage_notes
        if symptom_coverage_notes and generated.get("answer_style") == "symptom_caution":
            existing = generated.get("what_to_tell_care_team")
            if isinstance(existing, list):
                generated["what_to_tell_care_team"] = [
                    *existing,
                    "Symptom-library note: " + symptom_coverage_notes[0],
                ]
                sections = generated.get("sections")
                if isinstance(sections, StructuredAnswerSections):
                    sections.what_to_tell_care_team = generated["what_to_tell_care_team"]
        return generated

    def _apply_symptom_library_intents(
        self,
        intent: list[str],
        *,
        symptom_categories: list[str],
    ) -> list[str]:
        if not symptom_categories:
            return intent
        enriched = [*intent, "symptom_library"]
        enriched.extend(f"symptom_{category}" for category in symptom_categories)
        return list(dict.fromkeys(enriched))

    def _apply_context_intents(
        self,
        intent: list[str],
        *,
        context_assessment: ContextCompletenessAssessment,
    ) -> list[str]:
        enriched = list(intent)
        if context_assessment.journey_stage == "newborn":
            enriched.append("newborn_care")
        if context_assessment.journey_stage == "postpartum":
            enriched.append("postpartum")
        return list(dict.fromkeys(enriched))

    def _validated_result(
        self,
        *,
        route_name: str,
        answer: str,
        suggested_next_step: str,
        sources: list[SourceLabel],
        disclaimer: str,
        **structured_fields: object,
    ) -> dict[str, object]:
        validation = self.response_validator.validate(answer, route=route_name)
        if validation.is_valid:
            structured_fields["validator_status"] = "passed"
            structured_fields["validator_issues"] = []
            return {
                "safety_route": route_name,
                "answer": answer,
                "suggested_next_step": suggested_next_step,
                "sources": sources,
                "disclaimer": disclaimer,
                **structured_fields,
            }
        corrected = validation.corrected_response or answer
        if route_name in {"urgent", "emotional_crisis"}:
            suggested_next_step = corrected
        structured_fields["short_answer"] = corrected
        structured_fields["key_message"] = corrected
        structured_fields["validator_status"] = "corrected_fallback"
        structured_fields["validator_issues"] = validation.issues
        return {
            "safety_route": route_name,
            "answer": corrected,
            "suggested_next_step": suggested_next_step,
            "sources": sources,
            "disclaimer": disclaimer,
            **structured_fields,
        }

    def _classify_intent(
        self,
        message: str,
        symptoms: list[str],
        *,
        safety_route: str,
        nlp_intent: str | None = None,
    ) -> list[str]:
        text = f"{message} {' '.join(symptoms)}".lower()
        intents = ["pregnancy"]
        if any(
            phrase in text
            for phrase in [
                "reduced fetal movement",
                "reduced baby movement",
                "baby not moving",
                "baby is not moving",
                "baby is moving less",
                "baby moving less",
                "baby move less",
                "less kick",
                "less kicks",
                "fewer kicks",
                "kick less",
                "kicking less",
                "move less today",
                "moving less today",
                "less movement",
                "less movements",
                "fewer movements",
                "movement changed",
                "changed movement",
                "moving differently",
                "not moving like usual",
                "not as many kicks",
            ]
        ):
            intents.append("baby_movement")
        if symptoms or safety_route in {"caution", "urgent"} or any(term in text for term in ["symptom", "pain", "bleeding", "movement", "moving", "kick", "kicks"]):
            intents.append("symptom_risk")
        if safety_route == "urgent":
            intents.append("urgent_maternal")
        if any(term in text for term in ["visit", "appointment", "doctor", "midwife", "question", "ask"]) or safety_route in {"urgent", "caution"}:
            intents.append("visit_prep_candidate")
        if any(term in text for term in ["trying for a baby", "planning for a baby", "preconception", "before pregnancy", "start trying"]):
            intents.append("pregnancy_planning")
        if any(term in text for term in ["early pregnancy", "positive test", "first trimester", "just found out"]):
            intents.append("early_pregnancy")
        if any(term in text for term in ["birth", "labour", "labor", "hospital bag", "pack for hospital", "delivery"]):
            intents.append("birth_preparation")
        if any(
            term in text
            for term in [
                "newborn",
                "baby is not sleeping",
                "baby not sleeping",
                "baby sleep",
                "first year",
                "baby has a fever",
                "baby fever",
                "baby under 3 months",
                "new baby hot",
                "poor feeding",
                "blue lips",
                "blue tongue",
                "unusual sleepiness",
            ]
        ):
            intents.append("newborn_care")
        if any(term in text for term in ["breastfeeding", "feeding", "latch", "formula", "bottle"]):
            intents.append("feeding_support")
        if any(term in text for term in ["gave birth", "had my baby", "after birth", "postpartum", "postnatal"]):
            intents.append("postpartum")
        if any(term in text for term in ["food", "nutrition", "eat", "vitamin", "supplement", "appetite", "craving", "cravings", "water"]):
            intents.append("nutrition")
        if has_medication_boundary(text) or "take something" in text:
            intents.append("medication_boundary")
        if any(term in text for term in ["scared", "overwhelmed", "crying", "tearful", "stressed", "stress", "anxious", "worried", "sad", "low mood", "family"]):
            intents.append("emotional_support")
        if any(term in text for term in ["family", "partner", "support person", "co-parent", "birth partner"]):
            intents.append("partner_support")
        if "bangladesh" in text:
            intents.append("bangladesh_context")
        if nlp_intent and nlp_intent not in {"unknown", "urgent_red_flag"}:
            if nlp_intent == "emotional_crisis" and safety_route != "emotional_crisis":
                return list(dict.fromkeys(intents))
            intents.append(nlp_intent)
        return list(dict.fromkeys(intents))

    def _infer_topic(self, message: str, symptoms: list[str], *, nlp_topic: str | None = None) -> str | None:
        text = f"{message} {' '.join(symptoms)}".lower()
        if any(
            term in text
            for term in [
                "baby has a fever",
                "baby fever",
                "newborn fever",
                "baby under 3 months",
                "new baby hot",
                "poor feeding",
                "blue lips",
                "blue tongue",
                "unusual sleepiness",
            ]
        ):
            return "baby_urgent_care"
        if "movement" in text or "moving" in text or "kick" in text or "kicks" in text:
            return "warning_signs"
        if any(
            term in text
            for term in [
                "severe headache",
                "blurry vision",
                "flashing lights",
                "sudden swelling",
                "severe abdominal pain",
                "chest pain",
                "shortness of breath",
                "heavy bleeding",
                "high temperature",
                "blue lips",
                "poor feeding",
            ]
        ):
            return "warning_signs"
        if "bangladesh" in text:
            return "bangladesh_context"
        if has_medication_boundary(text) or "take something" in text:
            return "symptoms"
        if any(term in text for term in ["trying for a baby", "planning for a baby", "preconception", "before pregnancy", "start trying"]):
            return "pregnancy_planning"
        if any(term in text for term in ["early pregnancy", "positive test", "first trimester", "just found out"]):
            return "early_pregnancy"
        if any(term in text for term in ["scared", "overwhelmed", "crying", "tearful", "stressed", "stress", "anxious", "worried"]):
            return "emotional_wellbeing"
        if any(term in text for term in ["hospital bag", "pack for hospital", "birth plan", "birth preparation", "labour", "labor", "delivery"]):
            return "birth_preparation"
        if any(term in text for term in ["newborn", "baby is not sleeping", "baby not sleeping", "baby sleep", "first year"]):
            return "newborn_care"
        if any(term in text for term in ["breastfeeding", "feeding", "latch", "formula", "bottle"]):
            return "feeding_support"
        if "support person" in text or "partner" in text:
            return "partner_support"
        if "appointment" in text or "visit" in text or "midwife" in text or "doctor" in text:
            return "appointment_prep"
        if (
            "food" in text
            or "nutrition" in text
            or "eat" in text
            or "vitamin" in text
            or "supplement" in text
            or "appetite" in text
            or "craving" in text
            or "cravings" in text
            or "water" in text
        ):
            return "nutrition"
        if "postpartum" in text or "postnatal" in text or "after birth" in text:
            return "postpartum"
        if symptoms or "symptom" in text or "pain" in text or "nausea" in text:
            return "symptoms"
        if nlp_topic and nlp_topic not in {"safety", "unknown"}:
            return nlp_topic
        return "week_guidance"

    def _infer_journey_stage(self, topic: str | None, message: str) -> str:
        text = message.lower()
        if topic in {"postpartum", "feeding_support"}:
            return "postpartum"
        if topic in {"newborn_care", "baby_urgent_care"}:
            return "newborn"
        if topic == "partner_support":
            return "partner_support"
        if topic == "bangladesh_context":
            return "general"
        if "after birth" in text or "postpartum" in text or "postnatal" in text:
            return "postpartum"
        return "pregnancy"

    def _infer_context(
        self,
        message: str,
        symptoms: list[str],
        *,
        default_region: str,
    ) -> dict[str, object]:
        text = f"{message} {' '.join(symptoms)}".lower()
        region = "Bangladesh" if "bangladesh" in text else default_region
        baby_age_months = infer_baby_age_months(text)
        journey_stage = infer_journey_stage(text, intent=[], baby_age_months=baby_age_months)
        if journey_stage == "newborn":
            return {"journey_stage": "newborn", "region": region, "baby_age_months": baby_age_months}
        if journey_stage == "postpartum":
            return {"journey_stage": "postpartum", "region": region, "baby_age_months": baby_age_months}
        return {"journey_stage": "pregnancy", "region": region, "baby_age_months": baby_age_months}

    def _has_postpartum_context(self, text: str) -> bool:
        return any(
            phrase in text
            for phrase in [
                "gave birth",
                "had my baby",
                "after birth",
                "postpartum",
                "postnatal",
                "after delivery",
            ]
        )

    def _has_newborn_context(self, text: str) -> bool:
        return any(
            phrase in text
            for phrase in [
                "newborn",
                "baby under 3 months",
                "baby is 3 weeks old",
                "baby has a fever",
                "baby fever",
                "blue lips",
                "poor feeding",
                "unusual sleepiness",
            ]
        )

    def _infer_baby_age_months(self, text: str) -> int | None:
        return infer_baby_age_months(text)

    def _compose_answer(self, *, message: str, chunks: list[RetrievedChunk], route_name: str, disclaimer: str) -> str:
        if not chunks:
            return (
                f"{disclaimer} I do not have enough reviewed evidence in the local corpus for this question yet. "
                "A useful next step is to write down your concern and ask your doctor or midwife."
            )
        evidence_lines = " ".join(chunk.text.splitlines()[-1] for chunk in chunks[:2])
        prefix = "This may be worth discussing with your doctor or midwife. " if route_name == "caution" else ""
        review_note = (
            "The current source registry is for development and has not been production-reviewed. "
            if any(
                chunk.metadata.reviewed_status != "reviewed"
                or chunk.metadata.content_status in {"metadata_only", "placeholder_summary", None}
                for chunk in chunks
            )
            else ""
        )
        return (
            f"{disclaimer} {prefix}{review_note}Based on the local educational corpus, {evidence_lines} "
            "Suggested next step: use this to prepare a question for your care team."
        )

    def _source_label(self, chunk: RetrievedChunk) -> SourceLabel:
        metadata = chunk.metadata
        return SourceLabel(
            source_id=metadata.source_id,
            title=metadata.title,
            citation=metadata.citation,
            reviewed_status=metadata.reviewed_status,
            chunk_id=chunk.chunk_id,
            citation_label=metadata.source_citation_label or metadata.citation_label or metadata.citation,
            citation_url=metadata.source_citation_url or metadata.citation_url,
            evidence_level=metadata.source_evidence_level or metadata.evidence_level,
            publisher=metadata.source_publisher,
            region=metadata.region,
            content_status=metadata.content_status,
            governance_status=metadata.governance_status,
            summary_type=metadata.summary_type,
        )
