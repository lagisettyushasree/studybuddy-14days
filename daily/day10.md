
# Day 10 – Vector Stores and Retrievers

## 1. Introduction

Today I learned how to store document chunks and embeddings
using ChromaDB and retrieve relevant information through
semantic search.

## 2. Concepts Learned

- Vector stores
- ChromaDB
- Semantic search
- Persistent vector databases
- Retrievers
- Top-k retrieval
- Maximal Marginal Relevance (MMR)

## 3. Project Implementation

Created and updated:

studybuddy/kb.py

Functions implemented:

- split_docs(docs)
- get_embeddings()
- build_index(docs)
- get_retriever(store, k, search_type)

## 4. Chroma Vector Database

Collection name: studybuddy

Persistence directory: ./chroma_db

Total indexed chunks: [Enter actual count]

## 5. Five Search Questions

| Question | Correct passage retrieved? |
|---|---|
| What is Python and where is it used? | [Yes/No] |
| What are Python data types? | [Yes/No] |
| How do functions help in Python? | [Yes/No] |
| What is an SQL join? | [Yes/No] |
| How does an inner join work? | [Yes/No] |

## 6. k Comparison

Tested k=2 and k=6.

Observation:

[Write which setting returned more useful context.]

## 7. Normal Search vs MMR

Normal similarity search retrieves the closest matching
chunks.

MMR retrieves relevant chunks while trying to reduce
repetition and increase diversity.

Observation:

[Write what you noticed in your actual results.]

## 8. Learning Outcome

I learned how to create a persistent vector database,
perform semantic search, retrieve relevant document
chunks and compare similarity search with MMR.

## 9. Tools Used

- Python
- LangChain
- ChromaDB
- Hugging Face
- Sentence Transformers