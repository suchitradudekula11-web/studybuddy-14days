
from studybuddy.rag import rag_chain, get_sources

# Five questions that should be answered from your notes
questions = [
    "What is Python?",
    "What are variables in Python?",
    "What are Python data types?",
    "What are loops in Python?",
    "What are functions in Python?"
]

print("\n========== ANSWERABLE QUESTIONS ==========")

for question in questions:

    print("\nQUESTION:", question)

    answer = rag_chain.invoke(question)

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")
    sources = get_sources(question)

    for source in sources:
        print(
            f"File: {source['source']}, "
            f"Page: {source['page']}"
        )


# Two questions not covered by your notes
unknown_questions = [
    "What is the capital of Japan?",
    "Explain quantum mechanics in detail."
]

print("\n========== UNANSWERABLE QUESTIONS ==========")

for question in unknown_questions:

    print("\nQUESTION:", question)

    answer = rag_chain.invoke(question)

    print("\nANSWER:")
    print(answer)

    print("\nSOURCES:")
    sources = get_sources(question)

    for source in sources:
        print(
            f"File: {source['source']}, "
            f"Page: {source['page']}"
        )
