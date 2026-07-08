from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("username", "email", "role", "prodi", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")
    search_fields = ("username", "email", "first_name", "last_name", "prodi")

    # Add the custom fields to the default admin layout.
    fieldsets = BaseUserAdmin.fieldsets + (
        ("Career Event", {"fields": ("role", "prodi", "phone")}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("Career Event", {"fields": ("role", "prodi", "phone", "email")}),
    )
