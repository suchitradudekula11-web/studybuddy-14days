
from studybuddy.kb import build_index, get_retriever

# Build or load the knowledge base
store = build_index()

print("\nTotal indexed chunks:", store._collection.count())

# Five questions to test semantic search

questions = [
    "What is Python and why is it used?",
    "How are variables used to store data?",
    "What data types does Python support?",
    "How do loops work in Python?",
    "What are conditional statements in Python?"
]


print("\n========== FIVE SEMANTIC SEARCH QUESTIONS ==========")

retriever = get_retriever(k=3)

for question in questions:
    print("\nQuestion:", question)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source", "Unknown"))
        print("Page:", doc.metadata.get("page", "Unknown"))
        print("Content:", doc.page_content[:200])

# Compare k=2 and k=6
question = "How are LLMs trained?"

print("\n========== COMPARING K VALUES ==========")

for k in [2, 6]:
    retriever = get_retriever(k=k)

    results = retriever.invoke(question)

    print(f"\nk = {k}")
    print("Number of results:", len(results))

    for doc in results:
        print(
            "Source:", doc.metadata.get("source"),
            "| Page:", doc.metadata.get("page")
        )
        print("Content:", doc.page_content[:150])

# Compare similarity and MMR
print("\n========== SIMILARITY VS MMR ==========")

for search_type in ["similarity", "mmr"]:
    retriever = get_retriever(
        k=4,
        search_type=search_type
    )

    results = retriever.invoke(question)

    print(f"\nSearch type: {search_type}")

    for doc in results:
        print("Source:", doc.metadata.get("source"))
        print("Page:", doc.metadata.get("page"))
        print("Content:", doc.page_content[:150])