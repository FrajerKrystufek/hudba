from django.urls import path
from . import views

urlpatterns = [
    path("", views.hudebnik_seznam, name="hudebnik_seznam"),
]