from langchain_chroma import Chroma

from rag.embeddings import embeddings
from config.settings import settings


vectordb = Chroma(
    persist_directory=settings.CHROMA_PATH,
    embedding_function=embeddings
)


def add_documents(documents):

    vectordb.add_documents(documents)


def get_retriever():

    return vectordb.as_retriever(
        search_kwargs={
            "k": 5
        }
    )