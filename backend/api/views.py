from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from api.models import RegistrationOtp
from random import randint
from .mail_sender import Email
from .serializers import *

# Create your views here.
class GenerateRegistrationOtpAPIView(APIView):

    def post(self, request):

        serializer = GenerateRegistrationOtpSerializer(data = request.data)

        if(not serializer.is_valid()):
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
        
        email = Email()
        otp = randint(100000, 999999)
        try:
            email.send_email(
                    subject = "Registration OTP",
                    body = "Your Registration OTP is " + str(otp),
                    to_email = request.data["email"]
                )
            email.close()
        except Exception as e:
            print(e)
        
        RegistrationOtp.objects.update_or_create(
            email = request.data["email"],
            defaults = {
                "otp" : otp
            }
        )

        return Response({"message" : "OTP sent successfully"}, status=status.HTTP_200_OK)

class RegistrationAPIView(APIView):

    def post(self, request):

        serializer = RegistrationSerializer(data = request.data)

        if(not serializer.is_valid()):
            return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
        

        if(User.objects.filter(username = request.data["username"]).exists()):
            return Response({"message" : "User already exists!"}, status=status.HTTP_400_BAD_REQUEST)
        elif(User.objects.filter(email = request.data["email"]).exists()):
            return Response({"message" : "Email already exists!"}, status=status.HTTP_400_BAD_REQUEST)

        otp = RegistrationOtp.objects.filter(email = request.data["email"]).first()

        print(otp)
        print(request.data["otp"])
        if(not otp or otp.otp != request.data["otp"]):
            return Response({"message" : "Invalid OTP!"}, status=status.HTTP_400_BAD_REQUEST)
        
        User.objects.create_user(request.data["username"], request.data["email"], request.data["password"])
        return Response({"message" : "User registered successfully."}, status=status.HTTP_200_OK)


class LoginAPIView(APIView):

    def post(self, request):    
        
        serializers = LoginSerializer(data = request.data)

        if(not serializers.is_valid()):
            return Response(serializers.errors, status = status.HTTP_400_BAD_REQUEST)
        
        user = authenticate(username = request.data["username"], password = request.data["password"])

        if(not user):
            return Response({"message" : "Invalid credentials!"}, status = status.HTTP_400_BAD_REQUEST)
        

        login(request, user)
        return Response({"message" : "User logged in successfully."}, status = status.HTTP_200_OK)

class LogoutAPIView(APIView):

    def post(self, request):

        logout(request)
        return Response({"message" : "User logged out successfully."}, status = status.HTTP_200_OK)