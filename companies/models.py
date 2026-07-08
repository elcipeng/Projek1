from django.conf import settings
from django.db import models
from django.utils import timezone


class CompanyProfile(models.Model):
    """Profile data for a company (linked one-to-one to a 'perusahaan' user)."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="company_profile",
    )
    nama = models.CharField("Nama Perusahaan", max_length=200)
    deskripsi = models.TextField("Deskripsi", blank=True)
    logo = models.ImageField("Logo", upload_to="company_logos/", blank=True, null=True)
    website = models.URLField("Website", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Company Profile"
        verbose_name_plural = "Company Profiles"
        ordering = ["nama"]

    def __str__(self) -> str:
        return self.nama


class JobPosting(models.Model):
    """A job/internship opening published by a company."""

    class Category(models.TextChoices):
        FULLTIME = "fulltime", "Full Time"
        PARTTIME = "parttime", "Part Time"
        INTERNSHIP = "internship", "Internship"

    company = models.ForeignKey(
        CompanyProfile,
        on_delete=models.CASCADE,
        related_name="jobs",
        verbose_name="Perusahaan",
    )
    judul = models.CharField("Judul", max_length=200)
    deskripsi = models.TextField("Deskripsi")
    kategori = models.CharField(
        "Kategori",
        max_length=20,
        choices=Category.choices,
        default=Category.FULLTIME,
    )
    lokasi = models.CharField("Lokasi", max_length=150, blank=True)
    deadline = models.DateField("Deadline")
    is_active = models.BooleanField("Aktif", default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Job Posting"
        verbose_name_plural = "Job Postings"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.judul} — {self.company.nama}"

    @property
    def is_open(self) -> bool:
        """A job is open when active and the deadline has not passed."""
        return self.is_active and self.deadline >= timezone.localdate()
