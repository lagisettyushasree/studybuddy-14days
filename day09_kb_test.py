
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings


# Load documents
docs = load_all("data")

print("Original documents:", len(docs))


# Split documents
chunks = split_docs(docs)

print("Total chunks:", len(chunks))

if chunks:
    print("\nFirst chunk:")
    print(chunks[0].page_content)


# Generate embeddings
embeddings = get_embeddings()

texts = [
    chunk.page_content
    for chunk in chunks[:3]
]

if texts:

    vectors = embeddings.embed_documents(texts)

    print("\nEmbeddings generated:", len(vectors))

    print(
        "Vector dimensions:",
        len(vectors[0])
    )
