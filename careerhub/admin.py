from django.contrib import admin

from .models import Application, ReferralCode


@admin.register(ReferralCode)
class ReferralCodeAdmin(admin.ModelAdmin):
    list_display = ("code", "label", "is_active", "max_uses", "used_count", "expires_at")
    list_filter = ("is_active",)
    search_fields = ("code", "label")
    list_editable = ("is_active",)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("mahasiswa", "job", "status", "created_at")
    list_filter = ("status", "job__kategori")
    search_fields = ("mahasiswa__username", "job__judul")
    list_editable = ("status",)
    autocomplete_fields = ("job",)
