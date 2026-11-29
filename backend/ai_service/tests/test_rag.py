
from fastapi.testclient import TestClient

from solution.main import app

from solution.rag.retrieval.keyword_retriever import (
    tokenize,
    retrieve_documents,
)

from solution.rag.generation.context_builder import (
    build_context,
)

from solution.services import rag_service

def test_tokenize():

    result = tokenize(
        "How many annual leaves do I get?"
    )

    assert result == {"annual", "leaves"}

def test_retrieve_documents():

    results = retrieve_documents(
        question="How many annual leaves?",
        top_k=1,
    )

    assert len(results) == 1

    assert results[0]["id"] == "HR-001"

def test_no_relevant_documents():

    results = retrieve_documents(
        question="What is the capital of Japan?",
        top_k=3,
    )

    assert results == []

def test_context_builder():

    documents = [
        {
            "id": "HR-001",
            "title": "Annual Leave Policy",
            "content": "Employees receive 18 leaves.",
        }
    ]

    context = build_context(documents)

    assert "HR-001" in context

    assert "18 leaves" in context

def test_rag_endpoint(monkeypatch):

    def fake_generate_response(**kwargs):

        assert "18 annual leaves" in (
            kwargs["user_message"]
        )

        return {
            "provider": "gemini",
            "model": "test-model",
            "output": (
                "Employees receive 18 annual "
                "leaves [HR-001]."
            ),
        }

    monkeypatch.setattr(
        rag_service,
        "generate_response",
        fake_generate_response,
    )

    with TestClient(app) as client:

        response = client.post(
            "/api/v1/rag/query",
            json={
                "question": "How many annual leaves?",
                "provider": "gemini",
                "top_k": 1,
            },
        )

    assert response.status_code == 200

    data = response.json()

    assert "18 annual leaves" in data["answer"]

    assert (
        data["sources"][0]["document_id"]
        == "HR-001"
    )

def test_rag_without_context(monkeypatch):

    def unexpected_llm_call(**kwargs):

        raise AssertionError(
            "LLM should not be called"
        )

    monkeypatch.setattr(
        rag_service,
        "generate_response",
        unexpected_llm_call,
    )

    with TestClient(app) as client:

        response = client.post(
            "/api/v1/rag/query",
            json={
                "question": "What is the capital of Japan?"
            },
        )

    assert response.status_code == 200

    assert response.json()["sources"] == []

    assert response.json()["provider"] is None

def test_invalid_top_k():

    with TestClient(app) as client:

        response = client.post(
            "/api/v1/rag/query",
            json={
                "question": "Annual leave policy",
                "top_k": 100,
            },
        )

    assert response.status_code == 422