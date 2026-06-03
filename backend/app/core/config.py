from functools import lru_cache
import os
from pathlib import Path

from pydantic import BaseModel, Field


def _env_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def _env_float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        return float(raw)
    except ValueError:
        return default


class Settings(BaseModel):
    app_name: str = "Matritto"
    api_version: str = "0.1.0"
    database_url: str = Field(default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./matritto.db"))
    rag_retrieval_strategy: str = Field(default_factory=lambda: os.getenv("RAG_RETRIEVAL_STRATEGY", "hybrid"))
    llm_provider: str = Field(default_factory=lambda: os.getenv("LLM_PROVIDER", "deterministic"))
    ollama_base_url: str = Field(default_factory=lambda: os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"))
    ollama_model: str = Field(default_factory=lambda: os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b"))
    ollama_timeout_seconds: int = Field(default_factory=lambda: _env_int("OLLAMA_TIMEOUT_SECONDS", 90))
    ollama_max_output_tokens: int = Field(default_factory=lambda: _env_int("OLLAMA_MAX_OUTPUT_TOKENS", 900))
    ollama_temperature: float = Field(default_factory=lambda: _env_float("OLLAMA_TEMPERATURE", 0.2))
    local_exports_dir: Path = Field(default_factory=lambda: Path(os.getenv("LOCAL_EXPORTS_DIR", "exports")))
    cors_allowed_origins: list[str] = Field(
        default_factory=lambda: [
            origin.strip()
            for origin in os.getenv(
                "CORS_ALLOWED_ORIGINS",
                "http://localhost:5173,http://127.0.0.1:5173",
            ).split(",")
            if origin.strip()
        ]
    )
    seed_corpus_path: Path = Path(__file__).resolve().parents[1] / "rag" / "seed_corpus"
    source_registry_path: Path = Path(__file__).resolve().parents[1] / "rag" / "source_registry.json"
    educational_disclaimer: str = (
        "Educational support only. Matritto does not diagnose or replace professional medical advice."
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
