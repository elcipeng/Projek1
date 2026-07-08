from django.contrib import admin

from .models import CompanyProfile, JobPosting


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ("nama", "user", "website", "created_at")
    search_fields = ("nama", "user__username")


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ("judul", "company", "kategori", "deadline", "is_active", "created_at")
    list_filter = ("kategori", "is_active")
    search_fields = ("judul", "company__nama")
    list_editable = ("is_active",)
    date_hierarchy = "deadline"
