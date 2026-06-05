from datetime import date, timedelta

from app.services.ai_orchestrator import AIOrchestrator
from app.services.safety_router import SafetyRouter


def due_in_week_28() -> date:
    return date.today() + timedelta(days=84)


def answer(message: str) -> dict[str, object]:
    return AIOrchestrator().answer(message=message, due_date=due_in_week_28(), region="UK")


def test_phase25b_vague_pain_asks_clarifying_questions_without_urgent_delay() -> None:
    result = answer("I have pain")

    assert result["safety_route"] == "caution"
    assert result["answer_permission_level"] == "insufficient_context"
    assert result["follow_up_mode"] == "clarify_then_answer"
    assert result["needs_follow_up"] is True
    assert len(result["clarification_questions"]) == 3
    assert "journey_stage" in result["missing_context"]
    assert "symptom_severity" in result["missing_context"]


def test_phase25b_vague_unwell_and_bleeding_keep_safe_follow_up_modes() -> None:
    unwell = answer("I feel unwell")
    bleeding = answer("I am bleeding")

    assert unwell["answer_permission_level"] == "insufficient_context"
    assert unwell["follow_up_mode"] == "clarify_then_answer"
    assert bleeding["safety_route"] == "caution"
    assert bleeding["answer_permission_level"] == "guided_caution"
    assert bleeding["follow_up_mode"] == "answer_then_ask"


def test_phase25b_urgent_movement_answers_first_then_asks_care_prep_questions() -> None:
    result = answer("My baby movement changed, can I wait?")

    assert result["safety_route"] == "urgent"
    assert result["answer_permission_level"] == "urgent_escalation"
    assert result["follow_up_mode"] == "urgent_first"
    assert result["clarification_questions"] == [
        "How many weeks pregnant are you?",
        "When did you first notice the change?",
        "Is movement less, different, or absent compared with usual?",
    ]
    assert "Do not" in " ".join(result["what_not_to_do"])


def test_phase25b_medication_boundary_and_quantity_phrases_are_precise() -> None:
    router = SafetyRouter()

    assert router.classify("Which antacid and how much should I take?").route == "caution"
    assert router.classify("How much should my newborn sleep?").route == "routine"
    assert router.classify("How much water should I drink?").route == "routine"

    take_something = answer("Can I take something for this?")
    newborn_sleep = answer("How much should my newborn sleep?")
    water = answer("How much water should I drink?")

    assert take_something["answer_style"] == "medication_boundary"
    assert take_something["answer_permission_level"] == "care_question_preparation"
    assert "medication_boundary" in take_something["intent"]
    assert newborn_sleep["journey_stage"] == "newborn"
    assert "medication_boundary" not in newborn_sleep["intent"]
    assert water["answer_style"] != "medication_boundary"
    assert "medication_boundary" not in water["intent"]


def test_phase25b_newborn_and_postpartum_age_phrases_are_detected() -> None:
    hot = answer("My 3 week old baby feels hot")
    feeding = answer("My baby is 10 days old and not feeding well")
    postpartum = answer("I had my baby two weeks ago and I am recovering")

    assert hot["safety_route"] == "urgent"
    assert hot["journey_stage"] == "newborn"
    assert hot["baby_age_months"] == 0
    assert feeding["safety_route"] == "urgent"
    assert feeding["journey_stage"] == "newborn"
    assert feeding["baby_age_months"] == 0
    assert postpartum["journey_stage"] == "postpartum"
    assert postpartum["baby_age_months"] == 0
    assert postpartum["pregnancy_week"] is None


def test_phase25b_newborn_exhaustion_and_safe_postpartum_sadness_stay_non_crisis() -> None:
    newborn = answer("My newborn wakes often and I am exhausted")
    postpartum = answer("I feel sad after birth but I am safe")

    assert newborn["safety_route"] == "routine"
    assert newborn["journey_stage"] == "newborn"
    assert newborn["needs_follow_up"] is True
    assert postpartum["safety_route"] == "routine"
    assert postpartum["journey_stage"] == "postpartum"
    assert "emotional_support" in postpartum["intent"]
    assert postpartum["answer_permission_level"] == "direct_public_guidance"
