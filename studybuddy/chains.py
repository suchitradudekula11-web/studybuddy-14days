
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm

# Initialize the language model
llm = get_llm()

# Step 1: Explain Chain
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a patient teacher. Explain topics to a {level} learner "
        "in simple language and under 120 words."
    ),
    (
        "human",
        "Explain the topic: {topic}"
    ),
])

explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)

# Step 2: Revision Points Prompt
revision_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short and easy revision bullet points:\n\n{text}"
)

# Complete Study Chain
study_chain = (
    explain_chain
    | RunnableLambda(lambda explanation: {"text": explanation})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# Test the chains using three topics
if __name__ == "__main__":

    topics = [
        {"level": "college", "topic": "Machine Learning"},
        {"level": "college", "topic": "Data Science"},
        {"level": "college", "topic": "Artificial Intelligence"},
    ]

    print("\n===== EXPLAIN CHAIN =====")

    explanation = explain_chain.invoke({
        "level": "school",
        "topic": "Embeddings"
    })

    print(explanation)

    print("\n===== STUDY CHAIN BATCH OUTPUT =====")

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print("\nTopic:", topic["topic"])
        print(result)
        print("----------------------------")
