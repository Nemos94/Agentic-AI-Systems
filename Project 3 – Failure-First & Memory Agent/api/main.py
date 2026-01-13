from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json

from src.failure_first.memory_store import MemoryStore
from src.failure_first.models import (
    CurrentRequest,
    FailureFirstInput,
    FailureFirstOutput,
)
from src.failure_first.agent import run_failure_first_agent


app = FastAPI(
    title="Failure-First Memory Agent",
    version="1.0.0",
)


def llm_call(system_prompt: str, user_prompt: str) -> str:
    # Mock simples para integração n8n ↔ FastAPI
    if "billing" in user_prompt or "invoice" in user_prompt:
        return json.dumps(
            {
                "likely_missing_information": ["invoice_id"],
                "identified_risks": [
                    {
                        "risk_type": "repeated_missing_information",
                        "description": "Similar billing cases failed when invoice_id was missing.",
                        "confidence": 0.82,
                    }
                ],
                "recommended_actions": ["REQUEST_CONTEXT"],
                "recommend_invoke_reasoning": True,
                "explanation": "Known billing pattern with missing invoice ID.",
            }
        )

    return json.dumps(
        {
            "likely_missing_information": [],
            "identified_risks": [],
            "recommended_actions": [],
            "recommend_invoke_reasoning": False,
            "explanation": "No known failure patterns matched.",
        }
    )


# ---- API SCHEMA ----
class FailureFirstRequest(BaseModel):
    case_signature: str
    category: str
    summary: str


@app.post("/failure-first", response_model=FailureFirstOutput)
def failure_first(req: FailureFirstRequest):
    try:
        store = MemoryStore("memory/failure_memory.json")

        current = CurrentRequest(
            case_signature=req.case_signature,
            category=req.category,
            summary=req.summary,
        )

        memory = store.find_relevant(
            case_signature=req.case_signature,
            category=req.category,
        )

        payload = FailureFirstInput(
            current_request=current,
            memory_records=memory,
        )

        result = run_failure_first_agent(
            payload=payload,
            llm_call=llm_call,
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))