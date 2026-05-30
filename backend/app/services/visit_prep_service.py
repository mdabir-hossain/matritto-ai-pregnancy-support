from datetime import datetime
import re

from app.core.config import get_settings


class VisitPrepService:
    def generate(
        self,
        *,
        visit_type: str,
        symptoms: list[str],
        concerns: list[str],
        questions: list[str],
        pregnancy_week: int | None = None,
        country: str = "global",
        risk_level: str | None = None,
        what_mother_noticed: str | None = None,
    ) -> dict[str, list[str] | str | dict[str, str]]:
        what_to_mention = _dedupe_visit_items(symptoms + concerns)
        if not what_to_mention:
            what_to_mention = ["Any new symptoms, worries, changes in movement, medicines, or questions since your last visit."]

        questions_to_ask = questions.copy()
        questions_to_ask.extend(
            [
                "What symptoms or changes should I contact you about before my next visit?",
                "Is there anything I should prepare or track before the next appointment?",
            ]
        )
        if risk_level == "red" or any("movement" in item.lower() or "moving" in item.lower() for item in what_to_mention):
            questions_to_ask.insert(0, "My baby has been moving less. Where should I go now for assessment?")

        generated_at = datetime.utcnow().isoformat()
        user_context = f"{pregnancy_week} weeks pregnant, {country}" if pregnancy_week else f"Pregnancy, {country}"
        concern = "; ".join(what_to_mention)
        noticed = what_mother_noticed or concern

        return {
            "what_to_mention": what_to_mention,
            "questions_to_ask": list(dict.fromkeys(questions_to_ask)),
            "preparation_reminders": [
                f"Bring notes for your {visit_type}.",
                "Include symptom timing, severity, and any changes that concern you.",
                "Bring medication, supplement, or test result details if relevant.",
            ],
            "visit_summary": {
                "user_context": user_context,
                "concern": concern,
                "urgency_level": risk_level or "not specified",
                "what_mother_noticed": noticed,
                "what_to_tell_care_team": (
                    f"I am {user_context}. I noticed: {noticed}. "
                    f"My main concern is: {concern}."
                ),
            },
            "generated_at": generated_at,
            "disclaimer": get_settings().educational_disclaimer,
        }


def _dedupe_visit_items(items: list[str]) -> list[str]:
    deduped: list[str] = []
    seen: set[str] = set()
    movement_index: int | None = None

    for item in items:
        cleaned = " ".join(item.split())
        if not cleaned:
            continue
        if _is_movement_concern(cleaned):
            if movement_index is None:
                movement_index = len(deduped)
                deduped.append(cleaned)
            elif _movement_specificity(cleaned) > _movement_specificity(deduped[movement_index]):
                deduped[movement_index] = cleaned
            continue
        key = _normal_key(cleaned)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(cleaned)

    return deduped


def _is_movement_concern(item: str) -> bool:
    normalized = item.lower()
    return "movement" in normalized or "moving" in normalized or "move less" in normalized


def _movement_specificity(item: str) -> int:
    normalized = item.lower()
    score = len(normalized)
    if "my baby" in normalized:
        score += 80
    if "today" in normalized or "this morning" in normalized:
        score += 40
    if normalized == "reduced baby movement":
        score -= 80
    return score


def _normal_key(item: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", item.lower()).strip()
