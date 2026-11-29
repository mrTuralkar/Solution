
from apps.organizations.models import (
    Organization,
    Department,
)


def create_organization(data):

    return Organization.objects.create(
        **data
    )


def get_all_organizations():

    return Organization.objects.all().order_by(
        "name"
    )


def get_organization_by_id(organization_id):

    return Organization.objects.filter(
        id=organization_id
    ).first()


def create_department(data):

    return Department.objects.create(
        **data
    )


def get_all_departments():

    return Department.objects.select_related(
        "organization"
    ).order_by("name")
