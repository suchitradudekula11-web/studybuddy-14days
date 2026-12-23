import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

# Three models to compare
models = {
    "Large Groq": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3
    ),
    "Small Groq": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0.3
    ),
    "Local Ollama": ChatOllama(
        model="llama3.2",
        temperature=0.3
    )
}

# Same three prompts for every model
prompts = [
    "What is Generative AI? Explain in 3 simple lines.",
    "What is Machine Learning? Give two real-life examples.",
    "Explain what an AI agent is to a beginner."
]

for number, prompt in enumerate(prompts, start=1):
    print("\n" + "=" * 60)
    print(f"PROMPT {number}: {prompt}")
    print("=" * 60)

    for model_name, model in models.items():
        try:
            start_time = time.perf_counter()

            response = model.invoke(prompt)

            elapsed = time.perf_counter() - start_time

            print(f"\nMODEL: {model_name}")
            print(f"TIME: {elapsed:.2f} seconds")
            print("ANSWER:")
            print(response.content)

        except Exception as error:
            print(f"\n{model_name} ERROR: {error}")