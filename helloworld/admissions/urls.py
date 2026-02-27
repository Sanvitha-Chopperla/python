
from django.urls import path
from admissions import views

urlpatterns = [
    path('home/',views.home),
]
