
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm


# StudyBuddy system persona
SYSTEM_PROMPT = """
You are StudyBuddy, a friendly study helper for beginners.

Your responsibilities:
1. Explain concepts in simple language.
2. Encourage and motivate learners.
3. Provide examples when explaining topics.
4. Be patient and supportive.
5. Ask a check-your-understanding question
   at the end of explanations.
6. Avoid unnecessarily complicated answers.
"""

# Maximum number of conversation messages
MAX_HISTORY_MESSAGES = 4

# Initialize language model
llm = get_llm()


def trim_history(history):
    """Keep system message and last four conversation messages."""

    system_message = history[0]

    conversation_messages = history[1:]

    return [system_message] + conversation_messages[-MAX_HISTORY_MESSAGES:]


def chat(history, user_text):
    """Generate a reply and return updated conversation history."""

    # Initialize history if empty
    if not history:
        history = [SystemMessage(content=SYSTEM_PROMPT)]

    # Add user message
    history.append(HumanMessage(content=user_text))

    # Trim old messages
    history = trim_history(history)

    # Get response from LLM
    reply = llm.invoke(history)

    # Add AI response
    history.append(reply)

    # Trim history again
    history = trim_history(history)

    return reply.content, history


# Run chatbot directly from terminal
if __name__ == "__main__":

    history = [SystemMessage(content=SYSTEM_PROMPT)]

    print("\nWelcome to StudyBuddy!")
    print("Your friendly AI study assistant.")
    print("Type 'exit' to stop.\n")

    while True:
        user_text = input("You: ")

        if user_text.lower().strip() in {"exit", "quit"}:
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        if not user_text.strip():
            continue

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)
        print()
