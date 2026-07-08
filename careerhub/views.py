from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from companies.models import JobPosting

from .forms import ApplicationForm, ReferralForm
from .models import Application

# Session flag set once a valid referral code is entered.
ACCESS_KEY = "careerhub_access"


def _has_access(request) -> bool:
    return bool(request.session.get(ACCESS_KEY))


def gate(request):
    """Referral-code gate. Must pass before seeing any job listings."""
    if _has_access(request):
        return redirect("careerhub:job_list")

    if request.method == "POST":
        form = ReferralForm(request.POST)
        if form.is_valid():
            referral = form.referral
            # Count the use atomically and unlock the hub for this session.
            type(referral).objects.filter(pk=referral.pk).update(
                used_count=F("used_count") + 1
            )
            request.session[ACCESS_KEY] = True
            messages.success(request, "Kode valid! Selamat datang di Career Hub.")
            return redirect("careerhub:job_list")
    else:
        form = ReferralForm()
    return render(request, "careerhub/gate.html", {"form": form})


def job_list(request):
    if not _has_access(request):
        messages.info(request, "Masukkan referral code dulu untuk akses Career Hub.")
        return redirect("careerhub:gate")

    jobs = (
        JobPosting.objects.filter(is_active=True, deadline__gte=timezone.localdate())
        .select_related("company")
        .order_by("-created_at")
    )
    kategori = request.GET.get("kategori")
    if kategori in dict(JobPosting.Category.choices):
        jobs = jobs.filter(kategori=kategori)

    context = {
        "jobs": jobs,
        "categories": JobPosting.Category.choices,
        "active_kategori": kategori,
    }
    return render(request, "careerhub/job_list.html", context)


def job_detail(request, pk):
    if not _has_access(request):
        messages.info(request, "Masukkan referral code dulu untuk akses Career Hub.")
        return redirect("careerhub:gate")

    job = get_object_or_404(JobPosting.objects.select_related("company"), pk=pk)
    has_applied = (
        request.user.is_authenticated
        and Application.objects.filter(mahasiswa=request.user, job=job).exists()
    )
    return render(
        request,
        "careerhub/job_detail.html",
        {"job": job, "has_applied": has_applied},
    )


@login_required
def apply(request, pk):
    if not _has_access(request):
        return redirect("careerhub:gate")

    job = get_object_or_404(JobPosting, pk=pk)

    if not request.user.is_mahasiswa:
        messages.error(request, "Hanya akun mahasiswa yang dapat melamar.")
        return redirect("careerhub:job_detail", pk=pk)

    if Application.objects.filter(mahasiswa=request.user, job=job).exists():
        messages.info(request, "Kamu sudah melamar untuk lowongan ini.")
        return redirect("careerhub:job_detail", pk=pk)

    if request.method == "POST":
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.mahasiswa = request.user
            application.job = job
            application.save()
            messages.success(request, "Lamaran berhasil dikirim! Cek status di dashboard.")
            return redirect("accounts:dashboard")
    else:
        form = ApplicationForm()

    return render(request, "careerhub/apply.html", {"form": form, "job": job})
