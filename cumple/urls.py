from django.urls import path

from . import views

urlpatterns = [
    path("", views.calcular_cumple, name="calcular_cumple"),
]
