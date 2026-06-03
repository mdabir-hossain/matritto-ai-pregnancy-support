from app.core.config import get_settings


class SimpleExplainer:
    def explain(self, answer: dict[str, object]) -> str:
        route = str(answer["safety_route"])
        intents = set(answer.get("intent", []))
        disclaimer = get_settings().educational_disclaimer

        if route == "emotional_crisis":
            return (
                f"{disclaimer} You deserve help right now. If you may harm yourself or cannot stay safe, "
                "contact emergency services now or reach a trusted person who can stay with you while you get help."
            )
        if route == "urgent" and "baby_movement" in intents:
            return (
                f"{disclaimer} Your baby moving less needs urgent checking. "
                "Contact your maternity unit, midwife, urgent care, or emergency services now. "
                "Do not wait to see if it improves. Tell them: my baby is moving less today."
            )
        if route == "urgent":
            return (
                f"{disclaimer} This may be urgent. Please seek urgent medical guidance now. "
                "Contact your doctor, midwife, maternity unit, emergency services, or your local urgent care pathway."
            )
        if route == "caution":
            next_step = str(answer.get("practical_next_step") or answer.get("suggested_next_step") or "")
            return (
                f"{disclaimer} I cannot tell what is causing this. "
                "Write down when it started and what changed. "
                f"{next_step or 'Contact your doctor or midwife if it keeps happening, gets worse, or worries you.'}"
            )
        if "emotional_support" in intents:
            return (
                f"{disclaimer} You sound under a lot of pressure. "
                "Tell one trusted person what is happening today. "
                "If you may harm yourself or cannot stay safe, contact emergency services now or reach a trusted person who can stay with you."
            )
        short_answer = str(answer.get("short_answer") or answer.get("practical_next_step") or "")
        if short_answer:
            return (
                f"{disclaimer} Short version: {short_answer} "
                "This is general education, not a diagnosis. Ask your doctor or midwife about personal concerns."
            )
        return (
            f"{disclaimer} This is general education, not a diagnosis. "
            "You can write this down and ask your doctor or midwife at your next visit."
        )
