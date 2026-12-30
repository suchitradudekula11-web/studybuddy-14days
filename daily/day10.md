
# Day 10 - Vector Stores & Semantic Search

## What I Learned

- Learned about vector stores and vector databases.
- Stored document chunks and embeddings using Chroma.
- Implemented semantic search.
- Learned persistent storage using Chroma.
- Implemented LangChain retrievers.
- Compared k=2 and k=6.
- Compared Similarity Search and MMR.

## Technologies Used

- Python
- LangChain
- ChromaDB
- HuggingFace Embeddings

## Semantic Search Questions

1. What is Python and why is it used?
   - Source: python_notes.pdf / python_basics.txt
   - Correct: [Yes/No]

2. How are variables used to store data?
   - Source: [Actual source]
   - Correct: [Yes/No]

3. What data types does Python support?
   - Source: [Actual source]
   - Correct: [Yes/No]

4. How do loops work in Python?
   - Source: [Actual source]
   - Correct: [Yes/No]

5. What are conditional statements in Python?
   - Source: [Actual source]
   - Correct: [Yes/No]

## Comparison

### k=2
Returned up to two relevant chunks.

### k=6
Returned only two chunks because the database currently contains two chunks.

### Similarity Search
Retrieved the closest matching chunks.

### MMR Search
Retrieved relevant and diverse chunks.

## Conclusion

Successfully created a persistent Chroma vector store
and implemented semantic search for StudyBuddy AI.
