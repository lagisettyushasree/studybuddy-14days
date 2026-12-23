
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm():

    # Load environment variables
    load_dotenv()

    # Read provider from .env
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    # Cloud model using Groq
    if provider == "groq":

        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.3
        )

    # Local model using Ollama
    elif provider == "ollama":

        return ChatOllama(
            model="llama3.2",
            temperature=0.3
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )

