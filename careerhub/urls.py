from django.urls import path

from . import views

app_name = "careerhub"

urlpatterns = [
    path("", views.gate, name="gate"),
    path("jobs/", views.job_list, name="job_list"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    path("jobs/<int:pk>/apply/", views.apply, name="apply"),
]
