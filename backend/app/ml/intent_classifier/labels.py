INTENT_LABELS = {
    "pregnancy_general",
    "symptom_caution",
    "urgent_red_flag",
    "emotional_support",
    "emotional_crisis",
    "nutrition",
    "appointment_prep",
    "postpartum",
    "partner_support",
    "unknown",
}

SAFETY_ROUTES = {"routine", "caution", "urgent", "emotional_crisis"}

INTENT_TO_TOPIC = {
    "pregnancy_general": "week_guidance",
    "symptom_caution": "symptoms",
    "urgent_red_flag": "warning_signs",
    "emotional_support": "emotional_wellbeing",
    "emotional_crisis": "safety",
    "nutrition": "nutrition",
    "appointment_prep": "appointment_prep",
    "postpartum": "postpartum",
    "partner_support": "partner_support",
    "unknown": "week_guidance",
}

