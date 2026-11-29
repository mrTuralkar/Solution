
from django.contrib.auth import get_user_model


User = get_user_model()


def create_user(data):

    return User.objects.create_user(
        username=data["username"],
        email=data["email"],
        password=data["password"],
        first_name=data.get("first_name", ""),
        last_name=data.get("last_name", ""),
    )


def get_all_users():

    return User.objects.all().order_by(
        "-date_joined"
    )


def get_user_by_id(user_id):

    return User.objects.filter(
        id=user_id
    ).first()
