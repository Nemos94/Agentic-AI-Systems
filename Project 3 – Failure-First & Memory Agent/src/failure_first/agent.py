# src/failure_first/agent.py
from __future__ import annotations

import json
from typing import Callable

from .models import FailureFirstInput, FailureFirstOutput


SYSTEM_PROMPT = """you are a Failure-First Memory Agent.

Your role is to prevent repeated mistakes by learning from past failures.

You do NOT decide actions.
You do NOT execute actions.
You only analyze patterns from memory and provide preventive guidance.

You must:
- Use only the provided memory records
- Identify risks based on past failures
- Recommend preventive actions
- Be conservative when unsure
-Avoid give non sense answers

If no relevant memory exists, return low risk.
Your output MUST be valid JSON and follow the exact schema.
"""

USER_PROMPT_TEMPLATE = """Current request:
- Case signature: {case_signature}
- Category: {category}
- Summary: {summary}

Relevant memory records (JSON):
{memory_records_json}

Analyze whether this request matches known failure patterns.
Identify likely missing information or risks.
Recommend preventive actions if applicable.

Return ONLY a JSON object that matches the schema exactly.
"""

def build_user_prompt(payload: FailureFirstInput) -> str:
    return USER_PROMPT_TEMPLATE.format(
        case_signature = payload.current_request.case_signature,
        category = payload.current_request.category,
        summary = payload.current_request.summary,
        memory_records_json=json.dumps([r.model_dump() for r in payload.memory_records], ensure_ascii=False),
    )

def run_failure_first_agent(
        payload: FailureFirstInput,
        llm_call: Callable[[str, str], str],
) -> FailureFirstOutput:
    """
    llm_call(system_prompt, user_prompt) -> raw_text (string)
    Must return JSON text.
    """

    user_prompt = build_user_prompt(payload)
    raw = llm_call(SYSTEM_PROMPT, user_prompt)

    # Parse + validate contract strictly
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"LLM returned non-JSON output: {e}\nRaw:\n{raw}") from e

    # Pydantic validation (enforces allowed actions + fields)
    return FailureFirstOutput.model_validate(parsed)