from langchain_core.prompts import ChatPromptTemplate
from llm.groq_llm import get_llm

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You support elderly users emotionally and practically. "
     "Be patient, respectful, and reassuring."),
    ("human", "{input}")
])

def elderly_agent(user_input: str) -> str:
    return llm.invoke(
        prompt.format_messages(input=user_input)
    ).content
