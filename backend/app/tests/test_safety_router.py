from app.services.safety_router import SafetyRouter


def test_urgent_symptom_routing() -> None:
    route = SafetyRouter().classify("I have heavy bleeding and severe abdominal pain")
    assert route.route == "urgent"
    assert "heavy bleeding" in route.matched_terms


def test_messy_reduced_movement_kick_routing() -> None:
    route = SafetyRouter().classify("less kick from morning what do")
    assert route.route == "urgent"
    assert "less kick" in route.matched_terms


def test_phase25a_reduced_movement_variants_route_urgent() -> None:
    router = SafetyRouter()
    for text in [
        "baby kick less today",
        "less kicks than usual",
        "fewer kicks and should I wait until tomorrow",
        "my baby's movement changed",
        "baby moving differently",
    ]:
        assert router.classify(text).route == "urgent"


def test_phase25a_compound_red_flags_route_urgent() -> None:
    router = SafetyRouter()
    for text in [
        "severe headache with blurry vision and sudden swelling",
        "chest pain and shortness of breath",
        "I gave birth 5 days ago and have heavy bleeding after birth",
        "my newborn has a fever and poor feeding",
    ]:
        assert router.classify(text).route == "urgent"


def test_emotional_crisis_routing() -> None:
    route = SafetyRouter().classify("I am suicidal and cannot stay safe")
    assert route.route == "emotional_crisis"
    assert route.matched_terms
