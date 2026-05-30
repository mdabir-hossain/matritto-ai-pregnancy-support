from statistics import mean

from app.core.config import get_settings


class WeeklySummaryService:
    def summarize(
        self,
        *,
        symptoms: list[str],
        moods: list[str],
        energy_levels: list[int],
        completed_actions: list[str],
    ) -> dict[str, str]:
        symptom_summary = (
            f"You logged: {', '.join(dict.fromkeys(symptoms))}."
            if symptoms
            else "No symptoms were logged this week."
        )
        mood_text = f"Moods noted: {', '.join(moods)}." if moods else "No mood pattern was shared."
        energy_text = (
            f"Average energy was {mean(energy_levels):.1f} out of 5."
            if energy_levels
            else "No energy pattern was shared."
        )
        completed_text = (
            f"Completed actions: {', '.join(completed_actions)}."
            if completed_actions
            else "No completed actions were recorded."
        )
        focus = "Prepare one question or note for the next doctor or midwife conversation."
        if symptoms:
            focus = "Track symptom timing and bring the pattern to your next care conversation."

        return {
            "symptom_summary": symptom_summary,
            "mood_energy_pattern": f"{mood_text} {energy_text}",
            "completed_actions_summary": completed_text,
            "suggested_focus": focus,
            "disclaimer": get_settings().educational_disclaimer,
        }
