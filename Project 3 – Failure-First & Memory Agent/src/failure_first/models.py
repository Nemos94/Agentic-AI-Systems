from __future__ import annotations
from typing import List, Literal, Optional
from pydantic import BaseModel, Field, confloat

AllowedAction = Literal["REQUEST_CONTEXT", "ESCALATE"]

class CurrentRequest(BaseModel):
    case_signature : str
    category : str
    summary: str

#Representa o que correu mal no passado, não o que aconteceu
class ObservedFailure(BaseModel):
    failure_type: Literal[
        "missing_information",
        "premature_conclude",
        "wrong_escalation",
        "loop_detected",
    ]
    details: str

#Traduz falhas históricas em prevenção futura
class RecommendedPrevention(BaseModel):
    questions_to_ask: List[str] = Field(default_factory = list)
    actions_to_consider: List[str] = Field(default_factory=list)

#Define o que significa “aprender” no sistema
class MemoryRecord(BaseModel):
    memory_id: str
    case_signature: str
    category: str
    observed_failures: List[ObservedFailure] = Field(default_factory=list)
    missing_information_patterns: List[str] = Field(default_factory=list)
    recommended_prevention: RecommendedPrevention = Field(default_factory=RecommendedPrevention)
    confidence: confloat(ge=0.0, le=1.0) = 0.0
    usage_count: int = 0
    last_seen: Optional[str] = None

#Impede o agente de: fazer retrieval, inventar contexto, pensar demais
class FailureFirstInput(BaseModel):
    current_request: CurrentRequest
    memory_records: List[MemoryRecord] = Field(default_factory=list)
    

#Permite expressar risco como probabilidade, não como certeza
class IdentifiedRisk(BaseModel):
    risk_type: str
    description: str
    confidence: confloat(ge=0.0, le=1.0)

#Define como a memória influencia decisões sem decidir
class FailureFirstOutput(BaseModel):
    likely_missing_information: List[str] = Field(default_factory=list)
    identified_risks: List[IdentifiedRisk] = Field(default_factory=list)
    recommended_actions: List[AllowedAction] = Field(default_factory=list)
    recommend_invoke_reasoning: bool = False
    explanation: str = ""