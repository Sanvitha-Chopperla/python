from . import views
from django.urls import path
urlpatterns=[
    path('login/',views.login,name="login"),
    path('loginverification/',views.loginverification,name="loginverification"),
    path("signup/",views.signup,name="signup"),
]