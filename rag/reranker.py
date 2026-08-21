def rerank(query, docs):

    scored = []

    query_words = set(query.lower().split())

    for doc in docs:

        text_words = set(doc.page_content.lower().split())

        score = len(query_words.intersection(text_words))

        scored.append((score, doc))

    scored.sort(
        key=lambda x: x[0],
        reverse=True
    )

    return [doc for _, doc in scored]