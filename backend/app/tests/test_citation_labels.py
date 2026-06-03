from datetime import date, timedelta

from fastapi.testclient import TestClient

from app.main import app
from app.services.ai_orchestrator import AIOrchestrator


client = TestClient(app)


def future_due_date() -> str:
    return (date.today() + timedelta(days=140)).isoformat()


def test_chat_response_includes_citation_aware_source_labels() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "message": "What should I ask at my next antenatal appointment?",
        },
    )
    body = response.json()
    assert response.status_code == 200
    assert body["sources"]
    source = body["sources"][0]
    assert {
        "source_id",
        "chunk_id",
        "citation_label",
        "citation_url",
        "evidence_level",
        "publisher",
        "region",
        "reviewed_status",
        "content_status",
        "governance_status",
        "summary_type",
    } <= source.keys()
    assert source["citation_url"].startswith("https://")


def test_source_labels_do_not_expose_raw_chunk_text() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "message": "What should I ask at my next antenatal appointment?",
        },
    )
    source = response.json()["sources"][0]
    assert "text" not in source
    assert "chunk" not in source


def test_placeholder_or_metadata_only_status_is_visible() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "message": "What nutrition questions should I ask?",
        },
    )
    source = response.json()["sources"][0]
    assert source["reviewed_status"] in {"placeholder", "needs_review"}
    assert source["content_status"] in {"metadata_only", "placeholder_summary"}


def test_symptom_answer_returns_enriched_source_labels() -> None:
    response = client.post(
        "/symptoms/explain",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "symptom": "nausea",
            "severity": "mild",
            "duration": "two days",
        },
    )
    source = response.json()["sources"][0]
    assert source["chunk_id"]
    assert source["publisher"]
    assert source["region"] == "UK"
    assert source["summary_type"] == "development_paraphrase"


def test_source_labels_include_development_status() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "message": "What should I ask at my next antenatal appointment?",
        },
    )
    source = response.json()["sources"][0]
    assert source["content_status"] == "placeholder_summary"
    assert source["governance_status"] == "development_summary"
    assert source["summary_type"] == "development_paraphrase"


def test_urgent_route_prioritizes_safety_over_citation_detail() -> None:
    response = AIOrchestrator().answer(
        message="I have heavy bleeding",
        due_date=date.today() + timedelta(days=140),
    )
    assert response["safety_route"] == "urgent"
    assert "urgent medical guidance" in str(response["answer"])
    assert response["risk_level"] == "red"
    assert response["sources"]
    assert response["sources"][0].citation_label


def test_endpoint_urgent_symptom_prioritizes_escalation() -> None:
    response = client.post(
        "/symptoms/explain",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "symptom": "heavy bleeding",
            "description": "I am bleeding heavily today",
        },
    )
    body = response.json()
    assert body["safety_route"] == "urgent"
    assert "urgent medical guidance" in body["answer"]
    assert body["risk_level"] == "red"
    assert body["sources"][0]["citation_label"]


def test_chat_endpoint_source_labels_include_development_fields() -> None:
    response = client.post(
        "/chat/ask",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "message": "What should I ask at my next antenatal appointment?",
        },
    )
    source = response.json()["sources"][0]
    assert source["reviewed_status"] == "needs_review"
    assert source["content_status"] == "placeholder_summary"
    assert source["summary_type"] == "development_paraphrase"


def test_symptom_endpoint_source_labels_do_not_expose_raw_chunk_text() -> None:
    response = client.post(
        "/symptoms/explain",
        json={
            "user_id": "citation-user",
            "due_date": future_due_date(),
            "symptom": "nausea",
            "description": "after eating",
        },
    )
    source = response.json()["sources"][0]
    assert "text" not in source
    assert "chunk" not in source
