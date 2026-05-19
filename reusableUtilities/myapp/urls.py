# myapp/urls.py

from django.urls import path
from .views import LoginAPIView, LoginPageView

urlpatterns = [
    path("login/", LoginAPIView.as_view(), name="login"),
    path("login-page/", LoginPageView.as_view(), name="login-page")
]
