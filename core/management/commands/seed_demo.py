from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from accounts.models import User
from careerhub.models import ReferralCode
from companies.models import CompanyProfile, JobPosting


class Command(BaseCommand):
    help = "Seed demo data: admin, company + jobs, student, and a referral code."

    def handle(self, *args, **options):
        # --- Admin / superuser ---
        admin, created = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@fcw.test", "role": User.Role.ADMIN},
        )
        if created:
            admin.is_staff = True
            admin.is_superuser = True
            admin.set_password("admin12345")
            admin.save()
            self.stdout.write(self.style.SUCCESS("Admin dibuat: admin / admin12345"))

        # --- Company user + profile ---
        company_user, created = User.objects.get_or_create(
            username="perusahaan",
            defaults={"email": "hrd@onesh.test", "role": User.Role.PERUSAHAAN},
        )
        if created:
            company_user.set_password("company12345")
            company_user.save()
            self.stdout.write(self.style.SUCCESS("Perusahaan dibuat: perusahaan / company12345"))

        company, _ = CompanyProfile.objects.get_or_create(
            user=company_user,
            defaults={
                "nama": "OneShildt Financial Planning",
                "deskripsi": "Perusahaan perencanaan keuangan independen pertama di Indonesia.",
                "website": "https://example.com",
            },
        )

        # --- Sample jobs ---
        today = timezone.localdate()
        jobs = [
            {
                "judul": "Tax Consultant Intern",
                "kategori": JobPosting.Category.INTERNSHIP,
                "lokasi": "Jakarta Selatan",
                "deskripsi": "Membantu tim konsultan dalam penyusunan laporan pajak klien.\n\nKualifikasi:\n- Mahasiswa Administrasi Fiskal / Akuntansi\n- Teliti dan komunikatif",
            },
            {
                "judul": "Junior Financial Planner",
                "kategori": JobPosting.Category.FULLTIME,
                "lokasi": "Jakarta",
                "deskripsi": "Posisi full-time untuk fresh graduate yang tertarik di dunia perencanaan keuangan.",
            },
            {
                "judul": "Content Writer (Tax & Finance)",
                "kategori": JobPosting.Category.PARTTIME,
                "lokasi": "Remote",
                "deskripsi": "Menulis artikel edukasi seputar pajak dan keuangan untuk blog perusahaan.",
            },
        ]
        for data in jobs:
            JobPosting.objects.get_or_create(
                company=company,
                judul=data["judul"],
                defaults={
                    "deskripsi": data["deskripsi"],
                    "kategori": data["kategori"],
                    "lokasi": data["lokasi"],
                    "deadline": today + timedelta(days=30),
                    "is_active": True,
                },
            )

        # --- Student demo account ---
        mhs, created = User.objects.get_or_create(
            username="mahasiswa",
            defaults={
                "email": "mhs@ui.test",
                "role": User.Role.MAHASISWA,
                "prodi": "Administrasi Fiskal",
            },
        )
        if created:
            mhs.set_password("mahasiswa12345")
            mhs.save()
            self.stdout.write(self.style.SUCCESS("Mahasiswa dibuat: mahasiswa / mahasiswa12345"))

        # --- Referral code ---
        ReferralCode.objects.get_or_create(
            code="FCW2025",
            defaults={"label": "Kode akses umum Career Hub", "is_active": True},
        )
        self.stdout.write(self.style.SUCCESS("Referral code siap: FCW2025"))

        self.stdout.write(self.style.SUCCESS("\nSeed selesai."))
