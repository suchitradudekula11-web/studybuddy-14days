from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

docs = load_all("data")

text = "\n\n".join(doc.page_content for doc in docs)

chain = summarise_chain()

summary = chain.invoke({"text": text[:12000]})

print("\n===== STUDYBUDDY SUMMARY =====\n")
print(summary)