from django.urls import path

from apps.organizations import views


urlpatterns = [
    path(
        "organizations/",
        views.organizations,
        name="organizations",
    ),

    path(
        "organizations/<uuid:organization_id>/",
        views.organization_detail,
        name="organization-detail",
    ),

    path(
        "departments/",
        views.departments,
        name="departments",
    ),
]