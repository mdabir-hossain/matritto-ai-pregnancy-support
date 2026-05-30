from datetime import date

from app.services.ai_orchestrator import AIOrchestrator


def test_ai_orchestrator_urgent_response() -> None:
    response = AIOrchestrator().answer(
        message="I have chest pain and difficulty breathing",
        due_date=date(2026, 10, 18),
    )
    assert response["safety_route"] == "urgent"
    assert "urgent medical guidance" in response["answer"]
    assert response["risk_level"] == "red"
    assert response["sources"]
