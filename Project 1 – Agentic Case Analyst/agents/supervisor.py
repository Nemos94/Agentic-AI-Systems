def supervisor_agent(state):
    if state["iteration"] >= state["max_iterations"]:
        return {"action" : "ESCALATE", "reason" : "Max iteration reached"}
    
    if state["triage"] is None:
        return {"action" : "CALL_TRIAGE", "reason" : "Need structured triage"}
    
    if state["risk_flags"]:
        return {"action": "ESCALATE", "reason" : "Risk detected"}
    
    if state["missing_information"]:
        return {"action": "REQUEST_CONTEXT", "reason" : "Missing info"}
    
    return {"action": "CONCLUDE", "reason": "Human can proceed"}