from django.db import models

# Create your models here.

class RegistrationOtp(models.Model):

    email = models.EmailField(primary_key = True)
    otp = models.CharField(max_length = 6)

class ResetPasswordOtp(models.Model):

    email = models.EmailField(primary_key = True)
    otp = models.CharField(max_length = 6)