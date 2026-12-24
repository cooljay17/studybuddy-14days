from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
import time
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(option: str, temperature: float):
    if option == "local":
        return ChatOllama(
            model=os.getenv("LOCAL_LLM_PROVIDER"),
            temperature=temperature,
        )
    if option == "external":
        return ChatGroq(
            model=os.getenv("EXTERNAL_LLM_PROVIDER"),
            temperature=temperature,
            max_tokens=4500,
            api_key=os.getenv("EXTERNAL_LLM_API_KEY"),
        )


"""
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

"""


def compare_models():
    models = {"groq": get_llm("external", 0), "local olama": get_llm("local", 0)}
    for name, model in models.items():
        start = time.time()
        answer = model.invoke("What is generative AI? Answer in one line.").content
        print(f"{name}: {time.time() - start:.1f}s -> {answer}")


#compare_models()
