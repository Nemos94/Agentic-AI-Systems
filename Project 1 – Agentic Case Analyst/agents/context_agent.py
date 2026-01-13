def context_agent(triage, historical_context=""):
    return {
        "should_request_context": False,
        "reason": "Issue is clear without historical lookup",
        "suggested_query": ""
    }