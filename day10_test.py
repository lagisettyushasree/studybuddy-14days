
from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_retriever

# --------------------------------
# 1. LOAD DOCUMENTS
# --------------------------------

docs = load_all("data")

print("Original documents:", len(docs))

# --------------------------------
# 2. BUILD CHROMA INDEX
# --------------------------------

store = build_index(docs)

print("\nChroma index is ready!")

print(
    "Total indexed chunks:",
    len(store.get()["ids"])
)

# --------------------------------
# 3. FIVE SEARCH QUESTIONS
# --------------------------------

questions = [
    "What is Python and where is it used?",
    "What are the different data types in Python?",
    "How do functions help in Python programming?",
    "What is an SQL join?",
    "How does an inner join work?"
]

# --------------------------------
# 4. SEMANTIC SEARCH
# --------------------------------

print("\n========== SEMANTIC SEARCH ==========")

for question in questions:

    print("\nQuestion:", question)

    results = store.similarity_search(
        question,
        k=3
    )

    for number, doc in enumerate(results, start=1):

        source = doc.metadata.get(
            "source",
            "Unknown source"
        )

        page = doc.metadata.get(
            "page",
            "N/A"
        )

        print(f"\nResult {number}")
        print("Source:", source)
        print("Page:", page)
        print("Content:", doc.page_content[:200])


from studybuddy.kb import get_retriever

# --------------------------------
# 5. COMPARE K=2 AND K=6
# --------------------------------

question = "How do functions work in Python?"

print("\n========== K = 2 ==========")

retriever_2 = get_retriever(
    store,
    k=2,
    search_type="similarity"
)

results_2 = retriever_2.invoke(question)

for i, doc in enumerate(results_2, start=1):

    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:200])

print("\n========== K = 6 ==========")

retriever_6 = get_retriever(
    store,
    k=6,
    search_type="similarity"
)

results_6 = retriever_6.invoke(question)

for i, doc in enumerate(results_6, start=1):

    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:200])


# --------------------------------
# 6. NORMAL SEARCH VS MMR
# --------------------------------

question = "Explain Python functions and their uses."

# Normal similarity search
normal_retriever = get_retriever(
    store,
    k=4,
    search_type="similarity"
)

normal_results = normal_retriever.invoke(question)

print("\n========== NORMAL SEARCH ==========")

for i, doc in enumerate(normal_results, start=1):

    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:200])

# MMR search
mmr_retriever = get_retriever(
    store,
    k=4,
    search_type="mmr"
)

mmr_results = mmr_retriever.invoke(question)

print("\n========== MMR SEARCH ==========")

for i, doc in enumerate(mmr_results, start=1):

    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source"))
    print("Content:", doc.page_content[:200])