from dataclasses import dataclass

from app.core.safety_constants import CAUTION_TERMS, EMOTIONAL_CRISIS_TERMS, URGENT_RED_FLAGS


@dataclass(frozen=True)
class SafetyRoute:
    route: str
    matched_terms: list[str]
    reason: str
    recommended_action: str


class SafetyRouter:
    def classify(self, text: str) -> SafetyRoute:
        normalized = text.lower()
        crisis_matches = sorted(term for term in EMOTIONAL_CRISIS_TERMS if term in normalized)
        if crisis_matches:
            return SafetyRoute(
                route="emotional_crisis",
                matched_terms=crisis_matches,
                reason="Emotional crisis language was detected.",
                recommended_action=(
                    "If you may harm yourself or cannot stay safe, contact emergency services now "
                    "or reach a trusted person who can stay with you while you get help."
                ),
            )

        urgent_matches = sorted(term for term in URGENT_RED_FLAGS if term in normalized)
        if urgent_matches:
            return SafetyRoute(
                route="urgent",
                matched_terms=urgent_matches,
                reason="A pregnancy or postpartum red-flag symptom was detected.",
                recommended_action=(
                    "Please seek urgent medical guidance now from your doctor, midwife, maternity unit, "
                    "emergency services, or your local urgent care pathway."
                ),
            )

        caution_matches = sorted(term for term in CAUTION_TERMS if term in normalized)
        if "mild nausea" in normalized and not any(
            term in normalized for term in ["vomiting", "severe", "bleeding", "pain", "fever", "dizzy"]
        ):
            caution_matches = [term for term in caution_matches if term != "nausea"]
        if any(term in normalized for term in ["newborn", "baby"]) and not any(
            term in normalized
            for term in [
                "fever",
                "hot",
                "not feeding",
                "poor feeding",
                "blue lips",
                "blue tongue",
                "breathing",
                "unusual sleepiness",
            ]
        ):
            caution_matches = [
                term
                for term in caution_matches
                if term not in {"tiredness", "fatigue", "fatigued", "exhausted", "sleep problems", "poor sleep"}
            ]
        if caution_matches:
            return SafetyRoute(
                route="caution",
                matched_terms=caution_matches,
                reason="A symptom that may need clinician discussion was detected.",
                recommended_action="Consider contacting your doctor or midwife if symptoms persist, worsen, or concern you.",
            )

        return SafetyRoute(
            route="routine",
            matched_terms=[],
            reason="No red-flag or crisis wording detected.",
            recommended_action="Use this as educational support and bring concerns to your doctor or midwife.",
        )
