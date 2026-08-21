from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_documents(folder_path: str):

    documents = []

    pdf_files = Path(folder_path).glob("*.pdf")

    for pdf in pdf_files:

        loader = PyPDFLoader(str(pdf))

        docs = loader.load()

        for doc in docs:
            doc.metadata["source_file"] = pdf.name

        documents.extend(docs)

    return documents