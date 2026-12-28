
from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# --------------------------------
# 1. LOAD PDF
# --------------------------------

print("\n===== PDF DOCUMENT =====")

pdf_loader = PyPDFLoader("data/python_notes.pdf")
pdf_docs = pdf_loader.load()

print("Number of PDF documents:", len(pdf_docs))

for doc in pdf_docs:
    print("Metadata:", doc.metadata)


# --------------------------------
# 2. LOAD WEB PAGE
# --------------------------------

print("\n===== WEB PAGE =====")

web_loader = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
)

web_docs = web_loader.load()

print("Number of web documents:", len(web_docs))

for doc in web_docs:
    print("Metadata:", doc.metadata)


# --------------------------------
# 3. LOAD TEXT FILE
# --------------------------------

print("\n===== TEXT DOCUMENT =====")

text_loader = TextLoader(
    "data/sql_notes.txt",
    encoding="utf-8"
)

text_docs = text_loader.load()

print("Number of text documents:", len(text_docs))

for doc in text_docs:
    print("Metadata:", doc.metadata)


# --------------------------------
# 4. CREATE SUMMARY CHAIN
# --------------------------------

prompt = ChatPromptTemplate.from_template(
    """
    Summarise the following content for a beginner
    in exactly five useful bullet points.

    Content:
    {text}
    """
)

summarise_chain = (
    prompt
    | get_llm()
    | StrOutputParser()
)


# --------------------------------
# 5. STUFF SUMMARISATION
# --------------------------------

print("\n===== STUFF SUMMARY OF WEB PAGE =====")

web_text = web_docs[0].page_content[:8000]

stuff_summary = summarise_chain.invoke({
    "text": web_text
})

print(stuff_summary)


# --------------------------------
# 6. MAP-REDUCE SUMMARISATION
# --------------------------------

print("\n===== MAP-REDUCE SUMMARY OF PDF =====")

# Map: summarise each PDF page
page_summaries = summarise_chain.batch(
    [
        {"text": doc.page_content}
        for doc in pdf_docs
    ]
)

# Reduce: combine page summaries
combined_summaries = "\n\n".join(page_summaries)

final_summary = summarise_chain.invoke({
    "text": combined_summaries
})

print(final_summary)


# --------------------------------
# 7. FINISH
# --------------------------------

print("\n===== DAY 8 TEST COMPLETED =====")
