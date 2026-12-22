
import pytest
from app import retrieve_chunks


# TC01: Check whether retrieved results are not empty
def test_retrieval_not_empty():
    results = retrieve_chunks("Python functions")
    assert len(results) > 0


# TC02: Check whether retrieved content is relevant
def test_retrieval_relevant():
    results = retrieve_chunks("Python functions")
    assert any("function" in doc.lower() for doc in results)


# TC03: Check whether output is a list
def test_retrieval_returns_list():
    results = retrieve_chunks("Python functions")
    assert isinstance(results, list)


# TC04: Check whether maximum results are 3
def test_retrieval_limit():
    results = retrieve_chunks("Python functions")
    assert len(results) <= 3


# TC05: Check whether query returns Python-related content
def test_python_query():
    results = retrieve_chunks("Python programming")
    assert len(results) > 0


# TC06: Check whether retrieved chunks are strings
def test_retrieved_chunks_are_strings():
    results = retrieve_chunks("Python functions")
    assert all(isinstance(doc, str) for doc in results)


# TC07: Check whether retrieved chunks are not empty strings
def test_chunks_not_empty_strings():
    results = retrieve_chunks("Python functions")
    assert all(doc.strip() != "" for doc in results)


# TC08: Check whether the same query returns results
def test_same_query_retrieval():
    result1 = retrieve_chunks("Python functions")
    result2 = retrieve_chunks("Python functions")
    assert len(result1) == len(result2)


# TC09: Check whether each result contains meaningful content
def test_retrieved_content_length():
    results = retrieve_chunks("Python functions")
    assert all(len(doc.strip()) > 5 for doc in results)


# TC10: Check whether invalid input is handled
def test_invalid_query():
    with pytest.raises((ValueError, TypeError)):
        retrieve_chunks(None)


from app import retrieve_chunks


# TC11: Intentionally failed - Expecting 10 results
def test_retrieval_expected_10_chunks():
    results = retrieve_chunks("Python functions")

    # Actual maximum results = 3
    assert len(results) == 10


