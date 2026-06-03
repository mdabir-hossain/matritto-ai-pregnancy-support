INTENT_LABELS = {
    "pregnancy_general",
    "early_pregnancy",
    "symptom_caution",
    "urgent_red_flag",
    "emotional_support",
    "emotional_crisis",
    "nutrition",
    "appointment_prep",
    "pregnancy_planning",
    "birth_preparation",
    "postpartum",
    "newborn_care",
    "feeding_support",
    "partner_support",
    "bangladesh_context",
    "unknown",
}

SAFETY_ROUTES = {"routine", "caution", "urgent", "emotional_crisis"}

INTENT_TO_TOPIC = {
    "pregnancy_general": "week_guidance",
    "early_pregnancy": "early_pregnancy",
    "symptom_caution": "symptoms",
    "urgent_red_flag": "warning_signs",
    "emotional_support": "emotional_wellbeing",
    "emotional_crisis": "safety",
    "nutrition": "nutrition",
    "appointment_prep": "appointment_prep",
    "pregnancy_planning": "pregnancy_planning",
    "birth_preparation": "birth_preparation",
    "postpartum": "postpartum",
    "newborn_care": "newborn_care",
    "feeding_support": "feeding_support",
    "partner_support": "partner_support",
    "bangladesh_context": "bangladesh_context",
    "unknown": "week_guidance",
}
