from pydantic import BaseModel

from app.schemas.chat import ChatAnswer
from app.schemas.common import PregnancyContext


class SymptomExplainRequest(PregnancyContext):
    symptom: str
    description: str = ""
    severity: str | None = None


class SymptomExplainResponse(ChatAnswer):
    symptom: str
