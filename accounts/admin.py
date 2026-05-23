from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
# Register your models here.

@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        "id",
        "username",
        "email",
        "role",
        "phone",
        "is_staff",
    )

    list_filter = (
        "role",
        "is_staff",
        "is_superuser",
        "is_active",
        "is_vendor_approved",
    )

    search_fields = (
        "username",
        "email",
        "phone",
    )

    ordering = ("id",)

    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Info",
            {
                "fields": (
                    "role",
                    "phone",
                )
            },
        ),
    )