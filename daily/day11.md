
# Day 11 – Build a RAG Chatbot With Sources

## 1. Introduction

Today I implemented Retrieval-Augmented Generation (RAG)
in my StudyBuddy project.

The chatbot retrieves relevant passages from my own
documents and generates answers using the retrieved context.

## 2. Concepts Learned

- Closed-book vs Open-book LLMs
- Retrieval-Augmented Generation
- Retrieval
- Context augmentation
- Grounded generation
- Source attribution
- Handling questions outside the available documents

## 3. RAG Implementation

Created:

studybuddy/rag.py

Implemented:

- Retriever using ChromaDB
- RAG prompt
- Document formatting
- RAG chain
- Source retrieval

## 4. Five Answerable Questions

| Question | Correct answer? | Source |
|---|---|---|
| What is Python? | [Yes/No] | [Actual file/page] |
| What are Python data types? | [Yes/No] | [Actual file/page] |
| What are functions in Python? | [Yes/No] | [Actual file/page] |
| What are loops in Python? | [Yes/No] | [Actual file/page] |
| What is exception handling? | [Yes/No] | [Actual file/page] |

## 5. Two Unanswerable Questions

1. Who invented the telephone?
   - Expected: I don't know from these notes.
   - Actual result: [Enter result]

2. What is the population of Japan?
   - Expected: I don't know from these notes.
   - Actual result: [Enter result]

## 6. Streamlit Integration

Added an Ask my notes mode.

Features:
- Ask questions about PDF and TXT notes.
- Retrieve relevant document passages.
- Generate answers using RAG.
- Display source filename and page.
- View retrieved passages in an expander.

## 7. Learning Outcome

I learned how to combine document retrieval,
embeddings, vector databases and language models
to build a source-grounded chatbot.

## 8. Project Version

StudyBuddy v0.2

## 9. Tools Used

- Python
- LangChain
- ChromaDB
- Hugging Face
- Streamlit
- Groq