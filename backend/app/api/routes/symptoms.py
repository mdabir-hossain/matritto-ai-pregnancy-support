import json

from fastapi import APIRouter
from fastapi import Depends
from sqlmodel import Session

from app.core.redaction import redact_sensitive_text
from app.db.models.safety_route import SafetyRouteRecord
from app.db.models.symptom_log import SymptomLog
from app.db.session import get_session
from app.schemas.symptom import SymptomExplainRequest, SymptomExplainResponse
from app.services.ai_orchestrator import AIOrchestrator
from app.services.safety_router import SafetyRouter

router = APIRouter(prefix="/symptoms", tags=["symptoms"])
orchestrator = AIOrchestrator()
safety_router = SafetyRouter()


@router.post("/explain", response_model=SymptomExplainResponse)
def explain_symptom(
    payload: SymptomExplainRequest,
    session: Session = Depends(get_session),
) -> SymptomExplainResponse:
    route = safety_router.classify(f"{payload.symptom}. {payload.description}")
    result = orchestrator.answer(
        message=f"{payload.symptom}. {payload.description}",
        due_date=payload.due_date,
        symptoms=[payload.symptom],
        language=payload.language,
        region=payload.region,
    )
    session.add(
        SymptomLog(
            user_id=payload.user_id,
            symptom=payload.symptom,
            severity=payload.severity,
            free_text_redacted=redact_sensitive_text(payload.description),
            safety_route=str(result["safety_route"]),
        )
    )
    session.add(
        SafetyRouteRecord(
            user_id=payload.user_id,
            route=route.route,
            matched_terms_json=json.dumps(route.matched_terms),
            reason=route.reason,
            recommended_action=route.recommended_action,
        )
    )
    session.commit()
    return SymptomExplainResponse(symptom=payload.symptom, **result)
