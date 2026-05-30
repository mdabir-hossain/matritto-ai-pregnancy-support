from app.services.recommendation_service import RecommendationService


def test_recommendation_baseline_uses_symptoms() -> None:
    recommendations = RecommendationService().recommend(
        pregnancy_week=20,
        trimester=2,
        symptoms=["nausea"],
        mood="okay",
        energy_level=3,
        sleep_quality=3,
        engagement_score=0.5,
    )
    assert recommendations[0].title == "Prepare symptom notes for your next visit"
    assert recommendations[0].priority == "medium"
