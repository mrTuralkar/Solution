
from django.conf import settings
from django.db import IntegrityError

from rest_framework import status
from rest_framework.authentication import BasicAuthentication, SessionAuthentication
from rest_framework.decorators import (
    api_view,
    authentication_classes,
    permission_classes,
)
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from apps.identity.serializers import (
    UserCreateSerializer,
    UserResponseSerializer,
)

from apps.identity.services import user_service


@api_view(["GET", "POST"])
@authentication_classes(
    [SessionAuthentication, BasicAuthentication] if settings.DEBUG else [SessionAuthentication]
)
@permission_classes([IsAdminUser])
def users(request):

    if request.method == "GET":

        users_list = user_service.get_all_users()

        serializer = UserResponseSerializer(
            users_list,
            many=True,
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )

    serializer = UserCreateSerializer(
        data=request.data
    )

    serializer.is_valid(raise_exception=True)

    try:
        user = user_service.create_user(
            serializer.validated_data
        )

    except IntegrityError:
        return Response(
            {
                "detail": "User could not be created due to a database conflict."
            },
            status=status.HTTP_409_CONFLICT,
        )

    response_serializer = UserResponseSerializer(user)

    return Response(
        response_serializer.data,
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
@permission_classes([IsAdminUser])
def user_detail(request, user_id):

    user = user_service.get_user_by_id(user_id)

    if user is None:
        return Response(
            {"detail": "User not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    serializer = UserResponseSerializer(user)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK,
    )
