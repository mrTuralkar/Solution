
import pytest

from django.contrib.auth import get_user_model

from rest_framework.test import APIClient

from apps.organizations.models import Organization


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
def test_create_organization(admin_client):

    response = admin_client.post(
        "/api/v1/organizations/",
        {
            "name": "Test Company",
            "slug": "test-company",
        },
        format="json",
    )

    assert response.status_code == 201

    assert response.data["name"] == "Test Company"


@pytest.mark.django_db
def test_create_department(admin_client):

    organization = Organization.objects.create(
        name="Test Company",
        slug="test-company",
    )

    response = admin_client.post(
        "/api/v1/departments/",
        {
            "organization": str(organization.id),
            "name": "IT",
        },
        format="json",
    )

    assert response.status_code == 201

    assert response.data["name"] == "IT"

    assert organization.departments.count() == 1
