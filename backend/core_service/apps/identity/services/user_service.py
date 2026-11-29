
from django.db import transaction

from apps.identity.repositories import user_repository


@transaction.atomic
def create_user(data):

    return user_repository.create_user(data)


def get_all_users():

    return user_repository.get_all_users()


def get_user_by_id(user_id):

    return user_repository.get_user_by_id(user_id)
