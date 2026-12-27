
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm(temperature=0.3):
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing in .env")

        model_name = os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        )

        return ChatGroq(
            model=model_name,
            temperature=temperature,
            api_key=api_key
        )

    elif provider == "ollama":
        model_name = os.getenv(
            "OLLAMA_MODEL",
            "llama3.2"
        )

        return ChatOllama(
            model=model_name,
            temperature=temperature
        )

    else:
        raise ValueError(
            f"Unsupported LLM_PROVIDER: {provider}"
        )
