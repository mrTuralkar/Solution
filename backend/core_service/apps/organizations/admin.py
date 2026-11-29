from django.contrib import admin

from apps.organizations.models import (
    Organization,
    Department,
    Membership,
)


admin.site.register(Organization)

admin.site.register(Department)

admin.site.register(Membership)