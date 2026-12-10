from django.urls import path
from . import views

app_name = "restaurant"

urlpatterns = [
    path("", views.home, name="home"),
    path("menu/", views.menu, name="menu"),
    path("administration/", views.administration, name="administration"),
    path("contact/", views.contact, name="contact"),
]
