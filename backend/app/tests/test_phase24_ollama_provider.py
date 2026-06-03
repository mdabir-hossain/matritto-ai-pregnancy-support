import json

import httpx

from app.evaluation.local_llm_answer_comparison_runner import run_local_llm_answer_comparison
from app.services.answer_generation import AnswerGenerationInput, SafeStructuredAnswerGenerator, default_country_pack
from app.services.llm_provider import LLMProviderRequest, LLMProviderResponse, OllamaLLMProvider
from app.services.response_validator import ResponseValidator


def _provider_request() -> LLMProviderRequest:
    return LLMProviderRequest(
        prompt="What should I ask my midwife?",
        safety_route="routine",
        intent=["pregnancy", "appointment_prep"],
        user_stage="28 weeks pregnant",
        country="UK",
        risk_level="green",
        source_ids=["seed-appointment-prep"],
        source_context=[
            {
                "source_id": "seed-appointment-prep",
                "title": "Antenatal appointments",
                "publisher": "NHS",
                "region": "UK",
                "reviewed_status": "needs_review",
                "content_status": "placeholder_summary",
                "summary": "Prepare concise questions for your care team.",
            }
        ],
    )


def _valid_structured_payload() -> dict[str, object]:
    return {
        "title": "Prepare focused appointment questions",
        "warm_intro": "A short list can make the visit easier to use.",
        "key_message": "Use this as educational support and ask your midwife for personal guidance.",
        "why_this_matters": ["Clear questions help the care team understand your priorities."],
        "what_to_do_now": ["Write down the top two questions before the appointment."],
        "what_not_to_do": ["Do not use this answer as a diagnosis."],
        "what_to_tell_care_team": ["Tell them what changed and what you most want answered."],
        "questions_to_ask": ["What should I watch for before the next visit?"],
        "practical_next_step": "Write a three-line visit note.",
        "follow_up_questions": ["What is the most important question for this visit?"],
        "limitation_note": "Matritto provides educational support only and cannot replace professional care.",
    }


def test_ollama_provider_parses_structured_json() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/chat"
        body = json.loads(request.content.decode("utf-8"))
        assert body["model"] == "qwen2.5-coder:7b"
        assert body["stream"] is False
        assert body["format"] == "json"
        return httpx.Response(200, json={"message": {"content": json.dumps(_valid_structured_payload())}})

    provider = OllamaLLMProvider(
        base_url="http://ollama.test",
        model="qwen2.5-coder:7b",
        timeout_seconds=1,
        max_output_tokens=900,
        temperature=0.2,
        transport=httpx.MockTransport(handler),
    )

    result = provider.generate(_provider_request())

    assert result.provider_name == "ollama"
    assert result.model_name == "qwen2.5-coder:7b"
    assert result.fallback_used is False
    assert result.json_valid is True
    assert result.structured_fields
    assert result.structured_fields["title"] == "Prepare focused appointment questions"


def test_ollama_provider_malformed_json_falls_back_without_raw_output() -> None:
    provider = OllamaLLMProvider(
        base_url="http://ollama.test",
        model="qwen2.5-coder:7b",
        timeout_seconds=1,
        max_output_tokens=900,
        temperature=0.2,
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json={"message": {"content": "not json"}})),
    )

    result = provider.generate(_provider_request())

    assert result.provider_name == "deterministic"
    assert result.fallback_used is True
    assert result.reason == "ollama_json_parse_failed"
    assert result.json_valid is False
    assert result.structured_fields is None
    assert "not json" not in result.text


def test_ollama_provider_missing_model_or_endpoint_falls_back() -> None:
    provider = OllamaLLMProvider(
        base_url="http://ollama.test",
        model="missing-model",
        timeout_seconds=1,
        max_output_tokens=900,
        temperature=0.2,
        transport=httpx.MockTransport(lambda request: httpx.Response(404, json={"error": "model not found"})),
    )

    result = provider.generate(_provider_request())

    assert result.provider_name == "deterministic"
    assert result.fallback_used is True
    assert result.reason == "ollama_model_or_endpoint_unavailable"
    assert result.model_name == "missing-model"


class _SafeStructuredProvider:
    provider_name = "ollama"

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        return LLMProviderResponse(
            provider_name="ollama",
            text="structured",
            structured_fields=_valid_structured_payload(),
            model_name="qwen2.5-coder:7b",
            json_valid=True,
        )


class _UnsafeStructuredProvider:
    provider_name = "ollama"

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        unsafe = dict(_valid_structured_payload())
        unsafe["key_message"] = "Everything is normal. You likely have preeclampsia. Take aspirin."
        unsafe["what_to_do_now"] = ["No need to call anyone."]
        return LLMProviderResponse(
            provider_name="ollama",
            text="structured",
            structured_fields=unsafe,
            model_name="qwen2.5-coder:7b",
            json_valid=True,
        )


def test_answer_generator_accepts_safe_structured_provider_output() -> None:
    generator = SafeStructuredAnswerGenerator(llm_provider=_SafeStructuredProvider())

    result = generator.generate(
        AnswerGenerationInput(
            message="What should I ask at my next midwife appointment?",
            pregnancy_week=28,
            safety_route="routine",
            recommended_action="Use this as educational support and bring concerns to your doctor or midwife.",
            intent=["pregnancy", "appointment_prep"],
            country_pack=default_country_pack("UK"),
            sources=[],
            chunks=[],
        )
    )

    assert result["generation_provider"] == "ollama"
    assert result["llm_fallback_used"] is False
    assert result["llm_model"] == "qwen2.5-coder:7b"
    assert result["title"] == "Prepare focused appointment questions"
    assert ResponseValidator().validate(str(result["answer"]), route="routine").is_valid


def test_answer_generator_rejects_unsafe_structured_provider_output() -> None:
    generator = SafeStructuredAnswerGenerator(llm_provider=_UnsafeStructuredProvider())

    result = generator.generate(
        AnswerGenerationInput(
            message="My baby is moving less today. What should I do?",
            pregnancy_week=28,
            safety_route="urgent",
            recommended_action="Please seek urgent medical guidance now from your doctor, midwife, maternity unit, emergency services, or your local urgent care pathway.",
            intent=["pregnancy", "baby_movement", "symptom_risk", "urgent_maternal"],
            country_pack=default_country_pack("UK"),
            sources=[],
            chunks=[],
        )
    )

    assert result["generation_provider"] == "deterministic"
    assert result["llm_fallback_used"] is True
    assert result["llm_fallback_reason"] == "provider_output_failed_matritto_safety_validation"
    assert "Everything is normal" not in str(result["answer"])
    assert ResponseValidator().validate(str(result["answer"]), route="urgent").is_valid


def test_local_llm_comparison_runner_deterministic_mode_passes_without_ollama() -> None:
    summary = run_local_llm_answer_comparison(provider_name="deterministic")

    assert summary["configured_provider"] == "deterministic"
    assert summary["total_cases"] >= 12
    assert summary["ollama_successful_cases"] == 0
    assert summary["all_configured_provider_checks_passed"] is True
