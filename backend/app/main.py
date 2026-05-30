from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import (
    chat,
    checkins,
    consent,
    daily_brief,
    data_rights,
    health,
    onboarding,
    recommendations,
    symptoms,
    timeline,
    visit_prep,
    weekly_summary,
)
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.init_db import init_db

configure_logging()
settings = get_settings()

app = FastAPI(
    title="Matritto Backend",
    version=settings.api_version,
    description="Backend-first MVP for educational pregnancy guidance with safety boundaries.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type"],
)

app.include_router(health.router)
app.include_router(onboarding.router)
app.include_router(checkins.router)
app.include_router(symptoms.router)
app.include_router(chat.router)
app.include_router(timeline.router)
app.include_router(recommendations.router)
app.include_router(daily_brief.router)
app.include_router(visit_prep.router)
app.include_router(weekly_summary.router)
app.include_router(data_rights.router)
app.include_router(consent.router)


@app.on_event("startup")
def on_startup() -> None:
    init_db()
