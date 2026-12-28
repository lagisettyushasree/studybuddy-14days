
from pathlib import Path
import warnings

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder):

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder}"
        )

    documents = []

    # Load PDF files
    for pdf_file in folder_path.glob("*.pdf"):

        if pdf_file.stat().st_size == 0:
            warnings.warn(
                f"Skipping empty PDF: {pdf_file.name}"
            )
            continue

        try:
            pdf_documents = PyPDFLoader(
                str(pdf_file)
            ).load()

            documents.extend(pdf_documents)

        except Exception as e:
            warnings.warn(
                f"Could not load {pdf_file.name}: {e}"
            )

    # Load TXT files
    for text_file in folder_path.glob("*.txt"):

        if text_file.stat().st_size == 0:
            warnings.warn(
                f"Skipping empty text file: {text_file.name}"
            )
            continue

        try:
            text_documents = TextLoader(
                str(text_file),
                encoding="utf-8"
            ).load()

            documents.extend(text_documents)

        except Exception as e:
            warnings.warn(
                f"Could not load {text_file.name}: {e}"
            )

    return documents
