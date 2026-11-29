
import pytest

from fastapi.testclient import TestClient

from solution.main import app
from solution.services.document_service import documents


@pytest.fixture(autouse=True)
def clear_documents():
    documents.clear()
    yield
    documents.clear()


def test_health_check():

    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_document():

    payload = {
        "title": "Employee Handbook",
        "description": "Internal HR document",
    }

    with TestClient(app) as client:
        response = client.post(
            "/api/v1/documents",
            json=payload,
        )

    assert response.status_code == 201
    assert response.json()["title"] == "Employee Handbook"
    assert response.json()["status"] == "draft"
    assert "id" in response.json()


def test_get_all_documents():

    with TestClient(app) as client:
        client.post(
            "/api/v1/documents",
            json={"title": "IT Support Guide"},
        )

        response = client.get("/api/v1/documents")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_document_by_id():

    with TestClient(app) as client:
        create_response = client.post(
            "/api/v1/documents",
            json={"title": "Leave Policy"},
        )

        document_id = create_response.json()["id"]

        response = client.get(
            f"/api/v1/documents/{document_id}"
        )

    assert response.status_code == 200
    assert response.json()["id"] == document_id


def test_invalid_document_title():

    with TestClient(app) as client:
        response = client.post(
            "/api/v1/documents",
            json={"title": "AI"},
        )

    assert response.status_code == 422


def test_document_not_found():

    with TestClient(app) as client:
        response = client.get(
            "/api/v1/documents/"
            "00000000-0000-0000-0000-000000000001"
        )

    assert response.status_code == 404
