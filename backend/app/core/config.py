from functools import lru_cache
import os
from pathlib import Path

from pydantic import BaseModel, Field


class Settings(BaseModel):
    app_name: str = "Matritto"
    api_version: str = "0.1.0"
    database_url: str = Field(default_factory=lambda: os.getenv("DATABASE_URL", "sqlite:///./matritto.db"))
    rag_retrieval_strategy: str = Field(default_factory=lambda: os.getenv("RAG_RETRIEVAL_STRATEGY", "hybrid"))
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
