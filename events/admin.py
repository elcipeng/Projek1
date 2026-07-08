from django.contrib import admin

from .models import EventRegistration


@admin.register(EventRegistration)
class EventRegistrationAdmin(admin.ModelAdmin):
    list_display = ("nama", "email", "prodi", "status", "created_at")
    list_filter = ("status", "prodi")
    search_fields = ("nama", "email")
    list_editable = ("status",)
