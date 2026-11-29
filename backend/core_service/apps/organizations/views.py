
from django.db import IntegrityError

from rest_framework import status
from rest_framework.decorators import (
    api_view,
    permission_classes,
)
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response

from apps.organizations.serializers import (
    OrganizationSerializer,
    DepartmentSerializer,
)

from apps.organizations.services import (
    organization_service,
)


@api_view(["GET", "POST"])
@permission_classes([IsAdminUser])
def organizations(request):

    if request.method == "GET":

        organizations_list = (
            organization_service.get_all_organizations()
        )

        serializer = OrganizationSerializer(
            organizations_list,
            many=True,
        )

        return Response(serializer.data)

    serializer = OrganizationSerializer(
        data=request.data
    )

    serializer.is_valid(raise_exception=True)

    try:
        organization = (
            organization_service.create_organization(
                serializer.validated_data
            )
        )

    except IntegrityError:
        return Response(
            {"detail": "Organization database conflict"},
            status=status.HTTP_409_CONFLICT,
        )

    return Response(
        OrganizationSerializer(organization).data,
        status=status.HTTP_201_CREATED,
    )


@api_view(["GET"])
@permission_classes([IsAdminUser])
def organization_detail(request, organization_id):

    organization = (
        organization_service.get_organization_by_id(
            organization_id
        )
    )

    if organization is None:
        return Response(
            {"detail": "Organization not found"},
            status=status.HTTP_404_NOT_FOUND,
        )

    return Response(
        OrganizationSerializer(organization).data
    )


@api_view(["GET", "POST"])
@permission_classes([IsAdminUser])
def departments(request):

    if request.method == "GET":

        departments_list = (
            organization_service.get_all_departments()
        )

        serializer = DepartmentSerializer(
            departments_list,
            many=True,
        )

        return Response(serializer.data)

    serializer = DepartmentSerializer(
        data=request.data
    )

    serializer.is_valid(raise_exception=True)

    try:
        department = organization_service.create_department(
            serializer.validated_data
        )

    except IntegrityError:
        return Response(
            {"detail": "Department database conflict"},
            status=status.HTTP_409_CONFLICT,
        )

    return Response(
        DepartmentSerializer(department).data,
        status=status.HTTP_201_CREATED,
    )
