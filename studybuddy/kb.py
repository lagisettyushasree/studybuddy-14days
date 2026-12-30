

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# --------------------------------
# 1. SPLIT DOCUMENTS INTO CHUNKS
# --------------------------------

def split_docs(docs):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks

# --------------------------------
# 2. LOAD EMBEDDING MODEL
# --------------------------------

def get_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings

# --------------------------------
# 3. BUILD VECTOR DATABASE
# --------------------------------

def build_index(
    docs,
    persist_directory="./chroma_db"
):

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    # Check whether the database already contains documents
    existing_ids = store.get(limit=1)["ids"]

    if not existing_ids:

        if not docs:
            raise ValueError(
                "No documents available to index."
            )

        # Split documents into smaller chunks
        chunks = split_docs(docs)

        if not chunks:
            raise ValueError(
                "No document chunks were generated."
            )

        # Add chunks and generate their embeddings
        store.add_documents(chunks)

        print("Documents successfully added to Chroma.")

    else:

        print("Existing Chroma index found.")
        print("Skipping document insertion to avoid duplicates.")

    return store

# --------------------------------
# 4. CREATE RETRIEVER
# --------------------------------

def get_retriever(
    store,
    k=4,
    search_type="similarity"
):

    if search_type not in ["similarity", "mmr"]:
        raise ValueError(
            "search_type must be similarity or mmr"
        )

    search_kwargs = {"k": k}

    if search_type == "mmr":
        search_kwargs["fetch_k"] = max(k * 3, 10)

    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs=search_kwargs
    )

    return retriever