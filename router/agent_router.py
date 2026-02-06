from agents.classifier import classify_problem
from agents.emotional import emotional_agent
from agents.job import job_agent
from agents.elderly import elderly_agent
from agents.welfare import welfare_agent
from agents.safety import safety_agent

def route_agent(user_input: str) -> str:
    category = classify_problem(user_input)

    if category == "EMOTIONAL":
        return emotional_agent(user_input)
    elif category == "JOB":
        return job_agent(user_input)
    elif category == "ELDERLY":
        return elderly_agent(user_input)
    elif category == "WELFARE":
        return welfare_agent(user_input)
    elif category in ["SAFETY", "ETHICS"]:
        return safety_agent(user_input)
    else:
        return "I’m here to help. Could you please explain your situation a bit more?"
