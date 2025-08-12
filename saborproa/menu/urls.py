from django.urls import path
from . import views

urlpatterns = [
    path ('', views.index),
    path ('desayuno/', views.desayuno),
    path ('cena/', views.cena),
    path ('almuerzo/', views.almuerzo),
    ]