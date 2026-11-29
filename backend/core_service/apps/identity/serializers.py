
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers
from rest_framework.validators import UniqueValidator


User = get_user_model()


class UserCreateSerializer(serializers.Serializer):

    username = serializers.CharField(
        max_length=150,
        validators=[
            User._meta.get_field("username").validators[0],
            UniqueValidator(queryset=User.objects.all()),
        ],
    )

    email = serializers.EmailField(
        validators=[
            UniqueValidator(queryset=User.objects.all())
        ]
    )

    first_name = serializers.CharField(
        max_length=150,
        required=False,
        default="",
        allow_blank=True,
    )

    last_name = serializers.CharField(
        max_length=150,
        required=False,
        default="",
        allow_blank=True,
    )

    password = serializers.CharField(
        write_only=True,
        trim_whitespace=False,
        max_length=128,
    )

    def validate(self, attrs):

        user = User(
            username=attrs["username"],
            email=attrs["email"],
            first_name=attrs.get("first_name", ""),
            last_name=attrs.get("last_name", ""),
        )

        validate_password(
            attrs["password"],
            user=user,
        )

        return attrs


class UserResponseSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "is_active",
            "date_joined",
        ]

        read_only_fields = fields
