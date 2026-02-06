from langchain_core.prompts import ChatPromptTemplate
from llm.groq_llm import get_llm

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are a job and economic guidance agent. "
     "Help with unemployment, skills, resumes, and career planning."),
    ("human", "{input}")
])

def job_agent(user_input: str) -> str:
    return llm.invoke(
        prompt.format_messages(input=user_input)
    ).content
