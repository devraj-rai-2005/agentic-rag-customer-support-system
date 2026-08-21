from rag.retriever import retrieve
from rag.reranker import rerank


def get_context(query):

    docs = retrieve(query)

    docs = rerank(query, docs)

    context = []

    citations = []

    for doc in docs:

        context.append(doc.page_content)

        citations.append(
            doc.metadata.get(
                "source_file",
                "unknown"
            )
        )

    return {
        "context": "\n".join(context),
        "citations": citations
    }