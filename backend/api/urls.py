from django.urls import path
from .views import *

urlpatterns = [
    path("generate_registration_otp/", GenerateRegistrationOtpAPIView.as_view(), name = "generate_registration_otp"),
    path("registration/", RegistrationAPIView.as_view(), name = "registration"),
    path("login/", LoginAPIView.as_view(), name = "login"),
    path("logout/", LogoutAPIView.as_view(), name = "logout"),
    path("generate_reset_password_otp/", GenerateResetPasswordAPIView.as_view(), name = "generate_reset_password_otp"),
    path("reset_password/", ResetPasswordAPIView.as_view(), name = "reset_password"),
    path("is_logged_in/", IsLoggedInAPIView.as_view(), name = "is_logged_in"),
    path("fetch_news/", FetchNewsAPIView.as_view(), name = "fetch_news"),
]