
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever
from studybuddy.loaders import load_all

# --------------------------------
# 1. LOAD DOCUMENTS AND OPEN INDEX
# --------------------------------

docs = load_all("data")

store = build_index(docs)

# --------------------------------
# 2. CREATE RETRIEVER
# --------------------------------

retriever = get_retriever(
    store,
    k=4,
    search_type="similarity"
)

# --------------------------------
# 3. CREATE RAG PROMPT
# --------------------------------

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, an AI study assistant.

        Answer the user's question ONLY using the
        information provided in the context.

        Rules:
        1. Do not use outside knowledge.
        2. Do not invent facts or sources.
        3. If the answer is not available in the context,
           respond exactly:
           I don't know from these notes.
        4. Explain clearly and simply.
        5. Do not make unsupported claims.

        Context:
        {context}
        """
    ),
    ("human", "{question}")
])

# --------------------------------
# 4. FORMAT RETRIEVED DOCUMENTS
# --------------------------------

def format_docs(docs):

    formatted_documents = []

    for doc in docs:

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get(
            "page",
            "N/A"
        )

        formatted_documents.append(
            f"[Source: {source}, Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_documents)

# --------------------------------
# 5. BUILD RAG CHAIN
# --------------------------------

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)

# --------------------------------
# 6. GET SOURCES FOR A QUESTION
# --------------------------------

def get_sources(question):

    documents = retriever.invoke(question)

    sources = []

    for doc in documents:

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get(
            "page",
            "N/A"
        )

        source_info = {
            "source": source,
            "page": page,
            "content": doc.page_content
        }

        if not any(
            item["source"] == source
            and item["page"] == page
            for item in sources
        ):
            sources.append(source_info)

    return sources