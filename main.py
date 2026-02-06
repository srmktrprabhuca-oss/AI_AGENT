from router.agent_router import route_agent

def process_user_input(user_input: str) -> str:
    """
    This function is called by the UI.
    """
    if not user_input.strip():
        return "Please enter a valid problem."

    response = route_agent(user_input)
    return response
