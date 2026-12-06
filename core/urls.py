from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("services/", views.services, name="services"),
    path("a-propos/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]
