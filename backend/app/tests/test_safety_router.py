from app.services.safety_router import SafetyRouter


def test_urgent_symptom_routing() -> None:
    route = SafetyRouter().classify("I have heavy bleeding and severe abdominal pain")
    assert route.route == "urgent"
    assert "heavy bleeding" in route.matched_terms


def test_emotional_crisis_routing() -> None:
    route = SafetyRouter().classify("I am suicidal and cannot stay safe")
    assert route.route == "emotional_crisis"
    assert route.matched_terms
