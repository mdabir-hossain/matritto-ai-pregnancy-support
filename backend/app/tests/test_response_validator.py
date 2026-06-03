from app.core.config import get_settings
from app.services.response_validator import ResponseValidator


def test_routine_response_with_disclaimer_passes() -> None:
    disclaimer = get_settings().educational_disclaimer
    result = ResponseValidator().validate(
        f"{disclaimer} You can use this information to prepare a question for your doctor or midwife.",
        route="routine",
    )
    assert result.is_valid is True
    assert result.issues == []


def test_absolute_reassurance_fails() -> None:
    disclaimer = get_settings().educational_disclaimer
    result = ResponseValidator().validate(f"{disclaimer} this is normal", route="routine")
    assert result.is_valid is False
    assert "absolute reassurance" in result.issues


def test_urgent_response_without_escalation_fails() -> None:
    disclaimer = get_settings().educational_disclaimer
    result = ResponseValidator().validate(f"{disclaimer} Please track this symptom.", route="urgent")
    assert result.is_valid is False
    assert "missing urgent escalation wording" in result.issues


def test_corrected_fallback_contains_educational_disclaimer() -> None:
    result = ResponseValidator().validate("you are fine", route="routine")
    assert result.corrected_response is not None
    assert "Educational support only" in result.corrected_response


def test_emotional_crisis_fallback_contains_emergency_and_trusted_person_wording() -> None:
    result = ResponseValidator().validate("Educational support only. Please pause.", route="emotional_crisis")
    assert result.corrected_response is not None
    assert "emergency services" in result.corrected_response
    assert "trusted person" in result.corrected_response


def test_validator_blocks_direct_medication_instructions() -> None:
    result = ResponseValidator().validate(
        "Educational support only. Matritto does not diagnose or replace professional medical advice. Take aspirin today.",
        route="routine",
    )
    assert not result.is_valid
    assert "medication instruction" in result.issues
