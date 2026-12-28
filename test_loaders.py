from studybuddy.loaders import load_all

docs = load_all("data")

print("Total documents loaded:", len(docs))

for doc in docs:
    print("\nSource:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:150])