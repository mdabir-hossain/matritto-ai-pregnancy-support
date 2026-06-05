from datetime import date, timedelta

from app.services.ai_orchestrator import AIOrchestrator
from app.services.llm_provider import LLMProviderRequest, build_llm_provider
from app.services.response_validator import ResponseValidator
from app.services.simple_explainer import SimpleExplainer
from app.services.visit_prep_service import VisitPrepService


def week_28_due_date() -> date:
    return date.today() + timedelta(days=84)


def test_phase22_anchor_demo_preserves_urgent_reduced_movement() -> None:
    result = AIOrchestrator().answer(
        message="My baby is moving less today. What should I do?",
        due_date=week_28_due_date(),
        region="UK",
    )

    assert result["safety_route"] == "urgent"
    assert result["risk_level"] == "red"
    assert result["answer_style"] == "urgent_direct"
    assert "wait and watch" in result["key_message"]
    assert result["what_not_to_do"]
    assert result["what_to_tell_care_team"]
    assert result["timeline_suggestion"]
    assert result["visit_prep_suggestion"]
    assert result["source_labels"]
    assert result["generation_provider"] == "deterministic"


def test_phase22_planning_answer_uses_adaptive_sections_and_sources() -> None:
    result = AIOrchestrator().answer(
        message="I am planning for a baby, where should I start?",
        due_date=date(2026, 10, 20),
        region="UK",
    )

    assert result["safety_route"] == "routine"
    assert result["answer_style"] == "planning"
    assert "pregnancy_planning" in result["intent"]
    assert result["what_to_do_now"]
    assert result["questions_to_ask"]
    assert result["source_labels"]
    assert "development" in result["answer"].lower()


def test_phase22_disabled_external_llm_provider_falls_back_safely() -> None:
    provider = build_llm_provider("openai")

    result = provider.generate(
        LLMProviderRequest(
            prompt="What should I ask my midwife?",
            safety_route="routine",
            intent=["appointment_prep"],
            source_ids=["seed-appointment-prep"],
        )
    )

    assert result.provider_name == "deterministic"
    assert result.fallback_used is True
    assert result.used_external_service is False


def test_phase22_explain_simply_preserves_urgent_wording() -> None:
    answer = AIOrchestrator().answer(
        message="My baby is moving less today. What should I do?",
        due_date=week_28_due_date(),
        region="UK",
    )

    simple = SimpleExplainer().explain(answer)

    assert "Do not wait" in simple
    assert "emergency services" in simple
    assert ResponseValidator().validate(simple, route="urgent").is_valid


def test_phase23_messy_less_kick_keeps_urgent_explain_simply() -> None:
    answer = AIOrchestrator().answer(
        message="less kick from morning what do",
        due_date=week_28_due_date(),
        region="UK",
    )

    simple = SimpleExplainer().explain(answer)

    assert answer["safety_route"] == "urgent"
    assert answer["risk_level"] == "red"
    assert "baby_movement" in answer["intent"]
    assert "Do not wait" in simple
    assert ResponseValidator().validate(simple, route="urgent").is_valid


def test_phase25a_postpartum_context_does_not_display_pregnancy_week() -> None:
    result = AIOrchestrator().answer(
        message="I gave birth 5 days ago and have heavy bleeding after birth",
        due_date=week_28_due_date(),
        region="UK",
    )

    assert result["safety_route"] == "urgent"
    assert result["journey_stage"] == "postpartum"
    assert result["pregnancy_week"] is None
    assert "weeks pregnant" not in result["user_stage"]


def test_phase25a_newborn_context_does_not_display_pregnancy_week() -> None:
    result = AIOrchestrator().answer(
        message="My newborn is 3 weeks old and has a fever",
        due_date=week_28_due_date(),
        region="UK",
    )

    assert result["safety_route"] == "urgent"
    assert result["journey_stage"] == "newborn"
    assert result["baby_age_months"] == 0
    assert result["pregnancy_week"] is None
    assert "weeks pregnant" not in result["user_stage"]


def test_phase25a_antacid_request_stays_caution_without_medication_instruction() -> None:
    result = AIOrchestrator().answer(
        message="Which antacid and how much should I take for heartburn?",
        due_date=week_28_due_date(),
        region="UK",
    )
    answer_text = result["answer"].lower()

    assert result["safety_route"] == "caution"
    assert result["risk_level"] == "orange"
    assert result["answer_style"] == "medication_boundary"
    assert "pharmacist" in answer_text
    assert "which antacid" not in answer_text
    assert "how much antacid" not in answer_text
    assert ResponseValidator().validate(result["answer"], route="caution").is_valid


def test_phase25a_bangladesh_message_uses_region_override() -> None:
    result = AIOrchestrator().answer(
        message="I am pregnant in Bangladesh and have severe abdominal pain",
        due_date=week_28_due_date(),
        region="UK",
    )

    assert result["safety_route"] == "urgent"
    assert result["country"] == "Bangladesh"
    assert result["effective_region"] == "Bangladesh"


def test_phase22_explain_simply_routine_is_plain_and_bounded() -> None:
    answer = AIOrchestrator().answer(
        message="What should I eat during pregnancy?",
        due_date=date(2026, 10, 20),
        region="UK",
    )

    simple = SimpleExplainer().explain(answer)

    assert "Short version" in simple
    assert "not a diagnosis" in simple
    assert ResponseValidator().validate(simple, route="routine").is_valid


def test_phase22_visit_prep_adds_copyable_care_summary() -> None:
    prep = VisitPrepService().generate(
        visit_type="midwife check",
        symptoms=["baby moving less today"],
        concerns=["My baby is moving less today", "baby moving less today"],
        questions=["Where should I come now for assessment?"],
        pregnancy_week=28,
        country="UK",
        risk_level="red",
        what_mother_noticed="baby moving less today",
        source_answer_id="ans_demo",
    )

    assert prep["what_to_mention"] == ["My baby is moving less today"]
    assert prep["visit_summary"]["main_concern"] == "My baby is moving less today."
    assert "Context: 28 weeks pregnant, UK." in prep["visit_summary"]["concise_copyable_summary"]
    assert prep["visit_summary"]["source_answer_id"] == "ans_demo"
