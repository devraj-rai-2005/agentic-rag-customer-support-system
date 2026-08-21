from rag.loader import load_documents
from rag.cleaner import clean_text
from rag.chunker import split_documents
from rag.vectordb import add_documents


def ingest(folder):

    documents = load_documents(folder)

    for doc in documents:
        doc.page_content = clean_text(
            doc.page_content
        )

    chunks = split_documents(documents)

    add_documents(chunks)

    print(
        f"Added {len(chunks)} chunks"
    )


if __name__ == "__main__":

    ingest("data/raw")