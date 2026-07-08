from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone

from companies.models import JobPosting

pdf_only = FileExtensionValidator(allowed_extensions=["pdf"])


class ReferralCode(models.Model):
    """Gate code for the Career Hub. A visitor must enter a valid code
    (active, not expired, uses remaining) before they can see job listings."""

    code = models.CharField("Kode", max_length=40, unique=True)
    label = models.CharField("Keterangan", max_length=120, blank=True)
    is_active = models.BooleanField("Aktif", default=True)
    # 0 = unlimited uses.
    max_uses = models.PositiveIntegerField("Maks. penggunaan", default=0)
    used_count = models.PositiveIntegerField("Sudah dipakai", default=0)
    expires_at = models.DateField("Kadaluarsa", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Referral Code"
        verbose_name_plural = "Referral Codes"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return self.code

    @property
    def is_valid(self) -> bool:
        if not self.is_active:
            return False
        if self.expires_at and self.expires_at < timezone.localdate():
            return False
        if self.max_uses and self.used_count >= self.max_uses:
            return False
        return True


class Application(models.Model):
    """A student's application to a specific job, with PDF documents."""

    class Status(models.TextChoices):
        PENDING = "pending", "Menunggu"
        REVIEWED = "reviewed", "Direview"
        ACCEPTED = "accepted", "Diterima"
        REJECTED = "rejected", "Ditolak"

    mahasiswa = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name="Mahasiswa",
    )
    job = models.ForeignKey(
        JobPosting,
        on_delete=models.CASCADE,
        related_name="applications",
        verbose_name="Lowongan",
    )
    cv = models.FileField("CV (PDF)", upload_to="applications/cv/", validators=[pdf_only])
    motivation_letter = models.FileField(
        "Motivation Letter (PDF)",
        upload_to="applications/motivation/",
        validators=[pdf_only],
    )
    status = models.CharField(
        "Status", max_length=20, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Application"
        verbose_name_plural = "Applications"
        ordering = ["-created_at"]
        # A student can only apply once per job.
        constraints = [
            models.UniqueConstraint(
                fields=["mahasiswa", "job"], name="unique_application_per_job"
            )
        ]

    def __str__(self) -> str:
        return f"{self.mahasiswa.username} → {self.job.judul}"
