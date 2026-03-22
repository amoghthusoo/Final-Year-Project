from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

from api.models import RegistrationOtp, ResetPasswordOtp
from random import randint
from .mail_sender import Email
from .serializers import *
from llm import LLM

from time import sleep

dt = 3 # delay time in seconds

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

        sleep(dt)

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

        sleep(dt)
        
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

        if(not request.user.is_authenticated):
            return Response({"message" : "User is not authenticated!"}, status = status.HTTP_400_BAD_REQUEST)

        logout(request)
        return Response({"message" : "User logged out successfully."}, status = status.HTTP_200_OK)
    
class GenerateResetPasswordAPIView(APIView):

    def post(self, request):

        sleep(dt)
        
        serializers = GenerateResetPasswordOtpSerializer(data = request.data)

        if(not serializers.is_valid()):
            return Response(serializers.errors, status = status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.filter(username = request.data["username"], email = request.data["email"]).first()

        if(not user):
            return Response({"message" : "Invalid username or email!"}, status = status.HTTP_400_BAD_REQUEST)
        
        email = Email()
        otp = randint(100000, 999999)
        try:
            email.send_email(
                    subject = "Reset Password OTP",
                    body = "Your Reset Password OTP is " + str(otp),
                    to_email = request.data["email"]
                )
            email.close()
        except Exception as e:
            print(e)
        
        ResetPasswordOtp.objects.update_or_create(
            email = request.data["email"],
            defaults = {
                "otp" : otp
            }
        )

        return Response({"message" : "OTP sent successfully"}, status=status.HTTP_200_OK)


class ResetPasswordAPIView(APIView):

    def post(self, request):

        sleep(dt)

        serializers = ResetPasswordSerializer(data = request.data)

        if(not serializers.is_valid()):
            return Response(serializers.errors, status = status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.filter(username = request.data["username"], email = request.data["email"]).first()

        if(not user):
            return Response({"message" : "Invalid username or email!"}, status = status.HTTP_400_BAD_REQUEST)
        
        otp = ResetPasswordOtp.objects.filter(email = request.data["email"]).first()

        if(not otp or otp.otp != request.data["otp"]):
            return Response({"message" : "Invalid OTP!"}, status = status.HTTP_400_BAD_REQUEST)
        
        user.set_password(request.data["new_password"])
        user.save()

        return Response({"message" : "Password reset successfully."}, status=status.HTTP_200_OK)

class IsLoggedInAPIView(APIView):

    def post(self, request):

        sleep(dt)

        if(request.user.is_authenticated):
            return Response({"is_logged_in" : True}, status = status.HTTP_200_OK)
        else:
            return Response({"is_logged_in" : False}, status = status.HTTP_200_OK)
        
class FetchNewsAPIView(APIView):

    def post(self, request):

        if(not request.user.is_authenticated):
            return Response({"message" : "User is not authenticated!"}, status = status.HTTP_400_BAD_REQUEST)
        
        llm = LLM()

        try:
            response = self.llm.generate_response(f"""
                Show me the top {request.data["news_count"]} latest news in the "{request.data["category"]}" category from India.
                
                Each item should be printed in this exact format:

                1. [title]
                Summary: <one sentence>

                2. [title]
                Summary: <one sentence>

                3. ...

                Do NOT include links or timestamps.
                Only include the title and a one-sentence summary.
                Print a blank line between items.
                """
            )

            return Response({"news" : response}, status = status.HTTP_200_OK)
        
        except Exception as e:
            return Response({"message" : "Failed to fetch news."}, status = status.HTTP_400_BAD_REQUEST)