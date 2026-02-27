
from django.urls import path,include
from branches import views

urlpatterns = [
    path("welcome/<bname>",views.welcome),
]