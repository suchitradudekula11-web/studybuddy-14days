
import streamlit as st

from studybuddy.rag import rag_chain, get_sources
from studybuddy.chat import chat
from studybuddy.chains import make_flashcards, summarise_chain
from studybuddy.llm import get_llm
from studybuddy.loaders import load_all


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)


# --------------------------------------------------
# INITIALIZE SESSION STATE
# --------------------------------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "explanation" not in st.session_state:
    st.session_state.explanation = ""

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None


# --------------------------------------------------
# APPLICATION HEADING
# --------------------------------------------------

st.title("📚 StudyBuddy")
st.subheader("Your Friendly AI Study Assistant")
st.write("Learn anything with your personal AI study helper!")


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📖 Study Modes")

mode = st.sidebar.radio(
    "Choose a mode",
    [
        "Chat",
        "Explain",
        "Flashcards",
        "Ask my notes",
        "Summarise my notes"
    ]
)


# --------------------------------------------------
# CHAT MODE
# --------------------------------------------------

if mode == "Chat":

    st.header("💬 AI Chat")
    st.write("Ask me anything you are studying!")

    for message in st.session_state.chat_history:

        if message.type == "human":
            with st.chat_message("user"):
                st.write(message.content)

        elif message.type == "ai":
            with st.chat_message("assistant"):
                st.write(message.content)

    user_input = st.chat_input(
        "Ask me anything you are studying..."
    )

    if user_input:

        with st.chat_message("user"):
            st.write(user_input)

        try:
            with st.chat_message("assistant"):

                with st.spinner("StudyBuddy is thinking..."):

                    reply, updated_history = chat(
                        st.session_state.chat_history,
                        user_input
                    )

                    st.session_state.chat_history = updated_history

                    st.write(reply)

        except Exception as e:
            st.error(f"Chat error: {e}")


# --------------------------------------------------
# EXPLAIN MODE
# --------------------------------------------------

elif mode == "Explain":

    st.header("📖 Explain a Topic")

    topic = st.sidebar.text_input(
        "Enter your study topic:"
    )

    if st.sidebar.button(
        "Explain",
        use_container_width=True
    ):

        if topic.strip():

            try:
                with st.spinner("Preparing your explanation..."):

                    llm = get_llm()

                    prompt = f"""
                    You are StudyBuddy, a friendly study helper.

                    Explain the following topic:
                    {topic}

                    Use simple beginner-friendly language.

                    Include:
                    1. Definition
                    2. Important points
                    3. A simple example
                    4. A question to check understanding.
                    """

                    result = llm.invoke(prompt)

                    st.session_state.explanation = result.content

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.sidebar.warning("Please enter a topic.")

    if st.session_state.explanation:
        st.markdown(st.session_state.explanation)

    else:
        st.info(
            "Enter a topic in the sidebar and click Explain."
        )


# --------------------------------------------------
# FLASHCARDS MODE
# --------------------------------------------------

elif mode == "Flashcards":

    st.header("🧠 AI Flashcards")

    topic = st.sidebar.text_input(
        "Enter your study topic:"
    )

    if st.sidebar.button(
        "Generate Flashcards",
        use_container_width=True
    ):

        if topic.strip():

            try:
                with st.spinner("Generating five flashcards..."):

                    st.session_state.flashcards = (
                        make_flashcards(topic)
                    )

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.sidebar.warning("Please enter a topic.")

    if st.session_state.flashcards:

        st.success("Your five flashcards are ready!")

        for index, card in enumerate(
            st.session_state.flashcards.cards,
            start=1
        ):

            with st.expander(f"Flashcard {index}"):

                st.write("**Question:**")
                st.write(card.question)

                st.write("**Answer:**")
                st.write(card.answer)

    else:
        st.info(
            "Enter a topic in the sidebar and click Generate Flashcards."
        )


# --------------------------------------------------
# ASK MY NOTES - RAG MODE
# --------------------------------------------------

elif mode == "Ask my notes":

    st.header("🔍 Ask My Notes")

    st.write(
        "Ask questions about your uploaded study materials. "
        "StudyBuddy will search your notes and answer using "
        "the retrieved information."
    )

    question = st.text_input(
        "Enter your question:",
        key="rag_question"
    )

    if st.button(
        "Get Answer",
        use_container_width=True,
        key="rag_button"
    ):

        if question.strip():

            try:
                with st.spinner("Searching your notes..."):

                    answer = rag_chain.invoke(question)

                    sources = get_sources(question)

                st.subheader("🤖 StudyBuddy Answer")

                st.markdown(answer)

                with st.expander("📄 View Sources"):

                    if sources:

                        for source in sources:

                            st.write(
                                f"**File:** {source['source']}"
                            )

                            st.write(
                                f"**Page:** {source['page']}"
                            )

                            st.divider()

                    else:
                        st.info("No sources retrieved.")

            except Exception as e:
                st.error(f"RAG error: {e}")

        else:
            st.warning("Please enter a question.")


# --------------------------------------------------
# SUMMARISE MY NOTES MODE
# --------------------------------------------------

elif mode == "Summarise my notes":

    st.header("📚 Summarise My Notes")

    st.write(
        "Generate a simple summary from your uploaded PDF and text files."
    )

    if st.button(
        "Summarise my notes",
        use_container_width=True
    ):

        try:
            with st.spinner("Generating your summary..."):

                docs = load_all("data")

                if not docs:

                    st.warning(
                        "No PDF or text files found."
                    )

                else:

                    text = "\n\n".join(
                        doc.page_content for doc in docs
                    )

                    chain = summarise_chain()

                    summary = chain.invoke(
                        {"text": text[:12000]}
                    )

                    st.success(
                        "Summary generated successfully!"
                    )

                    st.markdown(summary)

        except Exception as e:
            st.error(f"Error: {e}")
