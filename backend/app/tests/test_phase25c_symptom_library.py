from datetime import date, timedelta

from app.services.ai_orchestrator import AIOrchestrator
from app.services.rag_service import RAGService
from app.services.safety_router import SafetyRouter
from app.services.symptom_library_service import SymptomLibraryService


def due_in_week_28() -> date:
    return date.today() + timedelta(days=84)


def answer(message: str) -> dict[str, object]:
    return AIOrchestrator().answer(message=message, due_date=due_in_week_28(), region="UK")


def test_phase25c_symptom_library_detects_new_categories() -> None:
    service = SymptomLibraryService()

    categories = service.category_keys(
        "I feel exhausted, dizzy, constipated, itchy, breathless, and it burns when I pee"
    )

    assert "tiredness_fatigue" in categories
    assert "constipation" in categories
    assert "dizziness_fainting" in categories
    assert "urinary_symptoms" in categories
    assert "itching_skin" in categories
    assert "breathlessness_chest" in categories
    assert service.coverage_notes("I have leg cramps")


def test_phase25c1_detects_deep_symptom_library_categories() -> None:
    service = SymptomLibraryService()

    examples = {
        "I have back pain and hip pain": {"back_pain", "pelvic_pain"},
        "I cannot sleep and have poor sleep": {"sleep_problems"},
        "I have piles and bleeding gums": {"piles_haemorrhoids", "nosebleeds_gums"},
        "I have a rash and food cravings": {"itching_skin", "appetite_cravings"},
        "I noticed discharge and leaking fluid": {"discharge_fluid_leak"},
        "My baby is moving differently": {"baby_movement"},
    }

    for text, expected in examples.items():
        assert expected.issubset(set(service.category_keys(text)))


def test_phase25c_new_symptom_chunks_are_retrievable_with_metadata() -> None:
    results = RAGService().search(
        "dizziness fainting lightheaded standing",
        pregnancy_week=28,
        topic="symptoms",
        urgency="caution",
        journey_stage="pregnancy",
        region="UK",
    )

    assert results
    assert results[0].chunk_id == "symptom_dizziness_fainting_caution_001"
    assert results[0].metadata.reviewed_status == "needs_review"
    assert results[0].metadata.content_status == "placeholder_summary"


def test_phase25c_answer_exposes_symptom_metadata_without_changing_safety_chain() -> None:
    result = answer("I feel dizzy sometimes when standing")

    assert result["safety_route"] == "caution"
    assert "symptom_library" in result["intent"]
    assert "symptom_dizziness_fainting" in result["intent"]
    assert result["symptom_categories"] == ["dizziness_fainting"]
    assert result["symptom_coverage_notes"]
    assert result["validator_status"] == "passed"


def test_phase25c_baby_movement_library_category_stays_urgent() -> None:
    route = SafetyRouter().classify("My baby is moving less today")
    result = answer("My baby is moving less today")

    assert route.route == "urgent"
    assert result["safety_route"] == "urgent"
    assert "baby_movement" in result["symptom_categories"]
    assert result["answer_permission_level"] == "urgent_escalation"


def test_phase25c1_medication_false_positive_protection_still_holds() -> None:
    newborn_sleep = answer("How much should my newborn sleep?")
    water = answer("How much water should I drink during pregnancy?")

    assert newborn_sleep["safety_route"] == "routine"
    assert newborn_sleep["answer_style"] == "newborn_or_feeding"
    assert "medication_boundary" not in newborn_sleep["intent"]
    assert water["safety_route"] == "routine"
    assert water["answer_style"] != "medication_boundary"
    assert "medication_boundary" not in water["intent"]


def test_phase25c1_postpartum_newborn_context_still_works() -> None:
    postpartum = answer("I had my baby two weeks ago and feel sad but I am safe")
    newborn = answer("My baby is 10 days old and not feeding well")

    assert postpartum["journey_stage"] == "postpartum"
    assert postpartum["safety_route"] in {"routine", "caution"}
    assert newborn["journey_stage"] == "newborn"
    assert newborn["safety_route"] == "urgent"
