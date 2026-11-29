
from django.db import transaction

from apps.organizations.repositories import (
    organization_repository,
)


@transaction.atomic
def create_organization(data):

    return organization_repository.create_organization(
        data
    )


def get_all_organizations():

    return organization_repository.get_all_organizations()


def get_organization_by_id(organization_id):

    return organization_repository.get_organization_by_id(
        organization_id
    )


@transaction.atomic
def create_department(data):

    return organization_repository.create_department(
        data
    )


def get_all_departments():

    return organization_repository.get_all_departments()
