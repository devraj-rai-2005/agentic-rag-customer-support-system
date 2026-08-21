from rag.query_engine import (
    get_context
)


def test_retrieval():

    result = get_context(
        "refund"
    )

    assert result is not None