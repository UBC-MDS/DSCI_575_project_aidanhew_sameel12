import os
from dotenv import load_dotenv, find_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv(find_dotenv())
print("KEY:", os.getenv("GROQ_API_KEY"))
print(".env found at:", find_dotenv())


def load_llm(model: str = "llama-3.1-8b-instant", temperature: float = 0.2) -> ChatGroq:
    """
    Creates a ChatGroq LLM.
    We chose temperature=0.2 to keep answers generally factual and consistent, which is what we'd want for RAG.
    """
    return ChatGroq(
        model=model,
        temperature=temperature,
        api_key=os.getenv("GROQ_API_KEY"),
    )


def generate(llm: ChatGroq, prompt: str) -> str:
    """
    Returns text generated from a plain string prompt as a string.
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content


if __name__ == "__main__":
    # makes it easy to test the LLM by running the script
    llm = load_llm()
    answer = generate(llm, "What are the best acoustic guitars for beginners?")
    print(answer)