
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all

# Chunk settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Vector database settings
COLLECTION_NAME = "studybuddy"
PERSIST_DIRECTORY = "./chroma_db"

def split_docs(docs):
    """Split documents into smaller chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    return splitter.split_documents(docs)

def get_embeddings():
    """Create the HuggingFace embedding model."""

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

def build_index():
    """Build Chroma index only when the database is empty."""

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    existing_ids = store.get(limit=1)["ids"]

    if not existing_ids:
        print("Building knowledge base...")

        docs = load_all("data")
        chunks = split_docs(docs)

        if chunks:
            store.add_documents(chunks)
            print(f"Added {len(chunks)} chunks to Chroma.")
        else:
            print("No document chunks found.")

    else:
        print("Knowledge base already exists.")
        print("Skipping document indexing.")

    return store

def get_retriever(k=4, search_type="similarity"):
    """Return a retriever for semantic search."""

    store = build_index()

    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )