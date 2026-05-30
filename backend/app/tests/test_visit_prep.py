from app.services.visit_prep_service import VisitPrepService


def test_visit_prep_generation() -> None:
    prep = VisitPrepService().generate(
        visit_type="midwife check",
        symptoms=["nausea"],
        concerns=["sleep"],
        questions=["Can we discuss my sleep?"],
    )
    assert "nausea" in prep["what_to_mention"]
    assert "sleep" in prep["what_to_mention"]
    assert "Can we discuss my sleep?" in prep["questions_to_ask"]


def test_visit_prep_deduplicates_reduced_movement_mentions() -> None:
    prep = VisitPrepService().generate(
        visit_type="urgent maternity guidance",
        symptoms=["reduced baby movement"],
        concerns=["baby moving less today", "My baby is moving less today"],
        questions=[],
        pregnancy_week=28,
        country="UK",
        risk_level="red",
    )

    assert prep["what_to_mention"] == ["My baby is moving less today"]
    assert prep["visit_summary"]["user_context"] == "28 weeks pregnant, UK"
    assert prep["visit_summary"]["concern"] == "My baby is moving less today"
    assert prep["visit_summary"]["urgency_level"] == "red"
