
import time

from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

# Define the three models
models = {
    "Groq Large - GPT OSS 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    ),

    "Groq Small - Llama 8B": ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3
    ),

    "Local Ollama - Llama 3.2": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

# Three common prompts
prompts = [
    "What is generative AI? Explain in simple words.",
    "Explain the difference between AI and machine learning.",
    "What is an AI agent? Give one practical example."
]

# Compare models
for model_name, model in models.items():

    print("\n" + "=" * 60)
    print("MODEL:", model_name)

    for prompt in prompts:

        print("\nPROMPT:", prompt)

        start_time = time.perf_counter()

        try:
            response = model.invoke(prompt)
            elapsed = time.perf_counter() - start_time

            print("ANSWER:", response.content)
            print(f"TIME TAKEN: {elapsed:.2f} seconds")

        except Exception as error:
            print("ERROR:", error)
