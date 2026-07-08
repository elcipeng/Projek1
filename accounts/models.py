from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Custom user that extends Django's auth user with a role field.

    Three roles drive the app:
      - ADMIN      -> manages everything via the Django admin / admin dashboard
      - MAHASISWA  -> students who browse jobs and apply
      - PERUSAHAAN -> companies that post jobs and review applicants
    """

    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        MAHASISWA = "mahasiswa", "Mahasiswa"
        PERUSAHAAN = "perusahaan", "Perusahaan"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MAHASISWA,
    )
    # Optional profile bits used by the student dashboard / registration.
    prodi = models.CharField("Program Studi", max_length=120, blank=True)
    phone = models.CharField("No. HP", max_length=30, blank=True)

    @property
    def is_mahasiswa(self) -> bool:
        return self.role == self.Role.MAHASISWA

    @property
    def is_perusahaan(self) -> bool:
        return self.role == self.Role.PERUSAHAAN

    @property
    def is_admin_role(self) -> bool:
        return self.role == self.Role.ADMIN or self.is_superuser

    def __str__(self) -> str:
        return f"{self.username} ({self.get_role_display()})"
