
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


# Get relevant documents from the vector database
retriever = get_retriever(k=4)


# Prepare retrieved documents for the prompt
def format_docs(docs):
    formatted_docs = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        # Convert zero-based PDF page index to human-readable page
        if page is not None and str(page).isdigit():
            page = int(page) + 1
        else:
            page = "-"

        formatted_docs.append(
            f"[Source: {source}, Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# RAG prompt
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, a friendly AI study assistant.

        Answer the user's question ONLY using the provided context.

        Rules:
        1. Do not use outside knowledge or make up information.
        2. If the context does not contain the answer, say exactly:
           "I don't know from these notes."
        3. Give a clear and simple explanation.
        4. Mention the source file and page number for every answer.
        5. Do not invent source names or page numbers.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])


# Build the RAG chain
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


# Function to retrieve sources separately for the app
def get_sources(question):
    docs = retriever.invoke(question)

    sources = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")
        page = doc.metadata.get("page")

        if page is not None and str(page).isdigit():
            page = int(page) + 1
        else:
            page = "-"

        item = {
            "source": source,
            "page": page
        }

        if item not in sources:
            sources.append(item)

    return sources
