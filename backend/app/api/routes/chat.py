from datetime import date
import json

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.core.redaction import redact_sensitive_text
from app.db.models.chat_log import ChatLog
from app.db.session import get_session
from app.schemas.chat import ChatRequest, ChatResponse, ExplainSimplyResponse
from app.services.ai_orchestrator import AIOrchestrator
from app.services.simple_explainer import SimpleExplainer

router = APIRouter(prefix="/chat", tags=["chat"])
orchestrator = AIOrchestrator()
simple_explainer = SimpleExplainer()


@router.post("/ask", response_model=ChatResponse)
def ask(payload: ChatRequest, session: Session = Depends(get_session)) -> ChatResponse:
    try:
        due_date = date.fromisoformat(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="due_date must be YYYY-MM-DD") from exc
    result = orchestrator.answer(
        message=payload.message,
        due_date=due_date,
        symptoms=payload.symptoms,
        language=payload.language,
        region=payload.region,
    )
    source_ids = [source.source_id for source in result.get("sources", [])]
    session.add(
        ChatLog(
            user_id=payload.user_id,
            message_redacted=redact_sensitive_text(payload.message) or "",
            response_redacted=redact_sensitive_text(str(result["answer"])) or "",
            safety_route=str(result["safety_route"]),
            retrieved_source_ids_json=json.dumps(source_ids),
        )
    )
    session.commit()
    return ChatResponse(**result)


@router.post("/explain-simply", response_model=ExplainSimplyResponse)
def explain_simply(payload: ChatRequest, session: Session = Depends(get_session)) -> ExplainSimplyResponse:
    try:
        due_date = date.fromisoformat(payload.due_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail="due_date must be YYYY-MM-DD") from exc
    result = orchestrator.answer(
        message=payload.message,
        due_date=due_date,
        symptoms=payload.symptoms,
        language=payload.language,
        region=payload.region,
    )
    simple = simple_explainer.explain(result)
    validation = orchestrator.response_validator.validate(simple, route=str(result["safety_route"]))
    if not validation.is_valid:
        simple = validation.corrected_response or simple
    result["simple_explanation"] = simple
    result["short_answer"] = simple
    result["key_message"] = simple
    source_ids = [source.source_id for source in result.get("sources", [])]
    session.add(
        ChatLog(
            user_id=payload.user_id,
            message_redacted=redact_sensitive_text(payload.message) or "",
            response_redacted=redact_sensitive_text(simple) or "",
            safety_route=str(result["safety_route"]),
            retrieved_source_ids_json=json.dumps(source_ids),
        )
    )
    session.commit()
    return ExplainSimplyResponse(**result)
