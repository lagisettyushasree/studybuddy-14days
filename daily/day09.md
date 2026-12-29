
# Day 9 – Split Text and Turn It Into Embeddings

## 1. Introduction

Today I learned how to split documents into smaller chunks
and convert text into numerical embeddings using Hugging Face.

## 2. Concepts Learned

- Document chunking
- RecursiveCharacterTextSplitter
- Chunk size and overlap
- Text embeddings
- Cosine similarity
- Semantic similarity

## 3. Chunking Experiment

Tested three chunk sizes:

| Chunk Size | Overlap | Number of Chunks |
|---|---|---|
| 300 | 200 | [Enter actual result] |
| 1000 | 200 | [Enter actual result] |
| 2000 | 200 | [Enter actual result] |

### Observation

[Write which chunk size gave a suitable balance
between the number of chunks and sentence preservation.]

## 4. Embedding Experiment

Model used:
sentence-transformers/all-MiniLM-L6-v2

Total sentences: 6

Embedding dimensions: 384

Total unique similarity comparisons: 15

### Observation

[Write which related SQL sentences had higher
similarity and mention one surprising pair.]

## 5. Project Implementation

Created studybuddy/kb.py.

Functions implemented:

- split_docs(docs)
- get_embeddings()

## 6. Learning Outcome

I learned how to split documents, preserve document
metadata, generate text embeddings and compare
sentence meaning using cosine similarity.

## 7. Tools Used

- Python
- LangChain
- Hugging Face
- NumPy
- Sentence Transformers
