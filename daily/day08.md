
# Day 08 – Load Documents and Summarise Them

## 1. Introduction

Today, I learned how to load documents using LangChain and
generate summaries using LLMs.

## 2. Concepts Learned

- LangChain Document objects
- page_content and metadata
- PDF document loading
- Text file loading
- Web page loading
- Stuff summarisation
- Map-Reduce summarisation
- Context window limitations

## 3. Document Loaders

Used the following loaders:

- PyPDFLoader for PDF files
- TextLoader for text files
- WebBaseLoader for web pages

Created studybuddy/loaders.py with load_all(folder)
to load PDF and TXT files from the data folder.

## 4. Document Metadata

Loaded documents and inspected their metadata,
including source and page information.

PDF documents loaded: [Enter actual number]

Web documents loaded: [Enter actual number]

Text documents loaded: [Enter actual number]

## 5. Stuff Summarisation

Used the Stuff method to summarise a web page.

Observation:
[Write your actual observation.]

## 6. Map-Reduce Summarisation

Used Map-Reduce to summarise a PDF.

First, individual pages were summarised.
Then, the page summaries were combined into a final summary.

Observation:
[Write your actual observation.]

## 7. Comparison

Stuff method:

- Faster for short documents.
- Sends the text together in one prompt.

Map-Reduce method:

- Suitable for longer documents.
- Summarises smaller parts before combining them.
- Requires more LLM calls.

Which summary was more complete?
[Write your observation.]

Which method was faster?
[Write your observation.]

## 8. StudyBuddy Integration

Added summarise_chain to studybuddy/chains.py.

Integrated the document loader and summarisation
functionality into the Streamlit application.

Added a Summarise my notes button.

## 9. Learning Outcome

Learned how to load PDF and text documents,
inspect metadata and summarise documents using
Stuff and Map-Reduce workflows.

Upgraded StudyBuddy to summarise my own study notes.
