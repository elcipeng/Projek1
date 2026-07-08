from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render

from careerhub.models import Application, ReferralCode
from companies.models import CompanyProfile, JobPosting
from events.models import EventRegistration

from .forms import MahasiswaRegisterForm, StyledAuthenticationForm
from .models import User


class CustomLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True


def register(request):
    """Student self-registration."""
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    if request.method == "POST":
        form = MahasiswaRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Selamat datang, {user.username}! Akun mahasiswa berhasil dibuat.",
            )
            return redirect("accounts:dashboard")
    else:
        form = MahasiswaRegisterForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    """Route the logged-in user to the dashboard for their role."""
    user = request.user

    if user.is_admin_role:
        context = {
            "total_mahasiswa": User.objects.filter(role=User.Role.MAHASISWA).count(),
            "total_perusahaan": User.objects.filter(role=User.Role.PERUSAHAAN).count(),
            "total_jobs": JobPosting.objects.count(),
            "total_applications": Application.objects.count(),
            "total_referrals": ReferralCode.objects.count(),
            "total_event_reg": EventRegistration.objects.count(),
            "recent_applications": Application.objects.select_related(
                "mahasiswa", "job"
            )[:5],
        }
        return render(request, "accounts/dashboard_admin.html", context)

    if user.is_perusahaan:
        company = CompanyProfile.objects.filter(user=user).first()
        jobs = (
            JobPosting.objects.filter(company=company)
            if company
            else JobPosting.objects.none()
        )
        applications = (
            Application.objects.filter(job__company=company).select_related(
                "mahasiswa", "job"
            )
            if company
            else Application.objects.none()
        )
        context = {
            "company": company,
            "jobs": jobs,
            "applications": applications,
        }
        return render(request, "accounts/dashboard_perusahaan.html", context)

    # Default: mahasiswa
    applications = Application.objects.filter(mahasiswa=user).select_related(
        "job", "job__company"
    )
    return render(
        request,
        "accounts/dashboard_mahasiswa.html",
        {"applications": applications},
    )
