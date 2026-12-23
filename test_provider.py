from studybuddy.llm import get_llm

llm = get_llm()

reply = llm.invoke(
    "Explain Generative AI in two simple lines."
)

print("StudyBuddy Response:")
print(reply.content)