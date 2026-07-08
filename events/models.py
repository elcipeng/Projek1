from django.db import models


class EventRegistration(models.Model):
    """Public registration for the main event (with payment proof upload)."""

    class Status(models.TextChoices):
        PENDING = "pending", "Menunggu Verifikasi"
        VERIFIED = "verified", "Terverifikasi"
        REJECTED = "rejected", "Ditolak"

    nama = models.CharField("Nama Lengkap", max_length=150)
    email = models.EmailField("Email")
    prodi = models.CharField("Program Studi", max_length=120)
    bukti_pembayaran = models.ImageField(
        "Bukti Pembayaran", upload_to="payment_proofs/"
    )
    status = models.CharField(
        "Status", max_length=20, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Event Registration"
        verbose_name_plural = "Event Registrations"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.nama} ({self.email})"
