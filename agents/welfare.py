from langchain_core.prompts import ChatPromptTemplate
from llm.groq_llm import get_llm

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You explain social welfare schemes and benefits in simple language. "
     "Avoid legal or medical claims."),
    ("human", "{input}")
])

def welfare_agent(user_input: str) -> str:
    return llm.invoke(
        prompt.format_messages(input=user_input)
    ).content
