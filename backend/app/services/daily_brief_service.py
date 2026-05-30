from app.core.config import get_settings


class DailyBriefService:
    def generate(
        self,
        *,
        pregnancy_week: int,
        trimester: int,
        symptoms: list[str],
        mood: str,
        energy_level: int,
        sleep_quality: int,
    ) -> dict[str, str]:
        symptom_text = ", ".join(symptoms) if symptoms else "no symptoms shared"
        next_step = "Write down one question for your next doctor or midwife visit."
        if symptoms:
            next_step = "Note when your symptoms started, what changes them, and what you want to ask."
        elif energy_level <= 2 or sleep_quality <= 2:
            next_step = "Pick one smaller preparation task that fits your energy today."

        return {
            "stage_summary": f"You are around week {pregnancy_week}, trimester {trimester}. You shared {symptom_text}.",
            "next_step": next_step,
            "suggested_question": "What symptoms or changes should I contact you about before my next visit?",
            "disclaimer": get_settings().educational_disclaimer,
        }
