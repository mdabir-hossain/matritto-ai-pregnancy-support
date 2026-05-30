def build_personalization_features(
    *,
    pregnancy_week: int,
    trimester: int,
    symptoms: list[str],
    mood: str,
    energy_level: int,
    sleep_quality: int,
    engagement_score: float,
) -> dict[str, object]:
    return {
        "pregnancy_week": pregnancy_week,
        "trimester": trimester,
        "symptom_count": len(symptoms),
        "mood": mood,
        "energy_level": energy_level,
        "sleep_quality": sleep_quality,
        "engagement_score": engagement_score,
    }
