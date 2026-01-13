import json
from openai import OpenAI

client = OpenAI()

def supervisor_llm_agent(state: dict) -> dict:
    prompt = open("prompts/supervisor.txt").read()
    prompt = prompt.replace("{{STATE}}", json.dumps(state, indent=2))

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "system", "content": prompt}],
        temperature=0
    )

    raw_output = response.choices[0].message.content
    
    try:
        decision = json.loads(raw_output)
        return decision
    except json.JSONDecodeError:
        return{
            "action": "ESCALATE",
            "reason": "Invalid JSON returned by LLM"
        }
    