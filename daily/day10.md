
# Day 10 - Vector Stores & Semantic Search

## What I Learned

- Understood vector stores and vector databases.
- Learned how Chroma stores document chunks and embeddings.
- Implemented semantic search using Chroma.
- Learned how to persist a vector database locally.
- Implemented retrievers using LangChain.
- Understood the difference between similarity search and MMR.
- Compared retrieval using k=2 and k=6.

## Implementation

- Vector Store: Chroma
- Embedding Model: all-MiniLM-L6-v2
- Chunk Size: 1000
- Chunk Overlap: 200
- Persistence Directory: chroma_db/

## Five Semantic Search Questions

1. Question: [Your actual question]
   - Source: [File name]
   - Page: [Page number]
   - Correct: Yes/No

2. Question: [Your actual question]
   - Source: [File name]
   - Page: [Page number]
   - Correct: Yes/No

3. Question: [Your actual question]
   - Source: [File name]
   - Page: [Page number]
   - Correct: Yes/No

4. Question: [Your actual question]
   - Source: [File name]
   - Page: [Page number]
   - Correct: Yes/No

5. Question: [Your actual question]
   - Source: [File name]
   - Page: [Page number]
   - Correct: Yes/No

## Comparison

### k=2
[Write your observation]

### k=6
[Write your observation]

### Similarity Search
[Write your observation]

### MMR Search
[Write your observation]

## Conclusion

Successfully built a persistent Chroma vector store
and implemented semantic search for StudyBuddy.

Learned how retrievers find relevant document chunks
based on meaning rather than exact keyword matching.