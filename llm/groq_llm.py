import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # loads .env file

def get_llm():
    return ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7,
        max_tokens=2048,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )
