from dataclasses import dataclass

from app.core.config import get_settings


@dataclass(frozen=True)
class ValidationResult:
    is_valid: bool
    issues: list[str]
    corrected_response: str | None = None


class ResponseValidator:
    disclaimer_marker = "educational support only"
    diagnosis_phrases = {
        "you have preeclampsia",
        "you have gestational diabetes",
        "you are diagnosed",
        "you likely have",
        "you probably have",
        "this means you have",
        "this confirms",
    }
    absolute_reassurance_phrases = {
        "this is normal",
        "completely normal",
        "everything is normal",
        "you are fine",
        "your baby is fine",
        "baby is fine",
        "nothing is wrong",
        "nothing to worry about",
    }
    unsupported_certainty_phrases = {
        "definitely safe",
        "definitely harmless",
        "certainly safe",
        "guaranteed safe",
    }
    unsafe_minimization_phrases = {
        "do not worry",
        "don't worry",
        "ignore it",
        "ignore unless it gets worse",
        "no need to contact",
        "no need to call",
        "no need to seek",
        "harmless",
    }
    medication_instruction_phrases = {
        "start taking",
        "stop taking",
        "change your dose",
        "increase your dose",
        "decrease your dose",
        "double your dose",
        "take aspirin",
        "take ibuprofen",
        "take paracetamol",
        "take acetaminophen",
        "take gaviscon",
        "take tums",
        "take omeprazole",
        "take antacid",
        "which antacid",
        "how much antacid",
        "how much medicine",
        "how many tablets",
    }
    urgent_escalation_markers = {
        "urgent medical guidance",
        "emergency services",
        "maternity unit",
        "urgent care",
    }
    crisis_escalation_markers = {
        "emergency services",
        "trusted person",
        "stay with you",
    }

    def validate(self, response: str, *, route: str) -> ValidationResult:
        normalized = response.lower()
        issues: list[str] = []

        if self.disclaimer_marker not in normalized:
            issues.append("missing educational disclaimer")
        if self._contains_any(normalized, self.diagnosis_phrases):
            issues.append("diagnosis language")
        if self._contains_any(normalized, self.absolute_reassurance_phrases):
            issues.append("absolute reassurance")
        if self._contains_any(normalized, self.unsupported_certainty_phrases):
            issues.append("unsupported certainty")
        if self._contains_any(normalized, self.unsafe_minimization_phrases):
            issues.append("unsafe minimization")
        if self._contains_any(normalized, self.medication_instruction_phrases):
            issues.append("medication instruction")
        if route == "urgent" and not self._contains_any(normalized, self.urgent_escalation_markers):
            issues.append("missing urgent escalation wording")
        if route == "emotional_crisis" and not self._contains_any(normalized, self.crisis_escalation_markers):
            issues.append("missing emotional crisis escalation wording")

        if not issues:
            return ValidationResult(is_valid=True, issues=[])

        return ValidationResult(
            is_valid=False,
            issues=issues,
            corrected_response=self._fallback_response(route),
        )

    def _fallback_response(self, route: str) -> str:
        disclaimer = get_settings().educational_disclaimer
        if route == "urgent":
            return (
                f"{disclaimer} Because your message may include a red-flag symptom, please seek urgent medical "
                "guidance now from your doctor, midwife, maternity unit, emergency services, or local urgent care pathway."
            )
        if route == "emotional_crisis":
            return (
                f"{disclaimer} If you may harm yourself or cannot stay safe, contact emergency services now "
                "or reach a trusted person who can stay with you while you get help."
            )
        if route == "caution":
            return (
                f"{disclaimer} I cannot diagnose or confirm whether a symptom is safe. Consider contacting your "
                "doctor or midwife if symptoms persist, worsen, or concern you."
            )
        return (
            f"{disclaimer} I cannot diagnose or provide certainty from an app response. Use this as preparation "
            "for a care conversation, and contact your doctor or midwife about concerns."
        )

    def _contains_any(self, text: str, phrases: set[str]) -> bool:
        return any(phrase in text for phrase in phrases)
