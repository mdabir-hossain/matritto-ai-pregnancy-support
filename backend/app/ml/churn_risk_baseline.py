def estimate_churn_risk(days_since_last_checkin: int, engagement_score: float) -> str:
    if days_since_last_checkin >= 10 or engagement_score < 0.2:
        return "high"
    if days_since_last_checkin >= 5 or engagement_score < 0.4:
        return "medium"
    return "low"
