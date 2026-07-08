from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("main-event/", views.main_event, name="main_event"),
    path("pre-event/", views.pre_event, name="pre_event"),
]
