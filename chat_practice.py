
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

# Initialize the LLM
llm = get_llm()

# Create conversation history
history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly study helper for beginners."
    )
]

# Start terminal chat
while True:

    text = input("You: ")

    # Exit condition
    if text.lower().strip() in {"quit", "exit"}:
        print("StudyBuddy: Happy learning! Goodbye!")
        break

    # Ignore empty messages
    if not text.strip():
        continue

    # Add user message to history
    history.append(HumanMessage(content=text))

    # Send conversation history to LLM
    reply = llm.invoke(history)

    # Add AI response to history
    history.append(reply)

    # Keep system message + last 4 messages
    history = [history[0]] + history[-4:]

    # Display AI response
    print("StudyBuddy:", reply.content)
