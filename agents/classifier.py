from langchain_core.prompts import ChatPromptTemplate
from llm.groq_llm import get_llm

llm = get_llm()

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Classify the social/economic problem. "
     "Return ONLY one: EMOTIONAL, JOB, ELDERLY, WELFARE, SAFETY, ETHICS"),
    ("human", "{input}")
])

def classify_problem(user_input: str) -> str:
    response = llm.invoke(
        prompt.format_messages(input=user_input)
    )
    return response.content.strip().upper()
