
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Model configurations
models = {
    "Groq Large 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    ),

    "Groq Small 20B": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    ),

    "Ollama Local": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

# Same three prompts for every model
prompts = [
    "What is Generative AI? Explain in simple words.",

    "What is an AI agent? Give one real-world example.",

    "Explain the difference between Machine Learning "
    "and Deep Learning in simple words."
]

# Compare models
for prompt_number, prompt in enumerate(prompts, start=1):

    print("\n" + "=" * 60)
    print(f"QUESTION {prompt_number}: {prompt}")
    print("=" * 60)

    for model_name, model in models.items():

        try:
            start_time = time.perf_counter()

            response = model.invoke(prompt)

            end_time = time.perf_counter()

            elapsed = end_time - start_time

            print(f"\nMODEL: {model_name}")
            print(f"TIME: {elapsed:.2f} seconds")
            print("ANSWER:")
            print(response.content)

        except Exception as error:
            print(f"\nMODEL: {model_name}")
            print("ERROR:", error)