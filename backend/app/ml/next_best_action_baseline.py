def score_next_best_action(features: dict[str, object]) -> float:
    score = 0.2
    score += 0.2 if int(features.get("symptom_count", 0)) > 0 else 0.0
    score += 0.2 if int(features.get("energy_level", 3)) <= 2 else 0.0
    score += 0.2 if float(features.get("engagement_score", 0.5)) < 0.35 else 0.0
    return round(score, 3)
