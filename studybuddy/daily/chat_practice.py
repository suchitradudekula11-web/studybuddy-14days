
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly study helper for beginners."
    )
]

while True:
    text = input("You: ")

    if text.lower().strip() in {"quit", "exit"}:
        break

    history.append(HumanMessage(content=text))

    reply = llm.invoke(history)

    history.append(reply)

    history = [history[0]] + history[-10:]

    print("StudyBuddy:", reply.content)
