from rag.vectordb import get_retriever


retriever = get_retriever()


def retrieve(query: str):

    docs = retriever.invoke(query)

    return docs