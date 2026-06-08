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
        journey_stage: str | None = None,
        risk_level: str | None = None,
        what_mother_noticed: str | None = None,
        follow_up_context: str | None = None,
        context_summary: str | None = None,
        symptom_categories: list[str] | None = None,
        practical_next_step: str | None = None,
        what_to_tell_care_team: str | None = None,
        source_answer_id: str | None = None,
    ) -> dict[str, list[str] | str | dict[str, str]]:
        category_notes = [_category_label(category) for category in (symptom_categories or [])]
        what_to_mention = _dedupe_visit_items(symptoms + concerns + category_notes)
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
        stage = journey_stage or "pregnancy"
        user_context = (
            f"{pregnancy_week} weeks pregnant, {country}"
            if stage == "pregnancy" and pregnancy_week
            else f"{stage.replace('_', ' ')}, {country}"
        )
        concern = "; ".join(what_to_mention)
        noticed = _care_team_language(what_to_tell_care_team or what_mother_noticed or concern)
        main_concern = _care_team_language(what_to_mention[0])
        timeline_context_summary = _timeline_context_summary(what_to_mention, risk_level)
        preparation_context = _care_team_language(follow_up_context or context_summary or timeline_context_summary)
        what_to_tell = (
            f"I am {user_context}. I noticed: {noticed}. "
            f"My main concern is: {main_concern}."
        )
        if risk_level == "red":
            what_to_tell += " This was marked urgent/red, so I need to know where to go now."
        concise_copyable = " ".join(
            [
                f"Context: {user_context}.",
                f"Main concern: {main_concern}.",
                f"Urgency: {risk_level or 'not specified'}.",
                f"What I noticed: {noticed}.",
                f"What I need: guidance on what to do next and when to seek urgent help.",
            ]
        )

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
                "main_concern": main_concern,
                "concern": concern,
                "urgency_level": risk_level or "not specified",
                "what_mother_noticed": noticed,
                "timeline_context_summary": timeline_context_summary,
                "context_summary": preparation_context,
                "follow_up_context": _care_team_language(follow_up_context or "No follow-up context was provided."),
                "symptom_categories": "; ".join(category_notes) if category_notes else "not provided",
                "practical_next_step": practical_next_step or "Ask what to do next and when to seek urgent help.",
                "what_to_tell_care_team": what_to_tell,
                "questions_focus": "; ".join(list(dict.fromkeys(questions_to_ask))[:3]),
                "preparation_checklist": "Bring notes on timing, changes, questions, medicines or supplements, and any test or appointment details.",
                "concise_copyable_summary": concise_copyable,
                "source_answer_id": source_answer_id or "not provided",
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
        matched_index = _similar_existing_index(key, deduped)
        if matched_index is not None:
            if len(key) > len(_normal_key(deduped[matched_index])):
                deduped[matched_index] = cleaned
            continue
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
    normalized = re.sub(r"[^a-z0-9]+", " ", item.lower()).strip()
    stopwords = {"please", "can", "we", "talk", "through", "this", "saved", "concern", "and", "what", "should", "do", "next"}
    return " ".join(token for token in normalized.split() if token not in stopwords)


def _similar_existing_index(key: str, deduped: list[str]) -> int | None:
    if not key:
        return None
    for index, existing in enumerate(deduped):
        existing_key = _normal_key(existing)
        if not existing_key:
            continue
        if key == existing_key or key in existing_key or existing_key in key:
            return index
    return None


def _care_team_language(value: str) -> str:
    cleaned = " ".join(value.split()).strip(" .")
    if not cleaned:
        return "I have a concern I want to explain clearly"
    if _is_movement_concern(cleaned):
        if "my baby" not in cleaned.lower():
            return f"My baby is moving less today ({cleaned})."
        return cleaned[0].upper() + cleaned[1:] + "."
    return cleaned[0].upper() + cleaned[1:] + "."


def _category_label(value: str) -> str:
    return value.replace("_", " ").strip()


def _timeline_context_summary(items: list[str], risk_level: str | None) -> str:
    if not items:
        return "No saved Timeline concerns were included."
    urgency = f" Highest urgency: {risk_level}." if risk_level else ""
    return f"{len(items)} concern(s) included for this visit.{urgency}"
