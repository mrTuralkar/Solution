
import pytest

from django.contrib.auth import get_user_model

from rest_framework.test import APIClient


User = get_user_model()


@pytest.fixture
def admin_client(db):

    admin = User.objects.create_superuser(
        username="testadmin",
        email="admin@example.com",
        password="AdminTestPassword123!",
    )

    client = APIClient()

    client.force_authenticate(user=admin)

    return client


@pytest.mark.django_db
def test_create_user(admin_client):

    response = admin_client.post(
        "/api/v1/users/",
        {
            "username": "testuser",
            "email": "testuser@example.com",
            "password": "StrongTestPassword123!",
        },
        format="json",
    )

    assert response.status_code == 201

    assert response.data["username"] == "testuser"

    assert "password" not in response.data

    user = User.objects.get(
        username="testuser"
    )

    assert user.check_password(
        "StrongTestPassword123!"
    )


@pytest.mark.django_db
def test_duplicate_username(admin_client):

    payload = {
        "username": "duplicateuser",
        "email": "duplicate@example.com",
        "password": "StrongTestPassword123!",
    }

    first_response = admin_client.post(
        "/api/v1/users/",
        payload,
        format="json",
    )

    assert first_response.status_code == 201

    second_response = admin_client.post(
        "/api/v1/users/",
        payload,
        format="json",
    )

    assert second_response.status_code == 400


@pytest.mark.django_db
def test_unauthenticated_user_access():

    client = APIClient()

    response = client.get("/api/v1/users/")

    assert response.status_code == 403


@pytest.mark.django_db
def test_non_admin_user_access():

    user = User.objects.create_user(
        username="employee",
        email="employee@example.com",
        password="EmployeePassword123!",
    )

    client = APIClient()

    client.force_authenticate(user=user)

    response = client.get("/api/v1/users/")

    assert response.status_code == 403
