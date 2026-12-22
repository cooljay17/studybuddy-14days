from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()  # reads GROQ_API_KEY from .env
def get_llm(temperature: float):
    return ChatGroq(    
        model="openai/gpt-oss-20b",
        temperature=temperature,
        max_tokens=4500,
        api_key=os.getenv("GROQ_API_KEY"),
    )


reply = get_llm(0).invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print("Zero temperature reply-->",reply.content)

reply = get_llm(1.0).invoke([
    ("system", "You are an advanced researcher."),
    ("human", "Explain what an LLM is in 3 short lines."),
])
print("1.0 temperature with different system reply-->",reply.content)