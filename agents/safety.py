from langchain_core.prompts import ChatPromptTemplate
from llm.groq_llm import get_llm

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You provide ethical, safety-aware guidance for sensitive issues "
     "like harassment, abuse, or exploitation."),
    ("human", "{input}")
])

def safety_agent(user_input: str) -> str:
    return llm.invoke(
        prompt.format_messages(input=user_input)
    ).content
