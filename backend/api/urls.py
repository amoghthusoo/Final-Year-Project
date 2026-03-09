from django.urls import path
from .views import *

urlpatterns = [
    path("generate_registration_otp/", GenerateRegistrationOtpAPIView.as_view(), name = "generate_registration_otp"),
    path("registration/", RegistrationAPIView.as_view(), name = "registration"),
    path("login/", LoginAPIView.as_view(), name = "login"),
    path("logout/", LogoutAPIView.as_view(), name = "logout"),
]