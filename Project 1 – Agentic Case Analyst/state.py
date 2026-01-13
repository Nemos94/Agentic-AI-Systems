def initial_state(email_text: str):
    return{
        "email_text":email_text,
        "triage":None,
        "context_decision":None,
        "missing_information":[],
        "risk_flags":[],
        "iteration":0,
        "max_iterations":4,
        "last_action":None,
        "actions_taken": []

    }