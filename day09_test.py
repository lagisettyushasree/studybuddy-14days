
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all


# --------------------------------
# 1. LOAD DOCUMENTS
# --------------------------------

documents = load_all("data")

print("Total documents loaded:", len(documents))


# --------------------------------
# 2. TEST DIFFERENT CHUNK SIZES
# --------------------------------

chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    print("\n================================")
    print("CHUNK SIZE:", size)
    print("================================")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    print("Total chunks:", len(chunks))

    # Display the first three chunks
    for i, chunk in enumerate(chunks[:3], start=1):

        print(f"\nChunk {i}")
        print("Metadata:", chunk.metadata)
        print("Content:")
        print(chunk.page_content)

        print("Character count:", len(chunk.page_content))


import numpy as np
from itertools import combinations
from langchain_huggingface import HuggingFaceEmbeddings


# --------------------------------
# 3. DEFINE SIX SENTENCES
# --------------------------------

sentences = [
    "SQL joins combine records from multiple database tables.",
    "An inner join returns rows with matching values in both tables.",
    "A left join returns all rows from the left table and matching rows from the right table.",
    "Plants need sunlight and water to grow.",
    "Heavy rainfall can cause flooding in cities.",
    "Gardeners use compost to improve soil quality."
]


# --------------------------------
# 4. LOAD EMBEDDING MODEL
# --------------------------------

print("\nLoading Hugging Face embedding model...")

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")


# --------------------------------
# 5. CONVERT SENTENCES TO VECTORS
# --------------------------------

vectors = emb.embed_documents(sentences)

print("\nTotal embeddings generated:", len(vectors))

for i, vector in enumerate(vectors, start=1):
    print(f"Sentence {i}: Vector dimensions = {len(vector)}")


# --------------------------------
# 6. COSINE SIMILARITY FUNCTION
# --------------------------------

def cosine(x, y):

    x = np.array(x)
    y = np.array(y)

    return np.dot(x, y) / (
        np.linalg.norm(x) * np.linalg.norm(y)
    )


# --------------------------------
# 7. COMPARE EVERY UNIQUE PAIR
# --------------------------------

print("\n========== COSINE SIMILARITY SCORES ==========")

for i, j in combinations(range(len(sentences)), 2):

    score = cosine(vectors[i], vectors[j])

    print(f"\nSentence {i + 1} vs Sentence {j + 1}")
    print(f"Similarity: {score:.4f}")
    print("Sentence 1:", sentences[i])
    print("Sentence 2:", sentences[j])
