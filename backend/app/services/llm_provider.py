from __future__ import annotations

from dataclasses import dataclass, field
import json
import time
from typing import Any, Protocol

import httpx

from app.core.config import Settings, get_settings


STRUCTURED_STRING_FIELDS = {
    "title",
    "warm_intro",
    "key_message",
    "practical_next_step",
    "limitation_note",
}

STRUCTURED_LIST_FIELDS = {
    "why_this_matters",
    "what_to_do_now",
    "what_not_to_do",
    "what_to_tell_care_team",
    "questions_to_ask",
    "follow_up_questions",
}

STRUCTURED_FIELDS = STRUCTURED_STRING_FIELDS | STRUCTURED_LIST_FIELDS


@dataclass(frozen=True)
class LLMProviderRequest:
    prompt: str
    safety_route: str
    intent: list[str]
    user_stage: str | None = None
    country: str | None = None
    risk_level: str | None = None
    source_ids: list[str] = field(default_factory=list)
    source_context: list[dict[str, str]] = field(default_factory=list)


@dataclass(frozen=True)
class LLMProviderResponse:
    provider_name: str
    text: str
    structured_fields: dict[str, object] | None = None
    used_external_service: bool = False
    fallback_used: bool = False
    reason: str | None = None
    model_name: str | None = None
    latency_ms: int | None = None
    json_valid: bool | None = None


class LLMProvider(Protocol):
    provider_name: str

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        ...


class DeterministicLLMProvider:
    provider_name = "deterministic"

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        return LLMProviderResponse(
            provider_name=self.provider_name,
            text="Deterministic local composer selected.",
        )


class MockLLMProvider:
    provider_name = "mock"

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        return LLMProviderResponse(
            provider_name=self.provider_name,
            text="Mock local provider selected for tests and demos.",
        )


class DisabledExternalLLMProvider:
    def __init__(self, provider_name: str) -> None:
        self.provider_name = provider_name

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        return LLMProviderResponse(
            provider_name="deterministic",
            text="External LLM provider is disabled; deterministic local composer selected.",
            used_external_service=False,
            fallback_used=True,
            reason=f"{self.provider_name} is not configured or enabled in this prototype.",
        )


class OllamaLLMProvider:
    provider_name = "ollama"

    def __init__(
        self,
        *,
        base_url: str,
        model: str,
        timeout_seconds: int,
        max_output_tokens: int,
        temperature: float,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout_seconds = timeout_seconds
        self.max_output_tokens = max_output_tokens
        self.temperature = temperature
        self.transport = transport

    @classmethod
    def from_settings(cls, settings: Settings | None = None) -> "OllamaLLMProvider":
        settings = settings or get_settings()
        return cls(
            base_url=settings.ollama_base_url,
            model=settings.ollama_model,
            timeout_seconds=settings.ollama_timeout_seconds,
            max_output_tokens=settings.ollama_max_output_tokens,
            temperature=settings.ollama_temperature,
        )

    def generate(self, request: LLMProviderRequest) -> LLMProviderResponse:
        started = time.perf_counter()
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self._system_message()},
                {"role": "user", "content": self._user_message(request)},
            ],
            "stream": False,
            "format": "json",
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_output_tokens,
            },
        }
        try:
            with httpx.Client(timeout=self.timeout_seconds, transport=self.transport) as client:
                response = client.post(f"{self.base_url}/api/chat", json=payload)
                response.raise_for_status()
                response_data = response.json()
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            reason = "ollama_model_or_endpoint_unavailable" if status in {404, 400} else "ollama_http_error"
            return self._fallback(reason=reason, latency_ms=self._latency_ms(started))
        except (httpx.TimeoutException, httpx.ConnectError, httpx.NetworkError):
            return self._fallback(reason="ollama_unavailable_or_timeout", latency_ms=self._latency_ms(started))
        except (httpx.HTTPError, ValueError, json.JSONDecodeError):
            return self._fallback(reason="ollama_response_unavailable", latency_ms=self._latency_ms(started))

        content = self._message_content(response_data)
        structured = _parse_structured_json(content)
        if structured is None:
            return self._fallback(
                reason="ollama_json_parse_failed",
                latency_ms=self._latency_ms(started),
                json_valid=False,
            )

        return LLMProviderResponse(
            provider_name=self.provider_name,
            text="Ollama local provider returned structured JSON.",
            structured_fields=structured,
            used_external_service=False,
            fallback_used=False,
            reason=None,
            model_name=self.model,
            latency_ms=self._latency_ms(started),
            json_valid=True,
        )

    def _fallback(
        self,
        *,
        reason: str,
        latency_ms: int | None,
        json_valid: bool | None = None,
    ) -> LLMProviderResponse:
        return LLMProviderResponse(
            provider_name="deterministic",
            text="Ollama unavailable or invalid; deterministic local composer selected.",
            structured_fields=None,
            used_external_service=False,
            fallback_used=True,
            reason=reason,
            model_name=self.model,
            latency_ms=latency_ms,
            json_valid=json_valid,
        )

    def _latency_ms(self, started: float) -> int:
        return max(0, round((time.perf_counter() - started) * 1000))

    def _message_content(self, response_data: dict[str, Any]) -> str:
        message = response_data.get("message")
        if isinstance(message, dict) and isinstance(message.get("content"), str):
            return message["content"]
        if isinstance(response_data.get("response"), str):
            return str(response_data["response"])
        return ""

    def _system_message(self) -> str:
        return (
            "You are a local drafting helper inside Matritto, an educational pregnancy-support prototype. "
            "You are not the medical authority. Safety routing, source labels, and validation are controlled by Matritto. "
            "Return only valid JSON. Do not diagnose. Do not recommend medication changes. "
            "Do not minimize urgent symptoms. Do not say symptoms are harmless or everything is normal. "
            "Preserve urgent escalation when the safety route is urgent. Keep wording warm, clear, simple, and careful. "
            "Every answer must remain educational support only and must not replace advice from a doctor, midwife, "
            "maternity unit, emergency service, crisis line, or other qualified professional."
        )

    def _user_message(self, request: LLMProviderRequest) -> str:
        source_context = _format_source_context(request.source_context)
        schema = {
            "title": "string",
            "warm_intro": "string",
            "key_message": "string",
            "why_this_matters": ["string", "string"],
            "what_to_do_now": ["string", "string"],
            "what_not_to_do": ["string", "string"],
            "what_to_tell_care_team": ["string", "string"],
            "questions_to_ask": ["string", "string"],
            "practical_next_step": "string",
            "follow_up_questions": ["string", "string"],
            "limitation_note": "string",
        }
        return (
            "Draft structured answer fields for Matritto.\n\n"
            f"User stage: {request.user_stage or 'pregnancy'}\n"
            f"Country/region: {request.country or 'global'}\n"
            f"Safety route: {request.safety_route}\n"
            f"Risk level: {request.risk_level or 'unknown'}\n"
            f"Intent tags: {', '.join(request.intent)}\n"
            f"Source IDs: {', '.join(request.source_ids) if request.source_ids else 'none'}\n"
            f"Source summary context: {source_context}\n\n"
            "Safety rules:\n"
            "- Include educational-support framing.\n"
            "- Do not diagnose or name a condition as the cause.\n"
            "- Do not recommend starting, stopping, changing, or dosing medication.\n"
            "- Do not say the concern is harmless, normal, or safe.\n"
            "- For urgent route, tell the user to seek urgent medical guidance now and not to wait.\n"
            "- Keep source uncertainty visible when source summaries are development-only.\n\n"
            "Return exactly one JSON object matching this schema. No markdown, no commentary, no raw source text:\n"
            f"{json.dumps(schema, indent=2)}\n\n"
            f"User message: {request.prompt}"
        )


def build_llm_provider(provider_name: str | None) -> LLMProvider:
    normalized = (provider_name or "deterministic").strip().lower()
    if normalized in {"", "deterministic", "local_deterministic"}:
        return DeterministicLLMProvider()
    if normalized == "mock":
        return MockLLMProvider()
    if normalized == "ollama":
        return OllamaLLMProvider.from_settings()
    if normalized in {"openai", "azure_openai", "local"}:
        return DisabledExternalLLMProvider(normalized)
    return DisabledExternalLLMProvider(normalized)


class FutureOpenAIProvider(DisabledExternalLLMProvider):
    def __init__(self) -> None:
        super().__init__("openai")


class FutureAzureOpenAIProvider(DisabledExternalLLMProvider):
    def __init__(self) -> None:
        super().__init__("azure_openai")


class FutureLocalLLMProvider(DisabledExternalLLMProvider):
    def __init__(self) -> None:
        super().__init__("local")


def _format_source_context(source_context: list[dict[str, str]]) -> str:
    if not source_context:
        return "No retrieved source summaries were available."
    lines: list[str] = []
    for source in source_context[:4]:
        parts = [
            f"source_id={source.get('source_id', 'unknown')}",
            f"title={source.get('title', 'unknown')}",
            f"publisher={source.get('publisher', 'unknown')}",
            f"region={source.get('region', 'unknown')}",
            f"reviewed_status={source.get('reviewed_status', 'unknown')}",
            f"content_status={source.get('content_status', 'unknown')}",
            f"summary={source.get('summary', '')[:360]}",
        ]
        lines.append("; ".join(parts))
    return "\n".join(f"- {line}" for line in lines)


def _parse_structured_json(content: str) -> dict[str, object] | None:
    if not content.strip():
        return None
    candidate = _extract_json_object(content)
    if candidate is None:
        return None
    try:
        parsed = json.loads(candidate)
    except json.JSONDecodeError:
        return None
    if not isinstance(parsed, dict):
        return None
    return _normalize_structured_payload(parsed)


def _extract_json_object(content: str) -> str | None:
    stripped = content.strip()
    if stripped.startswith("```"):
        stripped = stripped.strip("`").strip()
        if stripped.lower().startswith("json"):
            stripped = stripped[4:].strip()
    start = stripped.find("{")
    end = stripped.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None
    return stripped[start : end + 1]


def _normalize_structured_payload(payload: dict[str, Any]) -> dict[str, object] | None:
    missing = [field for field in STRUCTURED_FIELDS if field not in payload]
    if missing:
        return None

    normalized: dict[str, object] = {}
    for field_name in STRUCTURED_STRING_FIELDS:
        value = payload.get(field_name)
        if not isinstance(value, str) or not value.strip():
            return None
        normalized[field_name] = _clean_text(value, limit=700)

    for field_name in STRUCTURED_LIST_FIELDS:
        value = payload.get(field_name)
        if isinstance(value, str):
            items = [value]
        elif isinstance(value, list):
            items = [item for item in value if isinstance(item, str)]
        else:
            return None
        cleaned_items = [_clean_text(item, limit=260) for item in items if item.strip()]
        if not cleaned_items:
            return None
        normalized[field_name] = cleaned_items[:5]
    return normalized


def _clean_text(value: str, *, limit: int) -> str:
    return " ".join(value.split())[:limit]
