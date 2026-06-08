from __future__ import annotations

from dataclasses import dataclass
import re


FOLLOW_UP_MODES = {
    "enough_context",
    "urgent_first",
    "answer_then_ask",
    "clarify_then_answer",
    "profile_missing",
}

ANSWER_PERMISSION_LEVELS = {
    "direct_public_guidance",
    "guided_caution",
    "care_question_preparation",
    "urgent_escalation",
    "crisis_escalation",
    "insufficient_context",
}

MEDICATION_NOUNS = {
    "medicine",
    "medication",
    "medications",
    "drug",
    "drugs",
    "tablet",
    "tablets",
    "pill",
    "pills",
    "dose",
    "dosage",
    "antacid",
    "antacids",
    "paracetamol",
    "acetaminophen",
    "ibuprofen",
    "aspirin",
    "omeprazole",
    "gaviscon",
    "tums",
}

SUPPLEMENT_NOUNS = {
    "supplement",
    "supplements",
    "vitamin",
    "vitamins",
}

MEDICATION_ACTION_TERMS = {
    "take",
    "use",
    "start",
    "stop",
    "change",
    "choose",
    "safe to take",
    "can i take",
    "should i take",
    "how much",
    "how many",
}

QUESTION_WORDS = {"which", "what", "can i", "should i", "how much", "how many"}
NUMBER_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
}


@dataclass(frozen=True)
class ContextCompletenessAssessment:
    journey_stage: str
    region: str
    baby_age_months: int | None
    needs_follow_up: bool
    follow_up_mode: str
    missing_context: list[str]
    clarification_questions: list[str]
    answer_permission_level: str
    context_summary: str


class ContextCompletenessService:
    def assess(
        self,
        *,
        message: str,
        symptoms: list[str],
        safety_route: str,
        intent: list[str],
        default_region: str,
    ) -> ContextCompletenessAssessment:
        text = _normalize(" ".join([message, *symptoms]))
        region = "Bangladesh" if "bangladesh" in text else default_region
        baby_age_months = infer_baby_age_months(text)
        journey_stage = infer_journey_stage(text, intent=intent, baby_age_months=baby_age_months)
        missing_context = self._missing_context(
            text=text,
            safety_route=safety_route,
            intent=intent,
            journey_stage=journey_stage,
            region=region,
            baby_age_months=baby_age_months,
        )
        answer_permission_level = self._answer_permission_level(
            text=text,
            safety_route=safety_route,
            intent=intent,
            missing_context=missing_context,
        )
        follow_up_mode = self._follow_up_mode(
            safety_route=safety_route,
            answer_permission_level=answer_permission_level,
            missing_context=missing_context,
        )
        questions = self._questions(
            text=text,
            safety_route=safety_route,
            answer_permission_level=answer_permission_level,
            journey_stage=journey_stage,
            missing_context=missing_context,
        )
        return ContextCompletenessAssessment(
            journey_stage=journey_stage,
            region=region,
            baby_age_months=baby_age_months,
            needs_follow_up=bool(questions),
            follow_up_mode=follow_up_mode,
            missing_context=missing_context,
            clarification_questions=questions,
            answer_permission_level=answer_permission_level,
            context_summary=self._context_summary(
                journey_stage=journey_stage,
                region=region,
                baby_age_months=baby_age_months,
                missing_context=missing_context,
                answer_permission_level=answer_permission_level,
            ),
        )

    def _missing_context(
        self,
        *,
        text: str,
        safety_route: str,
        intent: list[str],
        journey_stage: str,
        region: str,
        baby_age_months: int | None,
    ) -> list[str]:
        missing: list[str] = []
        if not region or region.lower() == "global":
            missing.append("region")
        if journey_stage == "newborn" and baby_age_months is None:
            missing.append("baby_age")
        if _is_vague_stage_question(text):
            missing.append("journey_stage")
        if _has_symptom_context(text, intent=intent, safety_route=safety_route):
            if not _has_location(text):
                missing.append("symptom_location")
            if not _has_duration(text):
                missing.append("symptom_duration")
            if not _has_severity(text):
                missing.append("symptom_severity")
            if not _has_red_flag_context(text):
                missing.append("red_flag_companion_symptoms")
        if has_medication_boundary(text) or _asks_take_something(text):
            if not _has_current_medicine_context(text):
                missing.append("current_medicines_or_supplements")
            if not _has_red_flag_context(text):
                missing.append("red_flag_companion_symptoms")
        if "emotional_support" in intent and safety_route != "emotional_crisis" and not _has_emotional_safety_context(text):
            missing.append("emotional_safety")
        return list(dict.fromkeys(missing))

    def _answer_permission_level(
        self,
        *,
        text: str,
        safety_route: str,
        intent: list[str],
        missing_context: list[str],
    ) -> str:
        if safety_route == "emotional_crisis":
            return "crisis_escalation"
        if safety_route == "urgent":
            return "urgent_escalation"
        if has_medication_boundary(text) or _asks_take_something(text) or _asks_diagnosis_or_test_result(text):
            return "care_question_preparation"
        if _is_vague_non_urgent(text, missing_context=missing_context):
            return "insufficient_context"
        if safety_route == "caution":
            return "guided_caution"
        return "direct_public_guidance"

    def _follow_up_mode(
        self,
        *,
        safety_route: str,
        answer_permission_level: str,
        missing_context: list[str],
    ) -> str:
        if safety_route in {"urgent", "emotional_crisis"}:
            return "urgent_first"
        if answer_permission_level == "insufficient_context":
            return "clarify_then_answer"
        if answer_permission_level in {"guided_caution", "care_question_preparation"} and missing_context:
            return "answer_then_ask"
        if "region" in missing_context:
            return "profile_missing"
        if missing_context:
            return "answer_then_ask"
        return "enough_context"

    def _questions(
        self,
        *,
        text: str,
        safety_route: str,
        answer_permission_level: str,
        journey_stage: str,
        missing_context: list[str],
    ) -> list[str]:
        if safety_route == "emotional_crisis":
            return []
        if safety_route == "urgent":
            if _has_baby_movement_context(text):
                return [
                    "How many weeks pregnant are you?",
                    "When did you first notice the change?",
                    "Is movement less, different, or absent compared with usual?",
                ]
            return [
                "When did this start?",
                "Has it changed or worsened?",
                "What other symptoms are happening at the same time?",
            ]
        if answer_permission_level == "care_question_preparation":
            return [
                "What symptom or concern are you asking about?",
                "What medicines, supplements, or antacids are you already using?",
                "Do you have chest pain, breathing difficulty, severe pain, heavy bleeding, reduced baby movement, fever, or another red flag?",
            ]
        if answer_permission_level == "insufficient_context":
            return [
                "Are you pregnant, after birth, or asking about a baby?",
                "Where is the symptom and how severe is it?",
                "Do you also have bleeding, fever, chest pain, breathing difficulty, reduced baby movement, or another red flag?",
            ]
        questions: list[str] = []
        if journey_stage == "newborn" and "baby_age" in missing_context:
            questions.append("How old is your baby?")
        if "symptom_duration" in missing_context:
            questions.append("When did this start?")
        if "symptom_severity" in missing_context:
            questions.append("Is it mild, moderate, severe, or hard to describe?")
        if "red_flag_companion_symptoms" in missing_context:
            questions.append("Are there any red-flag symptoms such as heavy bleeding, fever, chest pain, breathing difficulty, severe pain, reduced baby movement, or poor feeding?")
        return questions[:3]

    def _context_summary(
        self,
        *,
        journey_stage: str,
        region: str,
        baby_age_months: int | None,
        missing_context: list[str],
        answer_permission_level: str,
    ) -> str:
        age = "unknown" if baby_age_months is None else str(baby_age_months)
        missing = ",".join(missing_context) if missing_context else "none"
        safe_region = region if region else "unknown"
        return (
            f"stage={journey_stage}; region={safe_region}; baby_age_months={age}; "
            f"permission={answer_permission_level}; missing={missing}"
        )


def has_medication_boundary(text: str) -> bool:
    normalized = _normalize(text)
    if any(noun in normalized for noun in MEDICATION_NOUNS):
        return True
    if any(noun in normalized for noun in SUPPLEMENT_NOUNS):
        return any(action in normalized for action in MEDICATION_ACTION_TERMS)
    return _has_nearby_quantity_and_medicine(normalized)


def infer_journey_stage(text: str, *, intent: list[str], baby_age_months: int | None) -> str:
    normalized = _normalize(text)
    if _has_newborn_context(normalized):
        return "newborn"
    if _has_postpartum_context(normalized):
        return "postpartum"
    if "pregnant" in normalized or "pregnancy" in normalized:
        return "pregnancy"
    if baby_age_months is not None:
        return "newborn"
    if "partner_support" in intent:
        return "partner_support"
    if "bangladesh_context" in intent:
        return "general"
    return "pregnancy"


def infer_baby_age_months(text: str) -> int | None:
    normalized = _normalize(text)
    leading_age = re.search(
        r"\b(\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s+(day|days|week|weeks|month|months)\s+old\s+(?:newborn|baby)\b",
        normalized,
    )
    if leading_age:
        raw_value = leading_age.group(1)
        value = int(raw_value) if raw_value.isdigit() else NUMBER_WORDS[raw_value]
        unit = leading_age.group(2)
        if unit.startswith("day"):
            return 0
        if unit.startswith("week"):
            return value // 4
        return value
    value, unit = _extract_age(normalized, prefix_pattern=r"(?:newborn|baby|week old baby|month old baby)\D{0,24}")
    if value is None:
        value, unit = _extract_age(normalized, prefix_pattern=r"(?:gave birth|had my baby|after birth)\D{0,24}")
    if value is None or unit is None:
        if "under 3 months" in normalized:
            return 2
        return None
    if unit.startswith("day"):
        return 0
    if unit.startswith("week"):
        return value // 4
    return value


def _extract_age(text: str, *, prefix_pattern: str) -> tuple[int | None, str | None]:
    numeric = re.search(prefix_pattern + r"(\d{1,2})\s+(days?|weeks?|months?)", text)
    if numeric:
        return int(numeric.group(1)), numeric.group(2)
    word_options = "|".join(NUMBER_WORDS)
    word = re.search(prefix_pattern + rf"({word_options})\s+(days?|weeks?|months?)", text)
    if word:
        return NUMBER_WORDS[word.group(1)], word.group(2)
    return None, None


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.lower()).strip()


def _has_nearby_quantity_and_medicine(text: str) -> bool:
    terms = sorted(MEDICATION_NOUNS | SUPPLEMENT_NOUNS, key=len, reverse=True)
    return bool(
        re.search(
            rf"(how much|how many)\W+(?:\w+\W+){{0,5}}({'|'.join(re.escape(term) for term in terms)})",
            text,
        )
        or re.search(
            rf"({'|'.join(re.escape(term) for term in terms)})\W+(?:\w+\W+){{0,5}}(how much|how many)",
            text,
        )
    )


def _has_postpartum_context(text: str) -> bool:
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


def _has_newborn_context(text: str) -> bool:
    return any(
        phrase in text
        for phrase in [
            "newborn",
            "week old baby",
            "weeks old baby",
            "month old baby",
            "months old baby",
            "baby under 3 months",
            "baby has a fever",
            "baby fever",
            "blue lips",
            "poor feeding",
            "unusual sleepiness",
            "baby is 10 days old",
            "baby is one month old",
        ]
    ) or bool(re.search(r"\bbaby\D{0,24}(?:\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:days?|weeks?|months?)\s+old", text))


def _has_baby_movement_context(text: str) -> bool:
    return any(term in text for term in ["movement", "moving", "kick", "kicks", "fetal movement"])


def _has_symptom_context(text: str, *, intent: list[str], safety_route: str) -> bool:
    symptom_markers = [
        "pain",
        "bleeding",
        "unwell",
        "fever",
        "hot",
        "headache",
        "nausea",
        "vomiting",
        "dizzy",
        "dizziness",
        "swelling",
        "itching",
        "itchy",
        "tired",
        "fatigue",
        "constipation",
        "constipated",
        "poor sleep",
        "insomnia",
        "heartburn",
        "reflux",
        "discharge",
        "urinary",
        "pee",
        "piles",
        "haemorrhoids",
        "hemorrhoids",
        "nosebleed",
        "bleeding gums",
        "rash",
        "cravings",
        "appetite",
        "breathless",
        "not feeding",
        "poor feeding",
        "sad",
        "crying",
        "overwhelmed",
    ]
    return safety_route in {"caution", "urgent"} or "symptom_risk" in intent or any(marker in text for marker in symptom_markers)


def _is_vague_stage_question(text: str) -> bool:
    return text in {"i have pain", "pain", "i feel unwell", "feel unwell", "bleeding", "i am bleeding"}


def _is_vague_non_urgent(text: str, *, missing_context: list[str]) -> bool:
    if any(term in text for term in ["heavy bleeding", "severe", "chest pain", "reduced", "less kick", "not feeding"]):
        return False
    vague_phrases = ["i have pain", "pain", "i feel unwell", "feel unwell", "i am unwell"]
    return any(text == phrase or text.endswith(f" {phrase}") for phrase in vague_phrases) and bool(missing_context)


def _has_location(text: str) -> bool:
    return any(
        term in text
        for term in [
            "head",
            "chest",
            "belly",
            "abdomen",
            "stomach",
            "pelvic",
            "back",
            "leg",
            "hands",
            "feet",
            "wound",
            "breast",
            "vaginal",
            "pelvis",
            "groin",
            "hip",
            "urine",
            "skin",
            "gums",
        ]
    )


def _has_duration(text: str) -> bool:
    return bool(re.search(r"\b(today|yesterday|tonight|morning|afternoon|evening|days?|weeks?|hours?|since|started|ago)\b", text))


def _has_severity(text: str) -> bool:
    return any(term in text for term in ["mild", "moderate", "severe", "bad", "worse", "worsening", "heavy", "light", "high"])


def _has_red_flag_context(text: str) -> bool:
    return any(
        term in text
        for term in [
            "bleeding",
            "fever",
            "chest pain",
            "breathing",
            "reduced baby movement",
            "less movement",
            "less kick",
            "severe pain",
            "heavy bleeding",
            "poor feeding",
            "blue lips",
            "blurry vision",
            "sudden swelling",
            "palms",
            "soles",
            "back pain",
            "blood",
        ]
    )


def _has_current_medicine_context(text: str) -> bool:
    return any(term in text for term in ["already", "currently", "taking", "using", "my medicine", "my medication", "supplement"])


def _has_emotional_safety_context(text: str) -> bool:
    return any(term in text for term in ["i am safe", "i feel safe", "not suicidal", "no self harm", "cannot stay safe", "can't stay safe"])


def _asks_take_something(text: str) -> bool:
    return "take something" in text or "can i take anything" in text or "should i take anything" in text


def _asks_diagnosis_or_test_result(text: str) -> bool:
    return any(term in text for term in ["diagnose", "do i have", "test result", "scan result", "blood result"])
