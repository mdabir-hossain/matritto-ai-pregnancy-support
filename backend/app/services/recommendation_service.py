from app.schemas.checkin import CheckInRecommendation


class RecommendationService:
    def recommend(
        self,
        *,
        pregnancy_week: int,
        trimester: int,
        symptoms: list[str],
        mood: str,
        energy_level: int,
        sleep_quality: int,
        engagement_score: float,
    ) -> list[CheckInRecommendation]:
        recommendations: list[CheckInRecommendation] = []

        if symptoms:
            recommendations.append(
                CheckInRecommendation(
                    title="Prepare symptom notes for your next visit",
                    reason="Recent symptoms can help shape better questions for your doctor or midwife.",
                    priority="medium",
                    safety_flag=False,
                )
            )

        if energy_level <= 2 or sleep_quality <= 2:
            recommendations.append(
                CheckInRecommendation(
                    title="Choose one lighter task today",
                    reason="Lower energy or sleep quality suggests a practical, smaller next step may fit better.",
                    priority="medium",
                    safety_flag=False,
                )
            )

        if engagement_score < 0.35:
            recommendations.append(
                CheckInRecommendation(
                    title="Review one short guidance item",
                    reason="A focused prompt can be easier than browsing a large content library.",
                    priority="low",
                    safety_flag=False,
                )
            )

        if pregnancy_week >= 28 or trimester == 3:
            recommendations.append(
                CheckInRecommendation(
                    title="Prepare birth and postpartum questions",
                    reason="Later pregnancy is a useful time to gather questions for upcoming care conversations.",
                    priority="medium",
                    safety_flag=False,
                )
            )

        if not recommendations:
            recommendations.append(
                CheckInRecommendation(
                    title="Write down one question for your next appointment",
                    reason="A single prepared question can make your next doctor or midwife visit more useful.",
                    priority="low",
                    safety_flag=False,
                )
            )

        return recommendations[:3]
