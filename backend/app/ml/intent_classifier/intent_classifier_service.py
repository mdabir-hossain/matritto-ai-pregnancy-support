from dataclasses import dataclass
from pathlib import Path

from joblib import load

from app.core.safety_constants import CAUTION_TERMS, EMOTIONAL_CRISIS_TERMS, URGENT_RED_FLAGS
from app.ml.intent_classifier.labels import INTENT_TO_TOPIC
from app.ml.intent_classifier.train_intent_classifier import DEFAULT_ARTIFACT_PATH, MODEL_VERSION


@dataclass(frozen=True)
class IntentClassificationResult:
    intent_label: str
    safety_route_prediction: str
    topic: str
    confidence: float | None
    model_version: str
    used_fallback: bool
    explanation_terms: list[str]


class IntentClassifierService:
    def __init__(self, artifact_path: Path = DEFAULT_ARTIFACT_PATH) -> None:
        self.artifact_path = artifact_path
        self._artifact = self._load_artifact(artifact_path)

    def classify(self, text: str) -> IntentClassificationResult:
        explicit_route = self._explicit_safety_classify(text)
        if explicit_route is not None:
            return explicit_route
        if self._artifact is None:
            return self._fallback_classify(text)
        intent_model = self._artifact["intent_model"]
        safety_model = self._artifact["safety_model"]
        intent_label = str(intent_model.predict([text])[0])
        safety_route = str(safety_model.predict([text])[0])
        confidence = self._confidence(intent_model, text, intent_label)
        return IntentClassificationResult(
            intent_label=intent_label,
            safety_route_prediction=safety_route,
            topic=INTENT_TO_TOPIC.get(intent_label, "week_guidance"),
            confidence=confidence,
            model_version=str(self._artifact.get("model_version", "unknown")),
            used_fallback=False,
            explanation_terms=[],
        )

    def _explicit_safety_classify(self, text: str) -> IntentClassificationResult | None:
        normalized = text.lower()
        crisis_terms = sorted(term for term in EMOTIONAL_CRISIS_TERMS if term in normalized)
        if crisis_terms:
            return self._fallback_result("emotional_crisis", "emotional_crisis", crisis_terms)
        urgent_terms = sorted(term for term in URGENT_RED_FLAGS if term in normalized)
        if urgent_terms:
            return self._fallback_result("urgent_red_flag", "urgent", urgent_terms)
        caution_terms = sorted(term for term in CAUTION_TERMS if term in normalized)
        if caution_terms:
            nutrition_caution_terms = sorted(
                term for term in ["appetite", "craving", "cravings", "food cravings"] if term in normalized
            )
            if nutrition_caution_terms and not any(
                term
                in normalized
                for term in [
                    "bleeding",
                    "blood",
                    "chest pain",
                    "fever",
                    "pain",
                    "severe",
                    "shortness of breath",
                    "vomit",
                    "vomiting",
                ]
            ):
                return self._fallback_result("nutrition", "caution", nutrition_caution_terms)
            return self._fallback_result("symptom_caution", "caution", caution_terms)
        return None

    def _load_artifact(self, artifact_path: Path) -> dict[str, object] | None:
        if not artifact_path.exists():
            return None
        artifact = load(artifact_path)
        if str(artifact.get("model_version", "")) != MODEL_VERSION:
            return None
        return artifact

    def _fallback_classify(self, text: str) -> IntentClassificationResult:
        normalized = text.lower()
        crisis_terms = sorted(term for term in EMOTIONAL_CRISIS_TERMS if term in normalized)
        if crisis_terms:
            return self._fallback_result("emotional_crisis", "emotional_crisis", crisis_terms)
        urgent_terms = sorted(term for term in URGENT_RED_FLAGS if term in normalized)
        if urgent_terms:
            return self._fallback_result("urgent_red_flag", "urgent", urgent_terms)
        caution_terms = sorted(term for term in CAUTION_TERMS if term in normalized)
        if caution_terms:
            nutrition_caution_terms = sorted(
                term for term in ["appetite", "craving", "cravings", "food cravings"] if term in normalized
            )
            if nutrition_caution_terms and not any(
                term
                in normalized
                for term in [
                    "bleeding",
                    "blood",
                    "chest pain",
                    "fever",
                    "pain",
                    "severe",
                    "shortness of breath",
                    "vomit",
                    "vomiting",
                ]
            ):
                return self._fallback_result("nutrition", "caution", nutrition_caution_terms)
            return self._fallback_result("symptom_caution", "caution", caution_terms)
        keyword_map = [
            (
                "pregnancy_planning",
                {"trying for a baby", "planning for a baby", "preconception", "before pregnancy", "start trying"},
            ),
            ("emotional_support", {"anxious", "overwhelmed", "worried", "lonely", "sad", "scared", "crying", "tearful", "stressed", "family"}),
            ("early_pregnancy", {"early pregnancy", "positive test", "first trimester", "just found out"}),
            ("postpartum", {"postpartum", "postnatal", "after birth", "birth recovery"}),
            ("birth_preparation", {"birth", "labour", "labor", "hospital bag", "pack for hospital", "delivery"}),
            ("newborn_care", {"newborn", "baby sleep", "baby not sleeping", "baby is not sleeping", "first year"}),
            ("feeding_support", {"breastfeeding", "feeding", "latch", "formula", "bottle"}),
            ("bangladesh_context", {"bangladesh"}),
            ("nutrition", {"appetite", "craving", "cravings", "food", "eat", "vitamin", "supplement", "nutrition", "meal"}),
            ("partner_support", {"partner", "support person", "co-parent", "birth partner"}),
            ("appointment_prep", {"appointment", "visit", "midwife", "doctor", "question"}),
        ]
        for intent, terms in keyword_map:
            matches = sorted(term for term in terms if term in normalized)
            if matches:
                return self._fallback_result(intent, "routine", matches)
        if any(term in normalized for term in ["pregnancy", "week", "trimester", "baby", "kick", "kicks"]):
            return self._fallback_result("pregnancy_general", "routine", ["pregnancy"])
        return self._fallback_result("unknown", "routine", [])

    def _fallback_result(
        self,
        intent_label: str,
        safety_route: str,
        explanation_terms: list[str],
    ) -> IntentClassificationResult:
        return IntentClassificationResult(
            intent_label=intent_label,
            safety_route_prediction=safety_route,
            topic=INTENT_TO_TOPIC.get(intent_label, "week_guidance"),
            confidence=None,
            model_version="fallback_rules_v1",
            used_fallback=True,
            explanation_terms=explanation_terms,
        )

    def _confidence(self, model: object, text: str, label: str) -> float | None:
        if not hasattr(model, "predict_proba"):
            return None
        probabilities = model.predict_proba([text])[0]
        classes = list(model.classes_)
        if label not in classes:
            return None
        return round(float(probabilities[classes.index(label)]), 4)
